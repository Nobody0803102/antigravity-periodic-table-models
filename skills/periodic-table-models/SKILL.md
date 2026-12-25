---
name: periodic-table-models
description: 复刻 Google AI Studio 元素周期表风格的统一模型选择器：左侧全局全屏速查入口（高亮提示使用 Sidecar 直切对话）+ 右侧辅助边栏 Sidecar 唯一全能直切面板（实时剩余额度、工作区分类对话、已下架拦截、当前对话直切、后台开新对话、派发子代理与 19 K Nano Banana 彩蛋）。
---

# 元素周期表模型选择器（零重叠双入口）

同一个插件内两个入口分工明确、互不重复：

1. **左侧项目列表上方（全屏 `global` 入口）**：`⚗️ 元素周期表模型选择器`（由 MCP App `open_periodic_table` **仅注册 `global`** 提供）——宽屏 118 号元素周期表速查、智能推荐、已下架归档备注、一键复制精确模型 ID 与指令，并在目标对话切换区高亮提示使用右侧 Sidecar 面板直接切换对话。
2. **右侧辅助边栏（唯一 `aux_pane` 入口）**：`[⚗️ 元素周期表模型选择器](sidecar://periodic-table-models/periodic_panel/ui.html)`（由 Sidecar `sidecars/periodic_panel` 提供）——实时剩余额度监控、工作区分类选对话、当前对话直切模型续聊、后台静默开新对话与派发指定模型子代理。

## 可用 MCP 工具

- `open_periodic_table(focus_element?, task_filter?, prompt_draft?)`：打开左侧全局元素周期表全屏视图。
- `recommend_element(task, priority?)`：按任务与优先级（`balanced` / `speed` / `quality` / `cost` / `image`）推荐 Top 3 现役元素及思考深度（自动过滤已下架模型）。

## 元素 → 模型映射表

| 元素 | 模型名 | 状态 / 定位 | 思考深度 | 子代理 `Model` | 精确对话模型 ID（回退别名） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1 H` | Gemini 4 Hydrogen | 现役 · 全套餐可用（默认高速执行位已由 `2 He` 接棒） | Low / **Medium** / High / XHigh | `Gemini Hydrogen ({level})` | `gemini-4-hydrogen-{level}`（`flash`） |
| `2 He` | Gemini Helium | 现役 · 极速性价比 / 并行快手 | Low / Medium / **High** / XHigh（支持 Minimal） | `Gemini Helium ({level})` | `gemini-helium-{level}`（`flash_lite`） |
| `6 C` | Gemini 4 Carbon | 现役 · 旗舰深思大脑 / 架构攻坚 | Low / **Medium** / High | `Gemini Carbon ({level})` | `gemini-4-carbon-{level}`（`pro`） |
| `10 Ne` | Gemini 4 Neon | 现役 · 代码工程主力 / 长活专家 | Low / Medium / **High** / XHigh | `Gemini Neon ({level})` | `gemini-4-neon-{level}`（`pro`） |
| `18 Ar` | Gemini 4 Argon | ⛔ **已下架（2026-12-15 停服归档，禁止新建对话）** | 不可用 | 不可用（请改用 `C` / `Ne`） | 已禁用 |
| `19 K` | Nano Banana 🍌 | 现役 · 钾元素生图彩蛋 | 创意快捷词 | `image-generator`（`TypeName`） | 不适用（直接派发 `image-generator`） |
| `Or-Ne` | Orchestrator (Neon) | 现役 · 双核编排：Neon 规划 + 高速执行 | 混合编排 | `Orchestrator (Neon)` | `gemini-pro-orchestrator-neon`（`pro`） |
| `Or-C` | Orchestrator (Carbon) | 现役 · 双核编排：Carbon 规划 + 高速执行 | 混合编排 | `Orchestrator (Carbon)` | `gemini-pro-orchestrator`（`pro`） |
