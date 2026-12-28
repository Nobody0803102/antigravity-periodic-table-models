# ⚗️ 元素周期表模型选择器

**简体中文** | [English](./README.en.md)

复刻 Google AI Studio 暗黑元素周期表风格的 **Google Antigravity** 全局插件。采用**零重叠双入口**设计：

| 入口位置 | 名称 | 作用 |
| :--- | :--- | :--- |
| **左侧项目列表上方（全屏 `global`）** | `⚗️ 元素周期表模型选择器` | 宽屏浏览完整 118 号元素周期表、**实时剩余额度（由本插件 Sidecar 同步）**、智能推荐、已下架归档备注、一键复制精确模型 ID 与指令，并在目标对话切换区高亮提示使用右侧 Sidecar 直切对话 |
| **右侧辅助边栏（唯一 `aux_pane`）** | `⚗️ 元素周期表模型选择器` | Sidecar 全能直切版：**实时剩余额度监控**、**工作区分类对话选择**、**当前对话直接切模型续聊**、**后台静默开新对话**、**派发指定模型子代理（不切主模型）** |

> 左侧全屏入口仅注册 `global`，右侧辅助边栏仅注册 Sidecar `aux_pane`，**不会出现两个重复的侧栏面板**。

## 核心亮点

- **完整 118 号元素周期表**：自适应等比缩放完整显示 18 列 + 一键切换 `1:1滚动`，含可折叠镧系（57–71）与锕系（89–103），以及紧凑点亮矩阵视图；
- **118 号元素正规化学简介 & 元素发现史**：每个元素详情卡（含点亮化学元素与未解锁元素格）均附带简短正规的中文化学元素简介（与现有模型说明分行显示）及 AI Studio 风格的 **`Discovered by ...` 元素发现史**；周期表中央展示框（`.spotlight`）底部同步呈现精简版简介（悬停可查看完整版）；
- **定向开放模型展示 (`22 Ti` / Gemini Titanium)**：同步复刻 Google AI Studio 的 `22 Ti`（带 `↗` 角标与官方公告外链，`Only available for cyber defenders`），前后端双重拦截在个人端直接建对话/切模型，智能推荐自动跳过；
- **Sidecar 直切高亮指引**：左侧全局全屏页的目标对话切换区高亮提示使用右侧 Sidecar 面板直接切换对话（附快捷键提示与一键复制呼出指令）；
- **实时剩余额度板块**（双入口同步展示）：由右侧 Sidecar 直连本地 `GetUserStatus` 并同步纯展示快照（无任何凭证）至本插件数据目录，两侧均显示账号套餐、Gemini 元素共享池 / 合作模型池剩余百分比进度条、重置倒计时与 15 秒自动刷新（并同步在详情卡显示当前元素余量）；
- **已下架模型归档备注与硬拦截**：`18 Ar`（Gemini 4 Argon，2026-12-15 停服）显式标注「已下架」角标与详细停服备注，并提供一键改选替代模型（`6 C` / `10 Ne`），前后端双重禁止使用已下架模型开启新对话、切换模型或派发子代理；
- **三大直达操作**（右侧 Sidecar）：按所选模型直接向当前对话发消息、后台静默开新对话、派发指定模型子代理（不切主模型）；推荐直接把任务填在面板输入框中发送（官方接口会严格按所选模型执行本轮，不会改写桌面端主输入框左下角模型下拉框状态）；
- **目标对话按工作区分类**（右侧 Sidecar）：自动识别本地项目名与无工作区独立对话，支持下拉筛选、`<optgroup>` 分组展示，以及直接向指定工作区（含空工作区）后台新建对话；
- **元素专属点击音效**（Web Audio API 零依赖实时合成，无需外部音频文件）：点击 `H / He / C / Ne / Ar / K / Or·Ne / Or·C` 各有差异化音色（晶体高频、气泡上扬、旗舰低音和弦、霓虹泛音、下架提示音、香蕉滑音、双核接力和弦），未解锁元素格按原子序数呈柔和音阶微触感，支持思考深度递增音高、超频彩蛋琶音与顶栏 **`🔊 音效 / 🔇 静音`** 一键开关（偏好自动持久化）；
- **`19 K` Nano Banana 🍌 生图彩蛋格**：内置官方原梗 *"Every banana is packed with potassium (K). Except one."* + 粒子动效 + 风格快捷词，一键派发 `image-generator` 子代理生图/修图；
- **动态思考深度调节**：支持 `Low` / `Medium` / `High` / `XHigh` 与高耗 Token 提示，`Or·Ne` / `Or·C` 高亮标注设置路径；
- **智能任务推荐**：输入一句任务描述推荐 Top 3 现役元素与思考深度（自动过滤已下架模型）。

## 元素 → 模型映射表

| 元素 | 模型名 | 状态 / 定位 | 思考深度 | 子代理 `Model` | 精确对话模型 ID（回退别名） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1 H` | Gemini 4 Hydrogen | 现役 · 全套餐可用（默认高速执行位已由 `2 He` 接棒） | Low / **Medium** / High / XHigh | `Gemini Hydrogen ({level})` | `gemini-4-hydrogen-{level}`（`flash`） |
| `2 He` | Gemini Helium | 现役 · 极速性价比 / 并行快手 | Low / Medium / **High** / XHigh（支持 Minimal） | `Gemini Helium ({level})` | `gemini-helium-{level}`（`flash_lite`） |
| `6 C` | Gemini 4 Carbon | 现役 · 旗舰深思大脑 / 架构攻坚 | Low / **Medium** / High | `Gemini Carbon ({level})` | `gemini-4-carbon-{level}`（`pro`） |
| `10 Ne` | Gemini 4 Neon | 现役 · 代码工程主力 / 长活专家 | Low / Medium / **High** / XHigh | `Gemini Neon ({level})` | `gemini-4-neon-{level}`（`pro`） |
| `18 Ar` | Gemini 4 Argon | ⛔ **已下架（2026-12-15 停服归档，禁止新建对话）** | 不可用 | 不可用（请改用 `C` / `Ne`） | 已禁用 |
| `22 Ti` | Gemini Titanium | 🛡️ **定向开放（Only available for cyber defenders）** | 不可用 | 不可用（附官方公告外链） | 已拦截 |
| `19 K` | Nano Banana 🍌 | 现役 · 钾元素生图彩蛋 | 创意快捷词 | `image-generator`（`TypeName`） | 不适用（直接派发 `image-generator`） |
| `Or·Ne` | Orchestrator (Neon) | 现役 · 双核编排：Neon 规划 + 高速执行 | 见下方设置提示 | `Orchestrator (Neon)` | `gemini-pro-orchestrator-neon`（`pro`） |
| `Or·C` | Orchestrator (Carbon) | 现役 · 双核编排：Carbon 规划 + 高速执行 | 见下方设置提示 | `Orchestrator (Carbon)` | `gemini-pro-orchestrator`（`pro`） |

## 菜单触发方式与使用方式

### 1. 触发入口（4 种官方方式）

1. **左侧项目列表上方（`global` 全屏入口）**：点击左侧导航栏 **Projects 上方 / Plugins 区** 的 `⚗️ 元素周期表模型选择器`，以宽屏海报模式浏览 118 号元素周期表、查看同步剩余额度与智能推荐；
2. **右侧 Overview 面板**：按 `Ctrl + Alt + O`（macOS：`Cmd + Option + O`）打开 Overview 面板，鼠标悬停顶部 **Plugins** 行 → 选择 **`⚗️ 元素周期表模型选择器`**；
3. **侧栏 `+` / `⋯` 菜单**：在右侧辅助边栏点击 **`+`（New Tab）**，或点击对话顶部 **`⋯` → Plugins** 直接打开面板；
4. **对话口令呼出 + 固定快捷键（最推荐）**：在任意对话发送 **`打开元素周期表模型选择器`**，点击回复中的药丸按钮打开右侧面板；打开后**右键标签页 → `Pin Tab`（固定标签页）**，之后随时按 **`Ctrl + Shift + B`**（macOS：`Cmd + Shift + B`）即可一键弹出/收起。

### 2. 常用操作说明

- **按所选模型发送消息 / 切模型**：在右侧 Sidecar 面板顶部选定工作区与目标对话，点击元素格并调整思考深度，推荐直接在面板底部「任务 / 首条消息」输入框填入真实任务再点 **`🔄 切当前对话到此模型并发送`**（留空且开启自动握手时，仅会以所选模型跑一轮极短握手）。
- **按工作区后台静默开新对话**：在 `#workspaceSelect` 下拉框中选择目标工作区（含当前暂无会话的空工作区）或 `独立对话（无工作区）`，推荐直接填写首条任务后点击 **`🚀 后台直接开 <元素> 新对话`**，会在后台直接创建、绑定工作区并按所选模型执行首轮。

> **使用提示（模型作用域说明）**：官方 `ConversationService/CreateConversation` 与 `agentapi send-message --as-user --model=...` 会严格按所选元素模型执行**本次从面板发出的那一轮**，但受平台接口限制，**不会同步改写 Antigravity 桌面端主输入框左下角的模型下拉框**。因此推荐直接在右侧面板底部的输入框里写好真实任务再发送，本轮即可 100% 按目标元素模型执行；如果使用空握手建对话后再切回主输入框手动打字续聊，请顺手确认左下角下拉框选中的模型（`Or·C` / `Or·Ne` 在桌面端的默认规划模型同时受 **`Settings > Models & Usage > Orchestrator Settings`** 控制）。
- **派发指定模型子代理（不切主模型）**：输入任务描述后点击 **`⚡ 派发 <模型> 子代理`**；选中 **`19 K` Nano Banana 🍌** 可点选风格快捷词直接派发生图/修图子代理。
- **实时剩余额度与智能推荐**：顶部自动显示套餐、共享池剩余百分比与每秒更新重置倒计时（每 15 秒自动刷新，也可点 **`↻ 刷新额度`**）；在推荐输入框输入一句任务描述即可推荐 Top 3 现役元素。
- **调整 Orchestrator 思考深度**：因 `Or·Ne` / `Or·C` 底层为固定模型 ID，如需修改其规划/执行思考深度，请前往 **`Settings > Models & Usage > Orchestrator Settings`**，或在对话框下方模型选择器中**悬停 `Orchestrator`** 临时调整。
- **视图与隐藏彩蛋**：顶部一键切换 **`完整周期表` / `点亮矩阵`** 与 **`暗夜霓虹` / `浅色`**（全局页额外支持 `跟随宿主`）；底栏支持 **`适配全表` / `切1:1滚动`** 与折叠镧系/锕系；**连点左上角标题 5 次**可触发全周期表超频霓虹彩蛋。

## 环境要求

- **Google Antigravity**（桌面端 App，支持 Plugins / Sidecars / MCP Apps）
- **Python 3.10+**（零第三方依赖，仅使用标准库）
- **Node.js 18+**（用于启动 `global` 入口轻量 MCP 启动器 `scripts/start.mjs`）

## 安装方式

### 方式一：下载 Release 安装包（推荐）

1. 前往 [Releases](https://github.com/Nobody0803102/antigravity-periodic-table-models/releases/latest) 下载 `periodic-table-models-v1.5.0.zip`；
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

## 贡献者

- **[@Nobody0803102](https://github.com/Nobody0803102)** — 项目发起人与维护者
- **Antigravity（Google DeepMind AI Assistant）** — AI 协作开发（架构设计、全栈实现与自动化验证）

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
