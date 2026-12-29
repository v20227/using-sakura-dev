# Reference: DeepSeek Harness (DSH) Cordis Plugin Baseline

Load this reference when building or modifying a DeepSeek Harness (`dsh`) plugin (`v0.2.3+`, Node.js `>=24.22.3` or `>=26.13.1`).

## Architecture & Latest DSH Rules
- DSH is an all-plugin Cordis agent harness: keep Host services (local file I/O, persistence) cleanly separated from Client/Web UI panels.
- Follow DSH's built-in **`dsh-doc`** skill (which replaced legacy `cordis-plugin-development`) and call read-only **`cordis_inspect`** first to verify live runtime APIs rather than guessing.
- Package every plugin as a standard Node Bundle declaring `dsh.bundle.patch` in `package.json` (e.g., `"dsh": { "bundle": { "patch": "./cordis.patch.yml" } }`) with a matching `cordis.patch.yml` (`- insert: [...]`).
- **Hard installation boundary:** Build and test inside your normal workspace. **Never** manually edit `$DSH_HOME`, profile `package.json`, or profile `cordis.patch.yml`, and never run `pnpm` inside `$DSH_HOME`. Always install via `plugin_manager` (`install_bundle` with absolute workspace path) or the DSH Web Plugins UI.
- For MVP local tools, store state in a single local JSON/Markdown file inside the workspace or plugin data directory without adding external databases or unrequested LLM tool calls.

## Local Verification
- Confirm the plugin bundle builds cleanly with zero TypeScript/lint errors.
- Install via `plugin_manager.install_bundle` (HMR hot-reloads when enabled; otherwise restart DSH), verify the panel mounts with zero console errors, and confirm data survives a full refresh/restart.
