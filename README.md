# Sakura Dev 4.0.0

直接描述想实现的结果，或说明「只看」「继续」「修复」「打包」等边界。已确认的小改动直接验证，涉及多个模块的工作按依赖持续推进。只在产品效果、权限或不可逆操作需要决定时询问。

## 七个入口

| 入口 | 职责 |
| --- | --- |
| sakura-dev | 恢复项目、确定目标、安排依赖、推进到交付 |
| sakura-scope | 对照用户路径和保留行为，澄清真正影响结果的选择 |
| sakura-build | 实施并运行项目检查，验证实际行为 |
| sakura-fix | 区分每个问题的修复历史，连续失败后切换诊断方式 |
| sakura-audit | 按实际差异独立核查，区分未验证和已通过 |
| sakura-delegate | 分配互不冲突的任务，主助手统一集成并记录 |
| sakura-release | 按目标项目打包，区分构建、安装与发布 |

## 日常使用

- 只读评估不更改项目文件。续做时，核对上个验收版本、已提交差异、暂存和未暂存改动、未跟踪文件。
- Lite 复用当前记录。Full 覆盖多模块和正式交付，签收前需独立审查。权限、迁移等高影响改动同样需独审。
- 复杂任务可启用 [本地验证记录](skills/sakura-dev/references/workflow.md)。输入变化使相关结论失效。保留原工作单，明确哪些观察由人或审查者提供。
- 需要独审但当前环境没有独立执行能力时，明确标为待审，继续可独立完成的事项。

本地接入见 [安装方式](adapters/README.md)。更新前查看 [升级步骤](MIGRATION_GUIDE.md)。检查方式见 [验收](docs/PUBLIC_VERIFICATION.md)。

## 直接使用

在启用插件的新会话中，按需求选择入口。

- `$sakura-dev 继续这个项目。先核对当前运行的版本，复用仍有效的验收结果。`
- `$sakura-fix 修复重启后丢失设置的问题。保存一份能重复运行的回归样例。`
- `$sakura-build 重构导出功能，保留当前格式和错误行为，比较同一批输入的结果。`
- `$sakura-audit 只读审查这次改动，复现可能影响旧数据的反例。`

### 本地工具

在目标项目根目录执行，示例中的 SD 指向完整的本机插件目录。

```sh
SD="$HOME/plugins/sakura-dev"
python3 "$SD/scripts/sakura_check.py" . --paths
python3 "$SD/skills/sakura-dev/scripts/gate.py" status
python3 "$SD/scripts/sakura_check.py" "$SD" --package-only --json
```

接手时若有已确认的祖先提交，附加 `--base "$BASE"`。未指定基线时核对范围有限。检查返回 0 表示没有检测到提示，1 表示需要核对，2 表示检查未完成。它不会运行工作单中的命令。独立包检查不会借用其他宿主的全局技能。

| 需要解决的问题 | 工具 |
| --- | --- |
| 跨会话验证、两次失败后重新诊断、复审与签收 | [验收状态机](skills/sakura-dev/references/workflow.md) |
| 复用项目验证动作、比较两个版本的耗时与正确性 | [项目验证器](skills/sakura-build/references/runner.md) |
| 合并审查、比较匿名方案、离线读取 Open Code Review 结果 | [审查与评测](skills/sakura-audit/references/assessment.md) |
| 改进工作流并检查副作用 | [配对实验](skills/sakura-audit/references/evaluation.md) |

开发仓使用 `python3 -B -m unittest discover -s tests -v` 和 `sh scripts/test-release-scripts.sh .` 分别验证工作流与分发。分发包保留后一组测试。手工验收记录、审查者身份和实验公平性需要主控按实际行为核实。
