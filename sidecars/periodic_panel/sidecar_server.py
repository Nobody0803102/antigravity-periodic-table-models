#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""元素周期表模型直切面板 Sidecar HTTP 服务（零外部依赖）。

提供两大 MCP App 无法直接完成的官方 Sidecar 能力：
1. 调用 `agentapi send-message --as-user --model=<exact_id> <conv_id> <content>`
   在当前对话里直接以指定元素模型续聊并切换模型；
2. 后台直连 `ConversationService/CreateConversation`（失败时回退 `agentapi new-conversation`）
   静默创建落在当前项目内的新对话，不向聊天框刷桥接消息。
"""

from __future__ import annotations

import argparse
import copy
import hmac
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

SIDE_DIR = Path(__file__).resolve().parent
PLUGIN_ROOT = SIDE_DIR.parent.parent
SCRIPTS_DIR = PLUGIN_ROOT / "scripts"
UI_HTML_PATH = SIDE_DIR / "ui.html"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from catalog import (  # noqa: E402
    ALL_SELECTABLE,
    get_catalog_payload,
    normalize_element_key,
    recommend_models,
    resolve_subagent_model,
)

SWITCH_HANDSHAKE = "请仅回复“已切换就绪”，等待我的后续任务。"
NEW_CONV_HANDSHAKE = "请仅回复“已就绪”，等待我的后续任务。"
OUTSIDE_PROJECT_ID = "outside-of-project"
OUTSIDE_PROJECT_LABEL = "独立对话（无工作区）"
QUOTA_TTL_SECONDS = 10.0
_QUOTA_LOCK = threading.Lock()
_QUOTA_CACHE: dict[str, Any] | None = None
_QUOTA_LAST_FETCH_EPOCH: float = 0.0
_ELEMENT_ORDER = ["H", "He", "C", "Ne", "Or-Ne", "Or-C"]
_EFFORT_SUFFIX_RE = re.compile(r"-(xhigh|high|medium|low|minimal|disabled)$", re.I)
_LABEL_EFFORT_RE = re.compile(r"\s*\((?:xhigh|high|medium|low|minimal|extra)\)$", re.I)
MAX_HISTORY = 12
CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

DEFAULT_PREFS: dict[str, Any] = {
    "selectedElement": "Ne",
    "thinkingLevel": "High",
    "favorites": ["Ne", "C", "H", "K"],
    "viewMode": "table",
    "themeMode": "studio-dark",
    "autoHandshake": True,
    "soundEnabled": True,
    "history": [],
}

_MEM_PREFS: dict[str, Any] = json.loads(json.dumps(DEFAULT_PREFS, ensure_ascii=False))
_UI_TOKEN: str = ""


def _get_data_dir() -> Path | None:
    raw = os.environ.get("ANTIGRAVITY_EXECUTABLE_DATA_DIR", "").strip()
    if not raw:
        return None
    try:
        path = Path(raw)
        path.mkdir(parents=True, exist_ok=True)
        return path
    except Exception:
        return None


def _get_prefs_path() -> Path | None:
    data_dir = _get_data_dir()
    return (data_dir / "prefs.json") if data_dir else None


def load_prefs() -> dict[str, Any]:
    data = json.loads(json.dumps(DEFAULT_PREFS, ensure_ascii=False))
    source = _MEM_PREFS
    path = _get_prefs_path()
    if path and path.exists():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                source = loaded
        except Exception:
            pass
    for key in DEFAULT_PREFS:
        if key in source:
            data[key] = source[key]
    return data


def update_prefs(patch: dict[str, Any]) -> dict[str, Any]:
    prefs = load_prefs()
    if patch.get("selected_element"):
        prefs["selectedElement"] = normalize_element_key(str(patch["selected_element"]))
    if "thinking_level" in patch and patch["thinking_level"] is not None:
        prefs["thinkingLevel"] = str(patch["thinking_level"]).strip()
    if isinstance(patch.get("favorites"), list):
        favs: list[str] = []
        for item in patch["favorites"]:
            k = normalize_element_key(str(item))
            if k in ALL_SELECTABLE and k not in favs:
                favs.append(k)
        prefs["favorites"] = favs[:12]
    if patch.get("view_mode") in ("table", "compact"):
        prefs["viewMode"] = patch["view_mode"]
    if patch.get("theme_mode") in ("studio-dark", "light", "host"):
        prefs["themeMode"] = patch["theme_mode"]
    if "auto_handshake" in patch:
        prefs["autoHandshake"] = bool(patch["auto_handshake"])
    if "sound_enabled" in patch:
        prefs["soundEnabled"] = bool(patch["sound_enabled"])
    if isinstance(patch.get("append_history"), dict):
        entry = dict(patch["append_history"])
        entry.setdefault("time", datetime.now().strftime("%H:%M:%S"))
        history = list(prefs.get("history") or [])
        history.insert(0, entry)
        prefs["history"] = history[:MAX_HISTORY]

    _MEM_PREFS.clear()
    _MEM_PREFS.update(json.loads(json.dumps(prefs, ensure_ascii=False)))
    path = _get_prefs_path()
    if path:
        try:
            path.write_text(json.dumps(prefs, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
    return prefs


def find_agentapi() -> str | None:
    """查找官方 agentapi 可执行文件。"""
    candidates = [
        shutil.which("agentapi.bat"),
        shutil.which("agentapi"),
    ]
    home_bat = Path(os.path.expanduser(r"~\.gemini\antigravity\bin\agentapi.bat"))
    if home_bat.is_file():
        candidates.append(str(home_bat))
    for item in candidates:
        if item:
            return item
    return None


def _ls_env() -> tuple[str, str]:
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
    token = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
    return addr, token


def _classify_quota_model(model_id: str, label: str) -> tuple[str, str, bool]:
    """将 clientModelConfig 的 modelId 归类为 (key, display_name, is_partner)。"""
    low = (model_id or "").strip().lower()
    if low == "gemini-pro-orchestrator-neon":
        return "Or-Ne", "Orchestrator (Neon)", False
    if low == "gemini-pro-orchestrator":
        return "Or-C", "Orchestrator (Carbon)", False
    base = _EFFORT_SUFFIX_RE.sub("", low)
    if base == "gemini-4-neon":
        return "Ne", "Gemini Neon", False
    if base == "gemini-4-carbon":
        return "C", "Gemini Carbon", False
    if base == "gemini-helium":
        return "He", "Gemini Helium", False
    if base == "gemini-4-hydrogen":
        return "H", "Gemini Hydrogen", False
    if base.startswith("claude-opus"):
        return "claude-opus", "Claude Opus", True
    if base.startswith("claude-sonnet"):
        return "claude-sonnet", "Claude Sonnet", True
    clean_label = _LABEL_EFFORT_RE.sub("", (label or model_id or base)).strip() or base
    is_partner = not base.startswith("gemini")
    return base, clean_label, is_partner


def _format_pct_display(pct: float) -> str:
    if pct <= 0:
        return "0%"
    if pct < 0.01:
        return "<0.01%"
    return f"{pct:.2f}".rstrip("0").rstrip(".") + "%"


def parse_user_quota(data: dict[str, Any], now_epoch: float | None = None) -> dict[str, Any]:
    """解析 GetUserStatus 官方配额响应为前端直接可用的共享池结构（纯函数）。"""
    now = time.time() if now_epoch is None else float(now_epoch)
    user = (data or {}).get("userStatus") or {}
    plan_name = str(((user.get("planStatus") or {}).get("planInfo") or {}).get("planName") or "").strip()
    configs = ((user.get("cascadeModelConfigData") or {}).get("clientModelConfigs") or [])

    ranked_elements: dict[str, tuple[tuple[int, int], dict[str, Any]]] = {}
    ranked_partners: dict[str, tuple[tuple[int, int], dict[str, Any]]] = {}
    effort_rank_map = {"xhigh": 4, "high": 3, "medium": 2, "low": 1}

    for cfg in configs:
        if not isinstance(cfg, dict):
            continue
        model_id = str(cfg.get("modelId") or "").strip()
        if not model_id:
            continue
        label = str(cfg.get("label") or model_id).strip()
        key, display_name, is_partner = _classify_quota_model(model_id, label)
        qinfo = cfg.get("quotaInfo") or {}
        if not isinstance(qinfo, dict):
            qinfo = {}
        disabled = cfg.get("disabled") is True or model_id.lower().endswith("-disabled")

        entry: dict[str, Any] = {
            "key": key,
            "name": display_name,
            "modelId": model_id,
            "status": "unavailable" if disabled else "unknown",
            "remainingFraction": None,
            "remainingPct": None,
            "remainingDisplay": "未开放" if disabled else "--",
            "resetTime": "",
            "resetEpoch": None,
            "resetDisplay": "未提供重置时间",
            "isPartner": is_partner,
        }

        if not disabled and ("remainingFraction" in qinfo or bool(qinfo.get("resetTime"))):
            # Protobuf JSON 会省略数值 0；只有 resetTime 而缺 remainingFraction 代表 0%。
            raw_frac = qinfo.get("remainingFraction", 0)
            valid = False
            fraction = 0.0
            if not isinstance(raw_frac, bool):
                try:
                    fraction = float(raw_frac)
                    valid = math.isfinite(fraction) and 0.0 <= fraction <= 1.0
                except (TypeError, ValueError):
                    valid = False
            if valid:
                pct = fraction * 100.0
                entry["remainingFraction"] = fraction
                entry["remainingPct"] = round(pct, 2)
                entry["remainingDisplay"] = _format_pct_display(pct)
                entry["status"] = "exhausted" if fraction <= 0.0 else "ok"

            raw_reset = qinfo.get("resetTime")
            if isinstance(raw_reset, str) and raw_reset.strip():
                try:
                    reset_dt = datetime.fromisoformat(raw_reset.strip().replace("Z", "+00:00"))
                    if reset_dt.tzinfo is not None:
                        entry["resetTime"] = raw_reset.strip()
                        entry["resetEpoch"] = reset_dt.astimezone(timezone.utc).timestamp()
                        entry["resetDisplay"] = "重置 " + reset_dt.astimezone().strftime("%m-%d %H:%M")
                except ValueError:
                    pass

        prio_map = {"ok": 3, "exhausted": 2, "unknown": 1, "unavailable": 0}
        m_eff = _EFFORT_SUFFIX_RE.search(model_id.lower())
        eff_rank = effort_rank_map.get(m_eff.group(1).lower() if m_eff else "", 0)
        rank = (prio_map.get(entry["status"], 0), eff_rank)

        target_dict = ranked_partners if is_partner else ranked_elements
        if key not in target_dict or rank > target_dict[key][0]:
            target_dict[key] = (rank, entry)

    elements: dict[str, dict[str, Any]] = {k: v[1] for k, v in ranked_elements.items()}
    partners: dict[str, dict[str, Any]] = {k: v[1] for k, v in ranked_partners.items()}

    def _aggregate_group(items_map: dict[str, dict[str, Any]], is_partner: bool) -> list[dict[str, Any]]:
        grouped: dict[tuple[Any, Any, str], list[dict[str, Any]]] = {}
        for item in items_map.values():
            sig = (item["status"], item["remainingPct"], item["resetTime"])
            grouped.setdefault(sig, []).append(item)

        order_idx = {k: i for i, k in enumerate(_ELEMENT_ORDER)}
        groups_list: list[dict[str, Any]] = []
        total_groups = len(grouped)
        for members in grouped.values():
            if not is_partner:
                members.sort(key=lambda x: order_idx.get(x["key"], 999))
            else:
                members.sort(key=lambda x: x["name"].lower())
            first = members[0]
            member_keys = [m["key"] for m in members]
            member_labels = [m["key"].replace("Or-", "Or·") if not is_partner else m["name"] for m in members]
            if not is_partner:
                if total_groups == 1:
                    title = "Gemini 元素共享池"
                else:
                    title = f"Gemini 共享池 ({' / '.join(member_labels)})"
            else:
                all_claude = all("claude" in m["key"] for m in members)
                if len(members) == 1:
                    title = members[0]["name"]
                elif all_claude:
                    title = "Claude 合作模型池"
                else:
                    title = " / ".join(member_labels)
            groups_list.append({
                "id": f"{'partner' if is_partner else 'gemini'}:{'-'.join(member_keys)}",
                "title": title,
                "isPartner": is_partner,
                "members": member_labels,
                "memberKeys": member_keys,
                "status": first["status"],
                "remainingFraction": first["remainingFraction"],
                "remainingPct": first["remainingPct"],
                "remainingDisplay": first["remainingDisplay"],
                "resetTime": first["resetTime"],
                "resetEpoch": first["resetEpoch"],
                "resetDisplay": first["resetDisplay"],
            })
        return groups_list

    buckets = _aggregate_group(elements, False) + _aggregate_group(partners, True)
    fetched_at = datetime.fromtimestamp(now, timezone.utc).isoformat().replace("+00:00", "Z")
    return {
        "available": bool(buckets),
        "stale": False,
        "planName": plan_name,
        "fetchedAt": fetched_at,
        "fetchedEpoch": now,
        "buckets": buckets,
        "elements": elements,
        "error": "" if buckets else "未返回可用模型配额",
    }


def _quota_snapshot_paths() -> list[Path]:
    """返回本插件自有数据目录下的纯展示配额快照路径列表（不含任何凭证）。"""
    paths: list[Path] = []
    data_dir = _get_data_dir()
    if not data_dir:
        return paths
    paths.append(data_dir / "quota_snapshot.json")
    try:
        parents = data_dir.parents
        if len(parents) >= 4:
            app_data_dir = parents[3]
            plugin_data_root = app_data_dir / "plugin_data"
            if plugin_data_root.is_dir():
                paths.append(plugin_data_root / "periodic-table-models" / "quota_snapshot.json")
    except Exception:
        pass
    return paths


def _write_quota_snapshot(snapshot: dict[str, Any], paths: list[Path] | None = None) -> None:
    """将纯展示型配额快照原子写入本插件数据目录（严禁写入任何 token/csrf/port/pid）。"""
    targets = _quota_snapshot_paths() if paths is None else paths
    if not targets:
        return
    safe_payload = {
        "schema": 1,
        "available": bool(snapshot.get("available")),
        "planName": str(snapshot.get("planName") or ""),
        "fetchedAt": str(snapshot.get("fetchedAt") or ""),
        "fetchedEpoch": snapshot.get("fetchedEpoch"),
        "buckets": list(snapshot.get("buckets") or []),
        "elements": dict(snapshot.get("elements") or {}),
    }
    raw = json.dumps(safe_payload, ensure_ascii=False, indent=2)
    for target in targets:
        tmp_path: Path | None = None
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp_path = target.with_name(f".{target.name}.{os.getpid()}.{threading.get_ident()}.tmp")
            tmp_path.write_text(raw, encoding="utf-8")
            os.replace(tmp_path, target)
        except Exception:
            if tmp_path is not None and tmp_path.exists():
                try:
                    tmp_path.unlink()
                except Exception:
                    pass


def _start_quota_sync_loop(stop_event: threading.Event, interval: float = 30.0) -> threading.Thread:
    """后台守护线程：启动即同步一次配额快照，此后每 interval 秒刷新一次。"""
    def _runner() -> None:
        while not stop_event.is_set():
            try:
                fetch_live_quota(force=True)
            except Exception:
                pass
            if stop_event.wait(interval):
                break

    thread = threading.Thread(target=_runner, name="periodic-quota-sync", daemon=True)
    thread.start()
    return thread


def fetch_live_quota(force: bool = False) -> dict[str, Any]:
    """仅使用官方注入的 ANTIGRAVITY_LS_ADDRESS/CSRF 抓取实时配额，带 10s 内存缓存。"""
    global _QUOTA_CACHE, _QUOTA_LAST_FETCH_EPOCH
    now = time.time()
    with _QUOTA_LOCK:
        if (
            not force
            and _QUOTA_CACHE is not None
            and 0 <= (now - _QUOTA_LAST_FETCH_EPOCH) < QUOTA_TTL_SECONDS
        ):
            return copy.deepcopy(_QUOTA_CACHE)

        addr, token = _ls_env()
        if not addr or not token:
            if _QUOTA_CACHE is not None:
                stale = copy.deepcopy(_QUOTA_CACHE)
                stale["stale"] = True
                stale["error"] = "本地会话环境变量不可用"
                return stale
            return {
                "available": False,
                "stale": False,
                "planName": "",
                "fetchedAt": "",
                "fetchedEpoch": None,
                "buckets": [],
                "elements": {},
                "error": "本地会话环境变量不可用",
            }

        url = f"http://{addr}/exa.language_server_pb.LanguageServerService/GetUserStatus"
        req = urllib.request.Request(
            url,
            data=b"{}",
            method="POST",
            headers={
                "Content-Type": "application/json",
                "Connect-Protocol-Version": "1",
                "x-codeium-csrf-token": token,
            },
        )
        try:
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            with opener.open(req, timeout=3) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
            data = json.loads(raw) if raw else {}
            snapshot = parse_user_quota(data, now_epoch=time.time())
            if snapshot.get("available"):
                _QUOTA_CACHE = copy.deepcopy(snapshot)
                _QUOTA_LAST_FETCH_EPOCH = float(snapshot["fetchedEpoch"])
                _write_quota_snapshot(snapshot)
                return snapshot
            err_msg = snapshot.get("error") or "未获取到有效配额快照"
        except Exception as exc:
            err_msg = f"读取额度失败：{exc}"

        if _QUOTA_CACHE is not None:
            stale = copy.deepcopy(_QUOTA_CACHE)
            stale["stale"] = True
            stale["error"] = err_msg
            return stale
        return {
            "available": False,
            "stale": False,
            "planName": "",
            "fetchedAt": "",
            "fetchedEpoch": None,
            "buckets": [],
            "elements": {},
            "error": err_msg,
        }


def _call_conversation_service(method: str, payload: dict[str, Any], timeout: int = 15) -> dict[str, Any]:
    addr, token = _ls_env()
    if not addr or not token:
        raise RuntimeError("本地 ConversationService 环境变量不可用")
    url = f"http://{addr}/product.v1.ConversationService/{method}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": token,
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
        return json.loads(raw) if raw else {}


def _decode_folder_uri(uri: str) -> str:
    """将 file:/// URI 解码为可读本地路径（Windows 盘符标准化）。"""
    raw = (uri or "").strip()
    if not raw:
        return ""
    try:
        parsed = urllib.parse.urlparse(raw)
        if parsed.scheme != "file":
            return urllib.parse.unquote(raw)
        path = urllib.parse.unquote(parsed.path or "")
        # Windows 盘符路径形如 /d:/Gemini project D
        if len(path) >= 3 and path[0] == "/" and path[2] == ":":
            path = path[1].upper() + path[2:]
        return path
    except Exception:
        return raw


def load_project_catalog(projects_dir: Path | None = None) -> dict[str, dict[str, Any]]:
    """只读读取本地项目元信息（~/.gemini/config/projects/*.json），绝不读写 config.json。"""
    target_dir = projects_dir or (Path.home() / ".gemini" / "config" / "projects")
    catalog: dict[str, dict[str, Any]] = {}
    if not target_dir.is_dir():
        return catalog
    for jf in sorted(target_dir.glob("*.json")):
        try:
            data = json.loads(jf.read_text(encoding="utf-8-sig"))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        pid = str(data.get("id") or jf.stem).strip()
        if not pid:
            continue
        resources = ((data.get("projectResources") or {}).get("resources") or [])
        folders: list[str] = []
        if isinstance(resources, list):
            for res in resources:
                if not isinstance(res, dict):
                    continue
                uri = str(res.get("folderUri") or "").strip()
                if uri:
                    decoded = _decode_folder_uri(uri)
                    if decoded:
                        folders.append(decoded)
        name = str(data.get("name") or "").strip()
        has_folders = bool(folders)
        is_sidecar_project = (not has_folders) and ("/" in name)
        if not name:
            if folders:
                name = Path(folders[0]).name or folders[0]
            else:
                name = f"工作区 {pid[:8]}"
        catalog[pid] = {
            "id": pid,
            "name": name,
            "folders": folders,
            "hasFolders": has_folders,
            "isSidecarProject": is_sidecar_project,
        }
    return catalog


def list_recent_conversations(
    limit: int = 50,
    project_map: dict[str, dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    addr, token = _ls_env()
    if not addr or not token:
        return []
    try:
        data = _call_conversation_service(
            "ListConversations",
            {"pageSize": limit, "includeArchived": False},
            timeout=6,
        )
    except Exception:
        return []
    if project_map is None:
        project_map = load_project_catalog()
    items: list[dict[str, Any]] = []
    for conv in data.get("conversations") or []:
        cid = conv.get("id")
        if not cid:
            continue
        ann = conv.get("annotations") or {}
        meta = conv.get("metadata") or {}
        st = conv.get("state") or {}
        title = (ann.get("title") or st.get("summary") or cid[:8]).strip()
        raw_pid = str(meta.get("projectId") or "").strip()
        pid = raw_pid or OUTSIDE_PROJECT_ID
        if pid == OUTSIDE_PROJECT_ID:
            ws_name = OUTSIDE_PROJECT_LABEL
            ws_path = ""
        else:
            pinfo = project_map.get(pid)
            ws_name = pinfo["name"] if pinfo else f"工作区 {pid[:8]}"
            ws_path = pinfo["folders"][0] if (pinfo and pinfo.get("folders")) else ""
        items.append({
            "id": cid,
            "title": title[:60],
            "projectId": pid,
            "workspaceName": ws_name,
            "workspacePath": ws_path,
            "runState": st.get("runState") or "",
            "updateTime": st.get("updateTime") or "",
        })
    return items


def build_workspace_list(
    conversations: list[dict[str, Any]],
    project_map: dict[str, dict[str, Any]],
    active_conv_id: str = "",
) -> list[dict[str, Any]]:
    """汇总并排序工作区列表：当前工作区优先 → 其他工作区 → 独立对话（无工作区）。"""
    counts: dict[str, int] = {}
    first_seen: dict[str, int] = {}
    conv_pid_map: dict[str, str] = {}
    for idx, conv in enumerate(conversations):
        pid = str(conv.get("projectId") or "").strip() or OUTSIDE_PROJECT_ID
        counts[pid] = counts.get(pid, 0) + 1
        if pid not in first_seen:
            first_seen[pid] = idx
        cid = str(conv.get("id") or "").strip()
        if cid:
            conv_pid_map[cid] = pid

    ws_ids: set[str] = set(counts.keys())
    for pid, pinfo in project_map.items():
        if pinfo.get("hasFolders") and not pinfo.get("isSidecarProject"):
            ws_ids.add(pid)

    current_pid = ""
    if active_conv_id:
        current_pid = conv_pid_map.get(active_conv_id, "")
        if not current_pid:
            fetched = get_conversation_project_id(active_conv_id)
            if fetched:
                current_pid = fetched
                ws_ids.add(current_pid)

    items: list[dict[str, Any]] = []
    for pid in ws_ids:
        is_outside = pid == OUTSIDE_PROJECT_ID
        if is_outside:
            name = OUTSIDE_PROJECT_LABEL
            path = ""
        else:
            pinfo = project_map.get(pid)
            name = pinfo["name"] if pinfo else f"工作区 {pid[:8]}"
            path = pinfo["folders"][0] if (pinfo and pinfo.get("folders")) else ""
        items.append({
            "id": pid,
            "name": name,
            "path": path,
            "count": counts.get(pid, 0),
            "isOutside": is_outside,
            "isCurrent": bool(current_pid and pid == current_pid),
            "_order": first_seen.get(pid, 10_000_000),
        })

    def _sort_key(item: dict[str, Any]) -> tuple[int, int, int, str]:
        if item["isCurrent"]:
            tier = 0
        elif item["isOutside"]:
            tier = 2
        else:
            tier = 1
        has_convs_rank = 0 if item["count"] > 0 else 1
        return (tier, has_convs_rank, int(item["_order"]), item["name"].lower())

    items.sort(key=_sort_key)
    for item in items:
        item.pop("_order", None)
    return items


def get_conversation_project_id(conv_id: str | None) -> str | None:
    if not conv_id:
        return None
    addr, token = _ls_env()
    if not addr or not token:
        return None
    try:
        data = _call_conversation_service("GetConversation", {"conversationId": conv_id}, timeout=6)
        pid = ((data.get("metadata") or {}).get("projectId") or "").strip()
        if pid and pid != "outside-of-project":
            return pid
    except Exception:
        pass
    return None


def build_switch_command(
    agentapi_bin: str,
    conv_id: str,
    element: str,
    thinking_level: str | None = None,
    prompt: str = "",
    auto_handshake: bool = True,
    model_override: str | None = None,
) -> tuple[list[str], dict[str, Any]]:
    """构造 `agentapi send-message --as-user` 命令（纯函数，便于单元测试）。"""
    clean_cid = (conv_id or "").strip()
    if not clean_cid:
        raise ValueError("请先选择一个目标对话。")

    resolved = resolve_subagent_model(element, thinking_level)
    if resolved.get("isDeprecated"):
        raise ValueError(f"⛔ {resolved['modelName']} 已下架，无法切换到该模型，请改用 6 C (Carbon) 或 10 Ne (Neon)。")
    if resolved.get("isRestricted"):
        raise ValueError(f"🛡️ {resolved['modelName']} 仅面向网络安全防御者定向开放，无法直接切换到该模型，请改用 6 C (Carbon) 或 10 Ne (Neon)。")
    raw_prompt = (prompt or "").strip()

    if resolved["isEasterEgg"]:
        task = raw_prompt or "请帮我生成一张极具科技感的赛博霓虹元素周期表图标（1:1）。"
        content = f"[元素周期表派发] 目标元素：19 K (Nano Banana 🍌) | 子代理类型：image-generator | 任务：{task}"
        cmd = [agentapi_bin, "send-message", "--as-user", clean_cid, content]
        meta = {
            "element": resolved["element"],
            "modelName": resolved["modelName"],
            "modelUsed": "image-generator",
            "fallbackAlias": "",
            "usedHandshake": False,
            "isEasterEgg": True,
            "conversationId": clean_cid,
        }
        return cmd, meta

    used_handshake = False
    content = raw_prompt
    if not content:
        if not auto_handshake:
            raise ValueError("取消自动握手后需先填写要发送的消息内容。")
        content = SWITCH_HANDSHAKE
        used_handshake = True

    model_id = (model_override or resolved["conversationModel"] or resolved["fallbackAlias"] or "flash").strip()
    cmd = [agentapi_bin, "send-message", "--as-user", f"--model={model_id}", clean_cid, content]
    meta = {
        "element": resolved["element"],
        "modelName": resolved["modelName"],
        "thinkingLevel": resolved["thinkingLevel"],
        "modelUsed": model_id,
        "fallbackAlias": resolved["fallbackAlias"],
        "usedHandshake": used_handshake,
        "isEasterEgg": False,
        "conversationId": clean_cid,
    }
    return cmd, meta


def build_dispatch_command(
    agentapi_bin: str,
    conv_id: str,
    element: str,
    thinking_level: str | None = None,
    prompt: str = "",
) -> tuple[list[str], dict[str, Any]]:
    """构造仅派发子代理（不切换主模型）的 `agentapi send-message --as-user` 命令。"""
    clean_cid = (conv_id or "").strip()
    if not clean_cid:
        raise ValueError("请先选择一个目标对话。")

    resolved = resolve_subagent_model(element, thinking_level)
    if resolved.get("isDeprecated"):
        raise ValueError(f"⛔ {resolved['modelName']} 已下架，无法派发该模型子代理，请改用 6 C (Carbon) 或 10 Ne (Neon)。")
    if resolved.get("isRestricted"):
        raise ValueError(f"🛡️ {resolved['modelName']} 仅面向网络安全防御者定向开放，无法派发该模型子代理，请改用 6 C (Carbon) 或 10 Ne (Neon)。")
    raw_prompt = (prompt or "").strip()
    if resolved["isEasterEgg"]:
        task = raw_prompt or "请帮我生成一张极具科技感的赛博霓虹元素周期表图标（1:1）。"
        content = f"[元素周期表派发] 目标元素：19 K (Nano Banana 🍌) | 子代理类型：image-generator | 任务：{task}"
        meta = {
            "element": resolved["element"],
            "modelName": resolved["modelName"],
            "subagentModel": "image-generator",
            "thinkingLevel": "",
            "isEasterEgg": True,
            "conversationId": clean_cid,
        }
    else:
        task = raw_prompt or "请根据当前上下文分析并给出下一步建议。"
        lv = resolved["thinkingLevel"] or "默认"
        content = (
            f"[元素周期表派发] 目标元素：{resolved['element']} ({resolved['modelName']}) | "
            f"思考深度：{lv} | 子代理 Model：{resolved['subagentModel']} | 任务：{task}"
        )
        meta = {
            "element": resolved["element"],
            "modelName": resolved["modelName"],
            "subagentModel": resolved["subagentModel"],
            "thinkingLevel": resolved["thinkingLevel"],
            "isEasterEgg": False,
            "conversationId": clean_cid,
        }
    # 注意：故意不传 --model，确保当前对话主模型保持不变
    cmd = [agentapi_bin, "send-message", "--as-user", clean_cid, content]
    return cmd, meta


def handle_dispatch_subagent(payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    agentapi_bin = find_agentapi()
    if not agentapi_bin:
        return 500, {"ok": False, "error": "未找到官方 agentapi 命令，请确认 Sidecar 在 Antigravity 内运行。"}

    conv_id = str(payload.get("conversationId") or "").strip()
    element = str(payload.get("element") or "Ne")
    thinking_level = payload.get("thinking_level")
    prompt = str(payload.get("prompt") or "")

    try:
        cmd, meta = build_dispatch_command(
            agentapi_bin=agentapi_bin,
            conv_id=conv_id,
            element=element,
            thinking_level=thinking_level,
            prompt=prompt,
        )
    except ValueError as exc:
        return 400, {"ok": False, "error": str(exc)}

    try:
        proc = _run_subprocess(cmd)
    except Exception as exc:
        return 500, {"ok": False, "error": f"调用 agentapi 失败：{exc}"}

    if proc.returncode != 0:
        err_detail = (proc.stderr or proc.stdout or f"退出码 {proc.returncode}").strip()
        return 502, {"ok": False, "error": f"派发子代理失败：{err_detail}"}

    update_prefs({
        "append_history": {
            "action": "dispatch_image" if meta["isEasterEgg"] else "dispatch_subagent",
            "element": meta["element"],
            "modelName": meta["modelName"],
            "modelUsed": meta["subagentModel"],
            "title": (prompt.strip()[:26] or meta["subagentModel"]),
            "conversationId": conv_id,
        }
    })
    return 200, {
        "ok": True,
        **meta,
        "output": (proc.stdout or "").strip(),
    }


def _run_subprocess(cmd: list[str], timeout: int = 30) -> subprocess.CompletedProcess[str]:
    kwargs: dict[str, Any] = {
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "timeout": timeout,
    }
    if os.name == "nt" and CREATE_NO_WINDOW:
        kwargs["creationflags"] = CREATE_NO_WINDOW
    return subprocess.run(cmd, **kwargs)


def handle_switch_and_send(payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    agentapi_bin = find_agentapi()
    if not agentapi_bin:
        return 500, {"ok": False, "error": "未找到官方 agentapi 命令，请确认 Sidecar 在 Antigravity 内运行。"}

    conv_id = str(payload.get("conversationId") or "").strip()
    element = str(payload.get("element") or "Ne")
    thinking_level = payload.get("thinking_level")
    prompt = str(payload.get("prompt") or "")
    auto_handshake = bool(payload.get("auto_handshake", True))

    try:
        cmd, meta = build_switch_command(
            agentapi_bin=agentapi_bin,
            conv_id=conv_id,
            element=element,
            thinking_level=thinking_level,
            prompt=prompt,
            auto_handshake=auto_handshake,
        )
    except ValueError as exc:
        return 400, {"ok": False, "error": str(exc)}

    try:
        proc = _run_subprocess(cmd)
    except Exception as exc:
        return 500, {"ok": False, "error": f"调用 agentapi 失败：{exc}"}

    # 若精确模型 ID 失败且有不同回退别名，重试一次
    if proc.returncode != 0 and not meta["isEasterEgg"]:
        fb = meta.get("fallbackAlias")
        if fb and fb != meta.get("modelUsed"):
            retry_cmd, retry_meta = build_switch_command(
                agentapi_bin=agentapi_bin,
                conv_id=conv_id,
                element=element,
                thinking_level=thinking_level,
                prompt=prompt,
                auto_handshake=auto_handshake,
                model_override=fb,
            )
            try:
                retry_proc = _run_subprocess(retry_cmd)
                if retry_proc.returncode == 0:
                    proc = retry_proc
                    meta = retry_meta
            except Exception:
                pass

    if proc.returncode != 0:
        err_detail = (proc.stderr or proc.stdout or f"退出码 {proc.returncode}").strip()
        return 502, {"ok": False, "error": f"切模型发送失败：{err_detail}"}

    update_prefs({
        "append_history": {
            "action": "switch_image" if meta["isEasterEgg"] else "switch_model",
            "element": meta["element"],
            "modelName": meta["modelName"],
            "modelUsed": meta["modelUsed"],
            "title": (prompt.strip()[:26] or ("极短握手切模型" if meta["usedHandshake"] else meta["modelUsed"])),
            "conversationId": conv_id,
        }
    })
    return 200, {
        "ok": True,
        **meta,
        "output": (proc.stdout or "").strip(),
    }


def handle_new_conversation(payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    element = str(payload.get("element") or "Ne")
    thinking_level = payload.get("thinking_level")
    resolved = resolve_subagent_model(element, thinking_level)
    if resolved.get("isDeprecated"):
        return 400, {"ok": False, "error": f"⛔ {resolved['modelName']} 已下架，无法开启新对话。{resolved.get('deprecatedNote') or ''}"}
    if resolved.get("isRestricted"):
        return 400, {"ok": False, "error": f"🛡️ {resolved['modelName']} 仅面向网络安全防御者定向开放，无法开启新对话。{resolved.get('restrictedNote') or ''}"}
    if resolved["isEasterEgg"]:
        # 19 K 香蕉格直接派发到当前对话
        return handle_switch_and_send(payload)

    title = str(payload.get("title") or "").strip() or f"{resolved['element']} · {resolved['modelName']}"
    raw_prompt = str(payload.get("prompt") or "").strip()
    auto_handshake = bool(payload.get("auto_handshake", True))
    used_handshake = False
    prompt = raw_prompt
    if not prompt:
        if not auto_handshake:
            return 400, {"ok": False, "error": "取消自动握手后需先填写首条任务才可开新对话。"}
        prompt = NEW_CONV_HANDSHAKE
        used_handshake = True

    model_id = (resolved["conversationModel"] or resolved["fallbackAlias"] or "flash").strip()
    fallback = resolved["fallbackAlias"]
    source_conv_id = str(payload.get("conversationId") or "").strip()
    explicit_pid = str(payload.get("projectId") or "").strip()
    if explicit_pid == OUTSIDE_PROJECT_ID:
        project_id: str | None = None
    elif explicit_pid:
        project_id = explicit_pid
    else:
        project_id = get_conversation_project_id(source_conv_id) or os.environ.get("ANTIGRAVITY_PROJECT_ID", "").strip() or None

    project_map = load_project_catalog()
    target_ws_name = (
        project_map[project_id]["name"]
        if (project_id and project_id in project_map)
        else (f"工作区 {project_id[:8]}" if project_id else OUTSIDE_PROJECT_LABEL)
    )

    # 1. 优先直连 ConversationService/CreateConversation（可继承当前项目 + 精准标签）
    addr, token = _ls_env()
    if addr and token:
        body: dict[str, Any] = {
            "title": title,
            "model": model_id,
            "tags": ["periodic-table", resolved["element"]],
            "prompt": [{"text": prompt}],
        }
        if project_id:
            body["projectId"] = project_id
        model_used = model_id
        try:
            data = _call_conversation_service("CreateConversation", body)
        except urllib.error.HTTPError as exc:
            if exc.code == 400 and fallback and fallback != model_id:
                body["model"] = fallback
                model_used = fallback
                try:
                    data = _call_conversation_service("CreateConversation", body)
                except Exception as retry_exc:
                    return 502, {"ok": False, "error": f"后台创建新对话失败：{retry_exc}"}
            else:
                return 502, {"ok": False, "error": f"后台创建新对话返回 HTTP {exc.code}"}
        except Exception as exc:
            return 502, {"ok": False, "error": f"无法连接本地会话服务：{exc}"}

        conv = data.get("conversation") or {}
        cid = conv.get("id") or ""
        final_title = (conv.get("annotations") or {}).get("title") or title
        update_prefs({
            "append_history": {
                "action": "new_conversation",
                "element": resolved["element"],
                "modelName": resolved["modelName"],
                "modelUsed": model_used,
                "title": final_title,
                "conversationId": cid,
            }
        })
        return 200, {
            "ok": True,
            "via": "conversation_service",
            "conversationId": cid,
            "title": final_title,
            "modelUsed": model_used,
            "usedHandshake": used_handshake,
            "element": resolved["element"],
            "projectId": project_id or OUTSIDE_PROJECT_ID,
            "workspaceName": target_ws_name,
        }

    # 2. 回退官方 agentapi new-conversation
    agentapi_bin = find_agentapi()
    if not agentapi_bin:
        return 500, {"ok": False, "error": "本地会话 API 与 agentapi 均不可用。"}
    cmd = [agentapi_bin, "new-conversation", f"--model={model_id}", f"--title={title}", prompt]
    try:
        proc = _run_subprocess(cmd)
    except Exception as exc:
        return 500, {"ok": False, "error": f"调用 agentapi new-conversation 失败：{exc}"}
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or f"退出码 {proc.returncode}").strip()
        return 502, {"ok": False, "error": f"后台创建新对话失败：{detail}"}
    out = (proc.stdout or "").strip()
    cid = ""
    try:
        parsed = json.loads(out)
        cid = parsed.get("conversationId") or (parsed.get("conversation") or {}).get("id") or ""
    except Exception:
        pass
    update_prefs({
        "append_history": {
            "action": "new_conversation",
            "element": resolved["element"],
            "modelName": resolved["modelName"],
            "modelUsed": model_id,
            "title": title,
            "conversationId": cid,
        }
    })
    return 200, {
        "ok": True,
        "via": "agentapi",
        "conversationId": cid,
        "title": title,
        "modelUsed": model_id,
        "usedHandshake": used_handshake,
        "element": resolved["element"],
        "projectId": project_id or OUTSIDE_PROJECT_ID,
        "workspaceName": target_ws_name,
    }


def _authorized(handler: BaseHTTPRequestHandler, query: dict[str, list[str]]) -> bool:
    if not _UI_TOKEN:
        return True
    provided = handler.headers.get("X-Sidecar-Token") or (query.get("token") or [""])[0]
    if not provided:
        return False
    return hmac.compare_digest(provided, _UI_TOKEN)


class PeriodicSidecarHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def _cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Sidecar-Token")

    def _no_cache(self) -> None:
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")

    def _send_json(self, code: int, data: dict[str, Any]) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self._cors()
        self._no_cache()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        if path == "/health":
            self._send_json(200, {"status": "ok", "plugin": "periodic-table-models", "sidecar": "periodic_panel"})
            return

        if path in ("/", "/ui.html"):
            if not UI_HTML_PATH.is_file():
                self._send_json(404, {"error": "ui.html 未找到"})
                return
            html = UI_HTML_PATH.read_bytes()
            self.send_response(200)
            self._cors()
            self._no_cache()
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return

        if path.startswith("/api/"):
            if not _authorized(self, query):
                self._send_json(403, {"ok": False, "error": "Sidecar 鉴权失败"})
                return
            if path == "/api/quota":
                force = (query.get("force") or [""])[0].strip() in ("1", "true", "yes")
                self._send_json(200, {"ok": True, "quota": fetch_live_quota(force=force)})
                return
            if path == "/api/state":
                url_cid = (query.get("conversationId") or [""])[0].strip()
                project_map = load_project_catalog()
                convs = list_recent_conversations(50, project_map)
                active_cid = url_cid or (convs[0]["id"] if convs else "")
                workspaces = build_workspace_list(convs, project_map, active_cid)
                addr, token = _ls_env()
                self._send_json(200, {
                    "ok": True,
                    "catalog": get_catalog_payload(),
                    "prefs": load_prefs(),
                    "activeConversationId": active_cid,
                    "conversations": convs,
                    "workspaces": workspaces,
                    "quota": fetch_live_quota(force=False),
                    "capabilities": {
                        "agentapi": bool(find_agentapi()),
                        "conversationService": bool(addr and token),
                        "hasUrlConvId": bool(url_cid),
                    },
                })
                return

        self._send_json(404, {"ok": False, "error": "未找到接口"})

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        if not _authorized(self, query):
            self._send_json(403, {"ok": False, "error": "Sidecar 鉴权失败"})
            return

        try:
            length = int(self.headers.get("Content-Length") or "0")
            raw = self.rfile.read(length).decode("utf-8", errors="replace") if length > 0 else "{}"
            payload = json.loads(raw) if raw.strip() else {}
            if not isinstance(payload, dict):
                payload = {}
        except Exception:
            self._send_json(400, {"ok": False, "error": "无效的 JSON 请求体"})
            return

        if path == "/api/prefs":
            self._send_json(200, {"ok": True, "prefs": update_prefs(payload)})
            return
        if path == "/api/recommend":
            task = str(payload.get("task") or "").strip()
            priority = str(payload.get("priority") or "balanced").strip()
            self._send_json(200, {"ok": True, **recommend_models(task, priority)})
            return
        if path == "/api/switch-and-send":
            code, resp = handle_switch_and_send(payload)
            self._send_json(code, resp)
            return
        if path == "/api/dispatch-subagent":
            code, resp = handle_dispatch_subagent(payload)
            self._send_json(code, resp)
            return
        if path == "/api/new-conversation":
            code, resp = handle_new_conversation(payload)
            self._send_json(code, resp)
            return

        self._send_json(404, {"ok": False, "error": "未找到接口"})


class PeriodicHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def _write_server_info(port: int) -> None:
    data_dir = _get_data_dir()
    if not data_dir:
        return
    info = {
        "host": "127.0.0.1",
        "port": port,
        "token": _UI_TOKEN,
        "pid": os.getpid(),
    }
    try:
        (data_dir / "server_info.json").write_text(
            json.dumps(info, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except Exception:
        pass


def main() -> None:
    global _UI_TOKEN
    parser = argparse.ArgumentParser(description="元素周期表直切面板 Sidecar 服务")
    parser.add_argument("--port", type=int, default=0, help="监听端口（0 表示使用环境变量或默认 39418）")
    args = parser.parse_args()

    _UI_TOKEN = (
        os.environ.get("ANTIGRAVITY_SIDECAR_UI_TOKEN")
        or os.environ.get("ANTIGRAVITY_SIDECAR_AUTH_TOKEN")
        or os.environ.get("ANTIGRAVITY_SIDECAR_WEB_TOKEN")
        or ""
    ).strip()

    env_port = os.environ.get("ANTIGRAVITY_SIDECAR_WEB_PORT") or os.environ.get("PORT")
    port = args.port or (int(env_port) if env_port else 39418)

    server = PeriodicHTTPServer(("127.0.0.1", port), PeriodicSidecarHandler)
    actual_port = server.server_address[1]
    _write_server_info(actual_port)

    stop_event = threading.Event()
    _start_quota_sync_loop(stop_event, interval=30.0)

    def _stop(_sig: int, _frame: Any) -> None:
        stop_event.set()
        server.shutdown()

    signal.signal(signal.SIGTERM, _stop)
    signal.signal(signal.SIGINT, _stop)

    print(f"[PeriodicSidecar] Ready on http://127.0.0.1:{actual_port}", flush=True)
    try:
        server.serve_forever()
    finally:
        stop_event.set()
        server.server_close()


if __name__ == "__main__":
    main()
