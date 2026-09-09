# Marketplace 安装示例

`examples/marketplace.json` 是一个可以直接复制的 Codex marketplace 条目。它不是独立的 marketplace 仓库，而是其中的一个插件配置。

## 使用方式

1. 准备一个自己可以维护的 GitHub marketplace 仓库。
2. 将 [examples/marketplace.json](../examples/marketplace.json) 的内容复制到该仓库的 `.agents/plugins/marketplace.json`。
3. 如果 marketplace 中已经有其他插件，把 `plugins` 数组中的这一个条目合并进去，不要覆盖其他条目。
4. 在支持插件的 Codex 或 ChatGPT 桌面应用环境中导入这个 marketplace。
5. 从插件目录安装 `Sakura Dev`，安装或更新后开启新的对话或 Codex CLI 会话。

示例使用 `source: "url"` 指向本仓库根目录，并固定到当前公开 Release Tag。后续升级时，维护者会在新的 Tag、更新记录和 marketplace 示例中同步版本。

## 当前条目

```json
{
  "name": "using-sakura-dev-example-marketplace",
  "plugins": [
    {
      "name": "sakura-dev",
      "source": {
        "source": "url",
        "url": "https://github.com/v20227/using-sakura-dev.git",
        "ref": "v0.100.11"
      }
    }
  ]
}
```

稳定安装时保留 Release Tag；测试最新开发内容时才使用 `main`。GitHub 账号需要能够读取被引用的仓库。
