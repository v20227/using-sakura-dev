# 兼容性说明

## 支持范围

| 环境 | 状态 | 说明 |
|---|---|---|
| ChatGPT 桌面应用 | 支持 | 可在 ChatGPT 对话或其中的 Codex 中安装并使用；安装或更新后开启新的对话。 |
| Codex CLI | 支持 | 通过插件目录或已配置的 marketplace 安装，安装或更新后开启新的会话。 |
| Codex IDE 扩展 | 暂不支持 | 当前插件机制不适用于 IDE 扩展。 |
| 直接运行 GitHub 仓库 | 不是运行环境 | 仓库是插件根目录，需要由支持插件的宿主加载。 |

## 版本策略

公开版本使用固定宽度显示版本，例如 `0.100.12`，机器 manifest 使用兼容的语义版本形式，例如 `0.100.12+codex.20260910013333`。稳定使用时优先固定到 GitHub Release 对应的 Tag，而不是长期跟随 `main`。

普通 PR 不要求贡献者修改版本号。维护者在正式公开发布或已确认的 Bug 修复合并时统一递增版本，并同步更新 `CHANGELOG.md`、README 和开发报告。

## 行为限制

- Skill 的实际回答会受到 Codex 宿主、模型、会话上下文、项目文件和用户授权影响；它不是确定性运行时程序。
- Sakura Dev 不提供沙箱、权限系统、密钥托管、服务器、数据库或外部服务连接。
- `sakura-security` 提供审查指导和证据要求，不能替代 GitHub 分支保护、凭据轮换、CI 或专门的安全扫描器。
- 当前公开仓库的安装流程和冒烟验证以人工检查为主，完整插件安装流程尚未自动化。

## 验证入口

公开发布前运行 [公开验证清单](PUBLIC_VERIFICATION.md)。发布脚本和允许发布的文件边界见 [发布流程](RELEASE_PROCESS.md)。marketplace 条目示例见 [MARKETPLACE_EXAMPLE.md](MARKETPLACE_EXAMPLE.md)。
