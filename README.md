# dsh-codex工作流

面向 Codex 的 10 个 Skill 软件开发工作流。它把自然语言目标推进成可确认、可执行、可验证、可发布的结果。

公开版本：`0.100.01`
插件标识：`dsh-codex-workflow`
GitHub 账号：[@v20227](https://github.com/v20227)
开源仓库：[v20227/dsh-codex-workflow](https://github.com/v20227/dsh-codex-workflow)

## 功能

- **产品确认**：先明确用户要看到的结果、范围和验收条件，再进入实施。
- **任务拆解**：把目标拆成依赖清楚、可以执行和检查的工作项，保持一条主线。
- **连续纠错**：验证发现问题后，根据实际证据定位并修复，再次验证；避免反复套用失败的修复方法。
- **完整交付**：覆盖调研、实现、委派、验证、审查和发布，直到达到可用边界或明确记录阻塞点。
- **项目记录**：在实际项目中维护 PRD、任务状态、证据、修复记录和发布记录；公共包只提供规则和空白模板。

## 10 个 Skill

| Skill | 用途 |
| --- | --- |
| `sakura-dev` | 主线流程、上下文恢复、工作流推进和交付边界 |
| `sakura-spec` | 产品目标、工作 PRD 和验收条件 |
| `sakura-plan` | 多步骤任务的最小可执行计划 |
| `sakura-code` | 在确认范围内实现功能、修复或重构 |
| `sakura-verify` | 用测试、构建、类型检查、运行行为或接口证据验证结果 |
| `sakura-fix` | 根据可复现证据诊断失败并完成修复 |
| `sakura-review` | 对照目标、代码和验证证据审查完成度 |
| `sakura-release` | 清理开发材料并准备用户可用的发布版本 |
| `sakura-research` | 核实会影响技术决策的外部事实 |
| `sakura-delegate` | 为独立探索、实现、测试或审查拆出有边界的支持任务 |

## 工作顺序

主线默认按下面的顺序推进：

`产品确认 → 任务拆解 → 实施 → 验证 → 连续纠错 → 审查 → 发布`

调研和委派按需要插入。验证失败时回到纠错环节，直到通过、达到明确的可用边界，或留下可复现的阻塞证据。

## 使用方法

### 安装

这是一个独立插件源，根目录包含 `.codex-plugin/plugin.json` 和 `skills/`。把它接入你使用的 Codex 插件市场后，在 Codex 的 **Plugins Directory** 中安装 `dsh-codex-workflow`。工作区从 GitHub 导入时，市场清单可以用 `source: "url"` 指向本仓库根目录：

```json
{
  "name": "dsh-codex-workflow",
  "plugins": [
    {
      "name": "dsh-codex-workflow",
      "source": {
        "source": "url",
        "url": "https://github.com/v20227/dsh-codex-workflow.git",
        "ref": "main"
      },
      "category": "Productivity"
    }
  ]
}
```

安装或更新后新开一个对话，让新 Skill 生效。

在 Codex CLI 中运行 `codex`，输入 `/plugins`，选择并安装 `dsh-codex-workflow`，然后新开会话。Codex 的插件入口和安装行为以[官方插件说明](https://learn.chatgpt.com/docs/plugins)为准。

本仓库的插件根目录就是仓库根目录；`.codex-plugin/plugin.json` 和 `skills/` 必须保持同级。

### 开始一个项目

直接用自然语言描述结果，例如：

```text
把这个想法整理成一个可以使用的版本，先做产品确认，再拆解任务并持续验证。
```

```text
检查当前项目卡在哪里，读取已有记录，完成最有价值的工作，并在失败后连续纠错。
```

```text
审查这次功能是否达到验收条件，修复验证中发现的问题，最后准备发布版本。
```

当项目需要持续记录时，工作流会在项目目录使用 `.sakura/`。这些记录属于项目本身，不应复制回本仓库或发布包。

## 目录

```text
.codex-plugin/plugin.json       插件 manifest
skills/                         10 个 Skill
knowledge/                      当前运行规则和架构版本规则
templates/.sakura/              空白项目记录模板
```

包内不包含图片、个人项目记录、日志、缓存或未完成的开发材料。

## 许可证

[Apache License 2.0](LICENSE)
