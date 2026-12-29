# 本地接入

Codex 本地市场包含两个路径，`.agents/plugins/marketplace.json` 和 `plugins/sakura-dev/`。前者可从 `examples/marketplace.json` 复制到一个新的独立市场，后者使用经过校验的分发目录。已有个人市场应保留其名称和其他插件。只选择一个来源启用同名插件。

在新的隔离环境中检查示例市场时，设置 MARKET 为其根目录。

```sh
codex plugin marketplace add "$MARKET"
codex plugin add sakura-dev@sakura-local
codex plugin list --marketplace sakura-local --json
```

其他宿主使用规则时保留整个插件的相对目录结构，入口为 `skills/sakura-dev/SKILL.md`。若宿主只读取孤立的入口文件，先配置它能访问同一版本的 knowledge、templates 和 scripts。只有已验证的宿主能力才能计入安装结果。

## OpenCode

- 技能发现源包括全局 `~/.config/opencode/skills` 与兼容目录 `~/.claude/skills`、`~/.agents/skills`，项目级 `.opencode/skills` 与 `.claude/skills`、`.agents/skills`。同一技能 ID 靠后注册的来源覆盖靠前来源。仓库根的 `skills/` 本身不是 OpenCode 发现源，需安装或用配置声明。
- 全局接入时，将本仓库 `skills/`、`knowledge/`、`templates/` 一并复制到 `~/.config/opencode/`（保持三者同级）。技能正文以 `../../knowledge/OPERATING_MODEL.md`、`../../templates/lite/WORK.md` 等相对路径引用同级文件，只复制 `skills/` 会断链。项目级覆盖同理放到 `.opencode/skills/`＋`.opencode/knowledge/`＋`.opencode/templates/`，或在 `opencode.json(c)` 的 `skills` 数组里指向技能源目录（相对路径以当前工作目录为基，支持 `~/` 与绝对路径）。
- 每个 `SKILL.md` 的 frontmatter `description` 是 OpenCode 向模型公布该技能的依据，缺失则不会自动加载（仍可按 ID 显式调用）。技能 ID 由路径决定，即目录名 `sakura-*`。
- 配置与技能保存后由 OpenCode 自动热重载，也可执行 `/reload`。细节见官方文档的 Skills 与 Configuration 页。
- 运行只读检查时，`python3 scripts/sakura_check.py <项目目录>` 自动识别 Codex/OpenCode 布局，核对有效技能集完整性、相对引用可达性、工作单与 Git 状态。检查全局安装本身时对 `~/.config/opencode` 运行同一脚本。退出码 0 表示未触发提示、1 表示有记录需核对、2 表示检查未完成。

使用随包的检查命令时，保留根目录下的 scripts 和 skills 两个目录。检查目标插件目录时对照目标本身的七个入口，其他来源不会替代缺失的分发文件。
