# 贡献指南

感谢你帮助改进 Sakura Dev。

Sakura Dev 是面向 Codex 的公开工作流插件。欢迎通过 Pull Request 改进 Skill 指令、知识规则、模板、用户文档和公开发布流程。每个改动都应该保持现有 Skill 的职责边界，并能通过清晰的检查说明它解决了什么问题。

## 贡献范围

可以贡献：

- Skill 的行为说明、边界和示例；
- README、开发报告和其他面向使用者的文档；
- `templates/` 中不含项目数据的空白模板；
- manifest、目录结构和发布检查的改进。

不要提交：

- `evals/scenarios.md` 或 `evals/` 下的其他内容；
- `archive/` 中的历史材料；
- 项目专属的 `.sakura/`、PRD、状态、证据、任务交接、原始日志或内部记录；
- API Key、Token、密码、私钥、Cookie 或其他凭据；
- 本机用户名、绝对路径、内部仓库地址、私人邮箱和未公开业务信息；
- 构建缓存、临时文件或与本次改动无关的生成文件。

## 推荐流程

1. 从 [using-sakura-dev](https://github.com/v20227/using-sakura-dev) Fork 一份到自己的 GitHub 账号。
2. 从 Fork 创建独立分支。推荐使用以下前缀：
   - `docs/`：文档修改；
   - `feat/`：新增能力；
   - `fix/`：问题修复；
   - `chore/`：维护和结构调整。
3. 保持每个分支只解决一个清晰的问题。
4. 提交 commit，并在 commit 或 PR 中说明用户能观察到的变化。
5. 将分支推送到自己的 Fork，向本仓库的 `main` 提交 Pull Request。
6. 根据审查意见更新同一个 PR，不要为每条意见创建新的 PR。

## 提交前检查

- `.codex-plugin/plugin.json` 仍然是合法 JSON，插件名称和 Skill 入口没有被意外改变；
- 修改过的 Skill 仍有有效的 front matter，名称与目录职责一致；
- README、开发报告和链接没有失效或互相矛盾；
- 改动没有扩大既定的 Skill 职责，也没有引入未经说明的运行时依赖；
- 已检查变更树，确认没有 `evals/`、`archive/`、项目内部记录、敏感信息或本机路径；
- PR 描述中写明了修改目的、主要文件、验证方式和已知限制；
- 普通贡献 PR 不要自行修改版本号；维护者会在正式公开发布或已确认的 Bug 修复合并时统一更新版本信息。

## Pull Request 要求

PR 标题应简短说明结果，例如：

```text
Improve security review guidance
Clarify installation steps
Fix release boundary documentation
```

PR 描述至少应回答：

1. 这次改动解决了什么问题？
2. 哪些文件发生了变化？
3. 做了哪些验证？
4. 是否涉及公开范围、敏感信息或版本变化？

维护者会检查改动范围、公开安全边界、文档一致性和验证证据。必要时会要求修改；通过后通常使用 Squash and merge 合并到 `main`。

## 审查与合并

所有 Pull Request 都由仓库维护者 `@v20227` 人工审查。PR 不会自动批准或自动合并；贡献者应等待维护者提出意见或批准后再合并。`.github/CODEOWNERS` 会把仓库文件指定给维护者，`main` 分支要求至少一次审核。

如果 PR 包含多个 commit，维护者会在审查通过后决定是否使用 Squash and merge。版本号和 GitHub Release 由维护者统一处理，贡献者不需要为了提交 PR 自行创建版本 Tag。

## 许可证

提交 Pull Request 即表示你同意贡献内容可以按照本项目的 [Apache License 2.0](LICENSE) 发布。
