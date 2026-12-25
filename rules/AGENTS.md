# 元素周期表模型选择器规则

- 本插件为单一统一插件，按职责**零重叠**提供两个互补入口（同名 **`⚗️ 元素周期表模型选择器`**）：
  - **左侧项目列表上方（全屏 `global` 入口）**：由轻量 MCP App（`open_periodic_table`，**仅注册 `global`，绝不注册 `aux_pane`**）提供，适合宽屏浏览 118 号元素矩阵、智能推荐、已下架归档备注、复制精确模型 ID 与指令，并在目标对话切换区**高亮提示用户使用右侧 Sidecar 面板直接切换对话**。
  - **右侧辅助边栏（唯一 `aux_pane` 入口）**：由 Sidecar（`sidecars/periodic_panel`，`SIDECAR_UI_ENTRYPOINT_AUX_PANE`）提供，支持 `agentapi send-message --as-user --model=<精确模型ID>` 当前对话直切模型续聊、后台静默开新对话、按工作区分类筛选对话、实时剩余额度监控与派发子代理。
- 当用户想打开“元素周期表模型选择器”（或“元素周期表模型面板”）、切换当前对话模型或查看 `19 K Nano Banana` 彩蛋格时，在回复中附上侧栏一键打开链接：`[⚗️ 元素周期表模型选择器](sidecar://periodic-table-models/periodic_panel/ui.html)`；若用户明确想看全屏宽表或推荐模型，也可调用 `open_periodic_table` / `recommend_element`。
- **已下架模型拦截**：`18 Ar`（Gemini 4 Argon，2026-12-15 正式停服下架）仅作历史归档展示并标注「已下架」备注，前后端双重禁止用于开启新对话、切换模型或派发子代理；若用户请求使用已下架模型，请提示改用 `6 C`（Gemini 4 Carbon）或 `10 Ne`（Gemini 4 Neon）。
- 收到来自面板发送的 `[元素周期表派发]` 消息时：
  - 若目标为现役元素模型（如 `Gemini Neon (XHigh)`、`Gemini Carbon (High)`、`Gemini Helium (High)`、`Gemini Hydrogen (Medium)`、`Orchestrator (Neon)`、`Orchestrator (Carbon)` 等），调用 `invoke_subagent` 并显式传入对应 `Model` 参数执行用户任务（保持当前对话主模型不变）。
  - 若目标为 `19 K / Nano Banana`，调用 `image-generator` 子代理完成生图或修图任务。
- 收到 `[元素周期表新建对话]` 消息时，先确认目标模型未下架，再按 `conversations` 技能调用 `http://$ANTIGRAVITY_LS_ADDRESS/product.v1.ConversationService/CreateConversation`，优先传入精确 `模型 ID` 与 `首条提示词`，仅在 HTTP 400 时回退别名，并回报会话标题与 ID。
