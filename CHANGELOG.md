# 更新记录

## [4.0.0] - 2026-12-29

- 保留七个入口，按任务加载重构、视觉、性能、验收与评测手册。
- 接手检查区分本地分发包、宿主来源和工作单，验收绑定实际输入和证据文件。
- 支持项目验证、交替基准、审查归并、配对比较和可回滚的本机升级。

## [0.300.00] - 2026-12-12

- 恢复四类 Git 变更和旧工作记录，按依赖继续已确认任务。
- 增加本地验证记录和内容指纹，区分人工观察、命令检查、独立审查与交付。
- 按问题保留失败历史。连续两次失败后要求新的诊断证据。
- 分离源仓与产物验证，核对全部入口、显式引用和版本字段，使用本地安装示例。

## [0.200.00] - 2026-12-09

- **热/冷分层 7-Skill 架构**：保留 `sakura-dev` 作为主入口路由，将原 12 个平铺 Skill 收敛为 4 个热路径（`sakura-dev`、`sakura-scope`、`sakura-build`、`sakura-fix`）与 3 个冷路径按需 Skill（`sakura-audit`、`sakura-delegate`、`sakura-release`），降低日常上下文占用。
- **Lite + Full 双轨模板**：个人工具/插件默认使用 `templates/lite/AGENTS.md` + `WORK.md` 两个热文件；多模块/正式发布项目按需叠加 `templates/full/ARCHITECTURE.md` 与 `RELEASE.md`。
- **模糊需求选择题闸门（Discovery Gate）**：`sakura-scope` 在目标模糊时先提 3–5 个选择题并生成 15 行内确认单，用户点头后再编码；支持只读解析 GitHub 链接并守住 Clean-room 红线。
- **本地 Git 状态引擎与 `references/` 渐进式迭代**：用 `git status`/`git log` 恢复真实进度，将领域规范与检查清单下沉至 `skills/*/references/*.md` 实现按需加载与持续复利。
- **声明式发布校验与自测脚本**：升级 `scripts/build-public-release.sh` 与 `scripts/verify-public-release.sh` 动态校验 Skill 与 `references/`（移除 12-Skill 硬编码限制），新增 `scripts/test-release-scripts.sh` 覆盖正/负面自动化用例，并补充多宿主接入指南 `adapters/README.md`。

## [0.100.12] - 2026-09-10

- 澄清 README 和兼容性说明：插件支持 ChatGPT 桌面应用中的 Codex 与 Codex CLI。
- 将限制范围明确为 Codex IDE 扩展，避免误解为插件不支持 Codex。

## [0.100.11] - 2026-09-09

- 增加可直接复制到个人 marketplace 的安装示例。
- 稳定安装示例固定到对应的 GitHub Release Tag。

## [0.100.10] - 2026-09-09

- 增加公开版本更新记录、Tag 和 GitHub Release 流程。
- 增加可重复的脱敏公开发布构建与验证脚本。
- 增加安全问题报告、兼容性说明和公开冒烟验证。
- 增加 Issue 模板、行为准则和 CODEOWNERS，明确由维护者人工审查 PR。
- 统一公开仓库的版本规则：普通 PR 不改版本，维护者在正式发布时统一递增。

## [0.100.09] - 2026-09-09

- 增加贡献指南和 Pull Request 模板。
- 增加公开范围、脱敏和人工审查要求。

## [0.100.08] - 2026-09-09

- 增加公开开发报告，说明项目定位、目录职责、验证结果和发布边界。

## [0.100.07] - 2026-09-09

- 补充 Skill 介绍、项目优点和安装方法。

## [0.100.06] - 2026-09-09

- 发布第一个脱敏的 Sakura Dev 公开版本。
