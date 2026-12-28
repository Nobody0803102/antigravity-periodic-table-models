# ⚗️ Periodic Table Model Selector

[简体中文](./README.md) | **English**

A **Google Antigravity** global plugin inspired by the dark neon Periodic Table model selector in Google AI Studio. Built with a **zero-overlap dual-entrypoint** architecture:

| Entrypoint | Display Name | Purpose |
| :--- | :--- | :--- |
| **Left sidebar above Projects (`global`)** | `⚗️ 元素周期表模型选择器` | Full-width 118-element periodic table explorer, **live remaining quota (synced by the plugin's Sidecar)**, smart recommender, deprecated-model archive notes, one-click exact model ID / prompt copy, and a highlighted callout guiding you to the Sidecar pane for direct conversation switching |
| **Right auxiliary side pane (only `aux_pane`)** | `⚗️ 元素周期表模型选择器` | Full-featured Sidecar switcher: **live remaining quota monitoring**, **workspace-grouped conversation picker**, **in-place model switching**, **silent background new-conversation creation**, and **targeted subagent dispatch** |

> The left full-page entry registers only `global`, and the right side pane registers only the Sidecar `aux_pane` — so **no duplicate side-pane tabs** ever appear.

## Core Highlights

- **Full 118-element Periodic Table**: Responsive proportional scaling fits all 18 columns cleanly inside narrow panes (with a `1:1 Scroll` toggle), collapsible lanthanides (57–71) and actinides (89–103), plus a compact lit-elements matrix view.
- **Chemistry Brief & Discovery Credits for All 118 Elements**: Every chemical element tile (both active and locked) displays a concise formal chemistry overview on its own separate line plus an AI Studio–style **`Discovered by ...`** credit, while the central spotlight card shows a compact preview (hover for the full text).
- **Restricted Model Tile (`22 Ti` / Gemini Titanium)**: Mirrors Google AI Studio's `22 Ti` tile (`↗` badge + official announcement link, *Only available for cyber defenders*), blocked in both frontend and backend for personal chats and skipped by the recommender.
- **Highlighted Sidecar Direct-Switch Callout**: The left global view highlights the right-hand Sidecar pane as the direct way to switch conversation models, with shortcut tips and a one-click copy trigger command.
- **Live Remaining Quota Panel** (both entrypoints): The right Sidecar calls local `GetUserStatus` directly (using only official injected env vars, zero process scanning) and atomically writes a credential-free display snapshot (`quota_snapshot.json`) into the plugin's own data directory for the global view. Both views show plan badges, color-coded shared-pool progress bars, live reset countdowns, and 15s auto-refresh, plus a per-element bar inside the inspector.
- **Deprecated Model Archive & Hard Block**: `18 Ar` (Gemini 4 Argon, retired 2026-12-15) is clearly badged as deprecated with retirement notes and quick-jump buttons to `6 C` / `10 Ne`. Both frontend and backend block creating new conversations, switching models, or dispatching subagents on deprecated models, and the recommender skips them automatically.
- **Three One-Click Actions** (right Sidecar): switch the active conversation to the chosen model (with default auto-handshake when prompt is empty), silently start a new conversation in any selected workspace, or dispatch a subagent with a specific model without changing the main conversation model.
- **Workspace-Grouped Conversation Picker** (right Sidecar): reads local project names read-only, groups conversations with `<optgroup>`, filters by workspace (including empty workspaces and standalone chats), and targets the chosen workspace when creating new conversations.
- **Element Signature Sound Effects** (zero-dependency Web Audio API synthesizer, no audio assets): distinct synthesized timbres for `H`, `He`, `C`, `Ne`, `Ar`, `K`, `Or·Ne`, and `Or·C`, atomic-number pitch scale for locked tiles, rising tones for thinking levels, overclock easter-egg arpeggio, plus a persisted **`🔊 音效 / 🔇 静音`** toggle in the top bar.
- **`19 K` Nano Banana 🍌 Easter Egg**: Official quote *"Every banana is packed with potassium (K). Except one."* + particle burst + style preset chips dispatching straight to `image-generator`.
- **Dynamic Thinking Levels**: `Low` / `Medium` / `High` / `XHigh` selector with heavy-token warnings, and highlighted configuration hints for `Or·Ne` / `Or·C`.
- **Smart Task Recommender**: Describe a task in one sentence to get the top 3 active elements and suggested thinking levels.

## Element → Model Mapping

| Element | Model | Status / Role | Thinking Level | Subagent `Model` | Exact Conversation Model ID (Fallback) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1 H` | Gemini 4 Hydrogen | Active · Available on all plans (`2 He` is now the default fast executor) | Low / **Medium** / High / XHigh | `Gemini Hydrogen ({level})` | `gemini-4-hydrogen-{level}` (`flash`) |
| `2 He` | Gemini Helium | Active · Ultra-fast / high-efficiency worker | Low / Medium / **High** / XHigh (Minimal via API) | `Gemini Helium ({level})` | `gemini-helium-{level}` (`flash_lite`) |
| `6 C` | Gemini 4 Carbon | Active · Flagship deep reasoning & architecture | Low / **Medium** / High | `Gemini Carbon ({level})` | `gemini-4-carbon-{level}` (`pro`) |
| `10 Ne` | Gemini 4 Neon | Active · Coding & multi-file engineering workhorse | Low / Medium / **High** / XHigh | `Gemini Neon ({level})` | `gemini-4-neon-{level}` (`pro`) |
| `18 Ar` | Gemini 4 Argon | ⛔ **Deprecated (retired 2026-12-15, blocked for new chats)** | Unavailable | Unavailable (use `C` / `Ne`) | Disabled |
| `22 Ti` | Gemini Titanium | 🛡️ **Restricted (Only available for cyber defenders)** | Unavailable | Unavailable (links to announcement) | Blocked |
| `19 K` | Nano Banana 🍌 | Active · Potassium image-gen easter egg | Style presets | `image-generator` (`TypeName`) | N/A (dispatches `image-generator`) |
| `Or·Ne` | Orchestrator (Neon) | Active · Dual-core: Neon planner + fast executor | See note below | `Orchestrator (Neon)` | `gemini-pro-orchestrator-neon` (`pro`) |
| `Or·C` | Orchestrator (Carbon) | Active · Dual-core: Carbon planner + fast executor | See note below | `Orchestrator (Carbon)` | `gemini-pro-orchestrator` (`pro`) |

## How to Open (Menu Triggers & Shortcuts) & Usage Guide

### 1. Menu Triggers & Shortcuts (4 Official Ways)

1. **Left Sidebar Above Projects (`global` full-page view)**: Click `⚗️ 元素周期表模型选择器` in the Plugins area above Projects for a wide-screen periodic table explorer, synced quota view, and smart recommender.
2. **Overview Panel**: Press `Ctrl + Alt + O` (macOS: `Cmd + Option + O`), hover over **Plugins** at the top of the Overview panel, and select **`⚗️ 元素周期表模型选择器`**.
3. **Side Panel `+` / `⋯` Menu**: Click **`+` (New Tab)** in the right auxiliary side pane, or click **`⋯` → Plugins** at the top of a conversation.
4. **Chat Trigger + Pinned Shortcut (Recommended)**: Send **`打开元素周期表模型选择器`** in any conversation and click the returned pill to open the right Sidecar pane. Right-click its tab → **`Pin Tab`**, then toggle it anytime with **`Ctrl + Shift + B`** (macOS: `Cmd + Shift + B`).

### 2. Common Workflows

- **Switch / Dispatch on Selected Model**: In the right Sidecar pane, pick a workspace and target conversation, click an element tile and thinking level, and (recommended) enter your actual task in the panel input box before clicking **Switch & Send**. With auto-handshake enabled (on by default), leaving the box empty sends a tiny handshake turn using the chosen model.
- **Create a New Conversation in a Specific Workspace**: Choose any workspace (including empty workspaces) or standalone mode from the workspace filter dropdown, enter your opening task (recommended), and click **New Conversation** to create it silently in the background.

> **Note (Model Scope)**: The official `ConversationService/CreateConversation` and `agentapi send-message --as-user --model=...` APIs execute the **dispatched turn** strictly on your chosen element model, but they cannot update the Antigravity desktop composer's bottom-left model dropdown. For guaranteed execution on the chosen model, enter your task directly in the Sidecar panel's input box before clicking send; if you use an empty handshake and switch back to typing in the main composer, double-check the bottom-left dropdown (`Or·C` / `Or·Ne` default planner in the desktop UI is also governed by **`Settings > Models & Usage > Orchestrator Settings`**).
- **Dispatch a Subagent (Keep Main Model Unchanged)**: Enter a task prompt and click **Dispatch Subagent**. Selecting **`19 K` Nano Banana 🍌** lets you attach style presets and invoke `image-generator`.
- **Live Quota & Smart Recommendations**: The top quota bar displays your plan, shared pools, color-coded progress bars, and live reset countdowns (auto-refresh every 15s + manual refresh button). Type any task into the recommender bar to highlight the top 3 active elements.
- **Adjust Orchestrator Thinking Depth**: `Or·Ne` and `Or·C` map to fixed backend model IDs. Configure planner/executor effort under **`Settings > Models & Usage > Orchestrator Settings`**, or hover **`Orchestrator`** inside the native model selector below the composer for a single-conversation override.
- **Views & Hidden Easter Egg**: Switch between Full Table / Compact Matrix and Dark Neon / Light themes (plus Follow Host in the global view); toggle `Fit Table` / `1:1 Scroll` and collapse lanthanides/actinides from the footer; **click the top-left title 5 times** for the rainbow overclock neon mode.

## Requirements

- **Google Antigravity** (Desktop App with Plugins / Sidecars / MCP Apps support)
- **Python 3.10+** (zero third-party dependencies — stdlib only)
- **Node.js 18+** (launches the lightweight `global` MCP stdio wrapper `scripts/start.mjs`)

## Installation

### Option 1: Download Release Archive (Recommended)

1. Download `periodic-table-models-v1.5.0.zip` from [Releases](https://github.com/Nobody0803102/antigravity-periodic-table-models/releases/latest);
2. Extract it into your Antigravity global plugins directory (ensure `<plugins-dir>/periodic-table-models/plugin.json` exists):
   - **Windows**: `%USERPROFILE%\.gemini\config\plugins\`
   - **macOS / Linux**: `~/.gemini/config/plugins/`
3. Confirm the plugin is enabled under **Plugins → Installed** (restart the desktop app once if sidebar entries haven't refreshed yet).

### Option 2: Clone from Source

**Windows (PowerShell):**
```powershell
git clone https://github.com/Nobody0803102/antigravity-periodic-table-models.git "$env:USERPROFILE\.gemini\config\plugins\periodic-table-models"
```

**macOS / Linux:**
```bash
git clone https://github.com/Nobody0803102/antigravity-periodic-table-models.git ~/.gemini/config/plugins/periodic-table-models
```

## Contributors

- **[@Nobody0803102](https://github.com/Nobody0803102)** — Creator & Maintainer
- **Antigravity (Google DeepMind AI Assistant)** — AI Co-Developer (architecture design, full-stack implementation, and automated verification)

## License

Released under the [MIT License](./LICENSE).
