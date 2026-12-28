#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""元素周期表模型选择器 · 左侧全局全屏入口 MCP App 服务端（零外部依赖）。

仅声明 `entrypoints: [{"type": "global"}]`，与右侧辅助边栏的 Sidecar
`SIDECAR_UI_ENTRYPOINT_AUX_PANE` 零重叠互补。
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any

for _stream in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

SCRIPT_DIR = Path(__file__).resolve().parent
HTML_PATH = SCRIPT_DIR / "global.html"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from catalog import (  # noqa: E402
    ALL_SELECTABLE,
    TASK_FILTERS,
    get_catalog_payload,
    normalize_element_key,
    recommend_models,
)

URI = "ui://periodic-table-models/global.html"
MIME = "text/html;profile=mcp-app"
SUPPORTED_PROTOCOLS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
QUOTA_STALE_SECONDS = 120.0

DEFAULT_PREFS: dict[str, Any] = {
    "selectedElement": "Ne",
    "thinkingLevel": "High",
    "favorites": ["Ne", "C", "H", "K"],
    "viewMode": "table",
    "themeMode": "studio-dark",
    "autoHandshake": True,
    "soundEnabled": True,
}

_MEM_PREFS: dict[str, Any] = json.loads(json.dumps(DEFAULT_PREFS, ensure_ascii=False))


def _resolve_data_dir() -> Path | None:
    raw = os.environ.get("PERIODIC_TABLE_DATA_DIR", "").strip()
    if not raw or "${PLUGIN_DATA}" in raw:
        return None
    try:
        data_dir = Path(raw)
        data_dir.mkdir(parents=True, exist_ok=True)
        return data_dir
    except Exception:
        return None


def _resolve_prefs_path() -> Path | None:
    data_dir = _resolve_data_dir()
    return (data_dir / "prefs.json") if data_dir else None


def load_quota_snapshot(data_dir_override: Path | None = None) -> dict[str, Any]:
    """只读加载本插件自有数据目录中的纯展示配额快照（绝不读取任何令牌或 server_info.json）。"""
    empty: dict[str, Any] = {
        "available": False,
        "stale": False,
        "planName": "",
        "fetchedAt": "",
        "fetchedEpoch": None,
        "buckets": [],
        "elements": {},
        "error": "尚未检测到 Sidecar 同步的额度快照",
    }
    candidates: list[Path] = []
    if data_dir_override is not None:
        candidates.append(Path(data_dir_override) / "quota_snapshot.json")
    else:
        data_dir = _resolve_data_dir()
        if data_dir is not None:
            candidates.append(data_dir / "quota_snapshot.json")
        candidates.append(
            Path.home()
            / ".gemini"
            / "antigravity"
            / "sidecar_data"
            / "periodic-table-models"
            / "periodic_panel"
            / "data"
            / "quota_snapshot.json"
        )

    best: dict[str, Any] | None = None
    best_epoch = -1.0
    for path in candidates:
        if not path.is_file():
            continue
        try:
            loaded = json.loads(path.read_text(encoding="utf-8-sig"))
        except Exception:
            continue
        if not isinstance(loaded, dict) or not loaded.get("available"):
            continue
        if not isinstance(loaded.get("buckets"), list) or not loaded["buckets"]:
            continue
        try:
            ep = float(loaded.get("fetchedEpoch") or 0.0)
        except (TypeError, ValueError):
            ep = 0.0
        if best is None or ep > best_epoch:
            best = loaded
            best_epoch = ep

    if best is None:
        return empty

    age = time.time() - best_epoch if best_epoch > 0 else QUOTA_STALE_SECONDS + 1.0
    return {
        "available": True,
        "stale": age > QUOTA_STALE_SECONDS,
        "planName": str(best.get("planName") or ""),
        "fetchedAt": str(best.get("fetchedAt") or ""),
        "fetchedEpoch": best_epoch if best_epoch > 0 else None,
        "buckets": list(best.get("buckets") or []),
        "elements": dict(best.get("elements") or {}),
        "error": "",
    }


def load_prefs() -> dict[str, Any]:
    path = _resolve_prefs_path()
    data = json.loads(json.dumps(DEFAULT_PREFS, ensure_ascii=False))
    source = _MEM_PREFS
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


def update_prefs(args: dict[str, Any]) -> dict[str, Any]:
    prefs = load_prefs()
    if args.get("selected_element"):
        prefs["selectedElement"] = normalize_element_key(str(args["selected_element"]))
    if "thinking_level" in args and args["thinking_level"] is not None:
        prefs["thinkingLevel"] = str(args["thinking_level"]).strip()
    if isinstance(args.get("favorites"), list):
        favs: list[str] = []
        for item in args["favorites"]:
            k = normalize_element_key(str(item))
            if k in ALL_SELECTABLE and k not in favs:
                favs.append(k)
        prefs["favorites"] = favs[:12]
    if args.get("view_mode") in ("table", "compact"):
        prefs["viewMode"] = args["view_mode"]
    if args.get("theme_mode") in ("studio-dark", "light", "host"):
        prefs["themeMode"] = args["theme_mode"]
    if "auto_handshake" in args:
        prefs["autoHandshake"] = bool(args["auto_handshake"])
    if "sound_enabled" in args:
        prefs["soundEnabled"] = bool(args["sound_enabled"])

    _MEM_PREFS.clear()
    _MEM_PREFS.update(json.loads(json.dumps(prefs, ensure_ascii=False)))
    path = _resolve_prefs_path()
    if path:
        try:
            path.write_text(json.dumps(prefs, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
    return prefs


def _tool(
    name: str,
    description: str,
    props: dict[str, Any] | None = None,
    required: list[str] | None = None,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    schema = {
        "type": "object",
        "properties": props or {},
        "required": required or [],
        "additionalProperties": False,
    }
    item: dict[str, Any] = {"name": name, "description": description, "inputSchema": schema}
    if meta:
        item["_meta"] = meta
    return item


APP_ONLY = {"ui": {"visibility": ["app"]}}
GLOBAL_ONLY_META = {
    "ui": {"resourceUri": URI},
    "com.google.antigravity/ui": {
        "entrypoints": [
            {"type": "global", "title": "⚗️ 元素周期表模型选择器"}
        ]
    },
}

TOOLS: list[dict[str, Any]] = [
    _tool(
        "open_periodic_table",
        "在左侧全局全屏页打开 ⚗️ 元素周期表模型选择器：118 号元素周期表宽屏速查、智能推荐、已下架归档备注、精确模型 ID 与指令复制（并高亮指引使用右侧 Sidecar 直切对话）。",
        props={
            "focus_element": {"type": "string", "description": "可选，初始聚焦的元素（如 Ne、C、H、He、Ar、K、Or-Ne、Or-C）。"},
            "task_filter": {"type": "string", "description": "可选，初始场景筛选（all / coding / reasoning / fast / orchestrator / image）。"},
            "prompt_draft": {"type": "string", "description": "可选，预填入输入框的任务草稿。"},
        },
        meta=GLOBAL_ONLY_META,
    ),
    _tool(
        "recommend_element",
        "根据任务描述与优先级，从元素周期表中推荐最合适的 Top 3 现役 Gemini 元素模型与建议思考深度（自动过滤已下架模型）。",
        props={
            "task": {"type": "string", "description": "需要完成的任务描述。"},
            "priority": {"type": "string", "description": "可选优先级：balanced / speed / quality / cost / image。"},
        },
        required=["task"],
    ),
    _tool(
        "get_catalog_state",
        "获取完整元素周期表目录、用户偏好与最新额度快照（仅面板调用）。",
        meta=APP_ONLY,
    ),
    _tool(
        "get_quota_snapshot",
        "只读获取本插件 Sidecar 同步的纯展示剩余额度快照（仅面板调用）。",
        meta=APP_ONLY,
    ),
    _tool(
        "save_preferences",
        "保存面板偏好（选中元素、思考深度、收藏夹、视图/主题模式与自动握手开关，仅面板调用）。",
        props={
            "selected_element": {"type": "string"},
            "thinking_level": {"type": "string"},
            "favorites": {"type": "array", "items": {"type": "string"}},
            "view_mode": {"type": "string"},
            "theme_mode": {"type": "string"},
            "auto_handshake": {"type": "boolean"},
            "sound_enabled": {"type": "boolean"},
        },
        meta=APP_ONLY,
    ),
]


def _valid_filter(raw: str | None) -> str:
    if not raw:
        return "all"
    allowed = {item["id"] for item in TASK_FILTERS}
    low = raw.strip().lower()
    return low if low in allowed else "all"


def invoke_tool(name: str, args: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    if name == "open_periodic_table":
        prefs = load_prefs()
        focus_raw = args.get("focus_element")
        initial_focus = normalize_element_key(str(focus_raw)) if focus_raw else prefs.get("selectedElement", "Ne")
        initial_filter = _valid_filter(args.get("task_filter"))
        prompt_draft = str(args.get("prompt_draft") or "")
        info = ALL_SELECTABLE[initial_focus]
        data = {
            "initialFocus": initial_focus,
            "initialFilter": initial_filter,
            "promptDraft": prompt_draft,
            "catalog": get_catalog_payload(),
            "prefs": prefs,
            "quota": load_quota_snapshot(),
        }
        return f"已打开 ⚗️ 元素周期表模型选择器（聚焦：{initial_focus} · {info['modelName']}）。", data

    if name == "recommend_element":
        result = recommend_models(str(args.get("task") or ""), str(args.get("priority") or "balanced"))
        lines = [f"针对「{result['task']}」（偏好：{result['priority']}），推荐现役元素如下："]
        for idx, rec in enumerate(result["recommendations"], start=1):
            lv = f" ({rec['recommendedThinkingLevel']})" if rec["recommendedThinkingLevel"] else ""
            lines.append(f"{idx}. {rec['sym']} · {rec['modelName']}{lv} — {rec['reason']}")
        return "\n".join(lines), result

    if name == "get_catalog_state":
        return "已加载元素周期表目录。", {
            "catalog": get_catalog_payload(),
            "prefs": load_prefs(),
            "quota": load_quota_snapshot(),
        }

    if name == "get_quota_snapshot":
        return "已加载剩余额度快照。", {"quota": load_quota_snapshot()}

    if name == "save_preferences":
        return "已保存面板偏好。", {"prefs": update_prefs(args)}

    raise ValueError(f"未知工具: {name}")


def dispatch(req: dict[str, Any]) -> dict[str, Any]:
    method = req["method"]
    params = req.get("params") or {}

    if method == "initialize":
        req_ver = params.get("protocolVersion")
        proto = req_ver if req_ver in SUPPORTED_PROTOCOLS else SUPPORTED_PROTOCOLS[0]
        return {
            "protocolVersion": proto,
            "capabilities": {"tools": {}, "resources": {}},
            "serverInfo": {"name": "periodic-table-models", "version": "1.5.0"},
        }
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "resources/list":
        return {
            "resources": [
                {
                    "uri": URI,
                    "name": "⚗️ 元素周期表模型选择器（全局全屏）",
                    "description": "左侧导航全屏元素周期表模型选择器速查与推荐视图（高亮指引右侧 Sidecar 直切对话）",
                    "mimeType": MIME,
                }
            ]
        }
    if method == "resources/templates/list":
        return {"resourceTemplates": []}
    if method == "resources/read":
        if params.get("uri") != URI:
            raise ValueError(f"未知资源 URI: {params.get('uri')}")
        html = HTML_PATH.read_text(encoding="utf-8")
        return {
            "contents": [
                {
                    "uri": URI,
                    "mimeType": MIME,
                    "text": html,
                    "_meta": {
                        "ui": {"prefersBorder": False},
                        "com.google.antigravity/ui": {"scrollable": False},
                    },
                }
            ]
        }
    if method == "tools/call":
        try:
            text, structured = invoke_tool(params["name"], params.get("arguments") or {})
            return {
                "content": [{"type": "text", "text": text}],
                "structuredContent": structured,
            }
        except Exception as exc:
            return {
                "isError": True,
                "content": [{"type": "text", "text": str(exc)}],
            }
    raise KeyError(f"不支持的方法: {method}")


def main() -> None:
    for line in sys.stdin:
        text = line.strip()
        if not text:
            continue
        req: dict[str, Any] = {}
        try:
            req = json.loads(text)
            if "id" not in req:
                continue
            reply: dict[str, Any] = {"result": dispatch(req)}
        except KeyError as exc:
            reply = {"error": {"code": -32601, "message": str(exc)}}
        except Exception as exc:
            reply = {"error": {"code": -32603, "message": str(exc)}}
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req.get("id"), **reply}, ensure_ascii=False) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
