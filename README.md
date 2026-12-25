# 元素周期表模型选择器

复刻 Google AI Studio 暗黑元素周期表风格的 Antigravity 全局插件。采用**零重叠双入口**设计：

| 入口位置 | 名称 | 作用 |
| :--- | :--- | :--- |
| **左侧项目列表上方（全屏 `global`）** | `⚗️ 元素周期表模型选择器` | 宽屏浏览完整 118 号元素周期表、**实时剩余额度（由本插件 Sidecar 同步）**、智能推荐、已下架归档备注、一键复制精确模型 ID 与指令，并在目标对话切换区高亮提示使用右侧 Sidecar 直切对话 |
| **右侧辅助边栏（唯一 `aux_pane`）** | `⚗️ 元素周期表模型选择器` | Sidecar 全能直切版：**实时剩余额度监控**、**工作区分类对话选择**、**当前对话直接切模型续聊**、**后台静默开新对话**、**派发指定模型子代理（不切主模型）** |

> 左侧全屏入口仅注册 `global`，右侧辅助边栏仅注册 Sidecar `aux_pane`，**不会出现两个重复的侧栏面板**。

## 核心亮点

- **完整 118 号元素周期表**（自适应等比缩放完整显示 18 列 + 可切换 `1:1滚动`，含可折叠镧系 57–71 与锕系 89–103）+ 紧凑点亮矩阵视图；
- **Sidecar 直切高亮指引**：左侧全局全屏页的目标对话切换区域高亮提示使用右侧 Sidecar 面板可直接切换对话（附 `Ctrl + Shift + B` 快捷键提示与一键复制呼出指令）；
- **实时剩余额度板块**（双入口同步展示）：由右侧 Sidecar 直连本地 `GetUserStatus` 并同步纯展示快照（无凭证）至本插件数据目录，两侧均显示账号套餐、Gemini 元素共享池 / 合作模型池剩余百分比进度条、重置倒计时与自动刷新（并同步在详情卡片显示当前元素余量）；
- **已下架模型归档备注与硬拦截**：`18 Ar`（Gemini 4 Argon，2026-12-15 停服）显式标注「已下架」角标与详细停服备注，并提供一键改选替代模型（`6 C` / `10 Ne`），前后端双重禁止用已下架模型开启新对话、切换模型或派发子代理；
- **三大直达操作**（右侧 Sidecar）：当前对话直接切模型续聊、后台静默开新对话（默认自动极短握手锁定模型）、派发指定模型子代理（不切主模型）；
- **目标对话按工作区分类**（右侧 Sidecar）：自动识别本地项目名与无工作区独立对话，支持下拉筛选、`<optgroup>` 分组展示，以及直接向指定工作区（含空工作区）后台新建对话；
- `19 K` **Nano Banana 🍌** 生图彩蛋格（粒子动效 + 风格快捷词）+ 连点左上角标题 5 次超频霓虹彩蛋；
- 动态调节思考深度（`Low` / `Medium` / `High` / `XHigh`）与高耗 Token 提示；
- 智能任务推荐（自动跳过已下架模型，仅推荐现役元素）。
## 环境要求

- **Google Antigravity**（桌面端 App，支持 Plugins / Sidecars / MCP Apps）
- **Python 3.10+**（零第三方依赖，仅使用标准库）
- **Node.js 18+**（用于启动 `global` 入口轻量 MCP 启动器 `scripts/start.mjs`）

## 安装方式

### 方式一：下载 Release 安装包（推荐）

1. 前往 [Releases](https://github.com/Nobody0803102/antigravity-periodic-table-models/releases/latest) 下载 `periodic-table-models-v1.3.0.zip`；
2. 将压缩包解压到 Antigravity 全局插件目录（解压后应为 `<插件目录>/periodic-table-models/plugin.json`）：
   - **Windows**：`%USERPROFILE%\.gemini\config\plugins\`
   - **macOS / Linux**：`~/.gemini/config/plugins/`
3. 在 Antigravity 的 **Plugins → Installed** 中确认 **元素周期表模型选择器** 已启用（首次加载可重启一次客户端以刷新左侧与右侧入口）。

### 方式二：从源码安装

**Windows (PowerShell)：**
```powershell
git clone https://github.com/Nobody0803102/antigravity-periodic-table-models.git "$env:USERPROFILE\.gemini\config\plugins\periodic-table-models"
```

**macOS / Linux：**
```bash
git clone https://github.com/Nobody0803102/antigravity-periodic-table-models.git ~/.gemini/config/plugins/periodic-table-models
```

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
