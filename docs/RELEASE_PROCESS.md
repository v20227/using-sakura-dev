# 公开发布流程

公开仓库是从私有开发源整理出的干净发布副本。发布时使用允许列表构建，不把整个私有源目录直接推送到 GitHub。

## 版本规则

- 普通 PR 可以包含多个 commit，但不要求贡献者修改版本号。
- 维护者在正式公开发布或已确认的 Bug 修复合并时只递增一次版本。
- 发布版本同时更新 manifest、README、开发报告和 `CHANGELOG.md`。
- 每个公开版本使用对应的 Git Tag 和 GitHub Release，例如 `v0.100.10`。
- PR 审查由 `@v20227` 人工完成，不自动批准或自动合并。

## 从私有源生成公开树

在公开仓库根目录运行：

```bash
sh scripts/build-public-release.sh /path/to/private/sakura-dev /tmp/using-sakura-dev-release
```

脚本只复制公开允许的文件：manifest、公开文档、知识规则、Skill、空白模板、许可证、GitHub 协作文件、marketplace 示例和发布脚本。它不会复制私有源中的 `evals/`、`archive/`、根目录 `.sakura/` 或其他未列出的文件。

输出目录必须不存在，避免脚本覆盖已有材料。生成后脚本会自动运行公开发布验证。

## 提交前检查

1. 阅读生成目录中的 README、CHANGELOG 和开发报告。
2. 运行：

   ```bash
   sh scripts/verify-public-release.sh /tmp/using-sakura-dev-release
   ```

3. 对照公开边界检查实际文件，不只检查 `.gitignore`。
4. 将确认后的内容同步到公开仓库工作树。
5. 复核 `git diff`，确认没有私有文件、敏感内容和无关生成文件。

## 创建公开版本

1. 更新 manifest、README、开发报告、marketplace 示例和 CHANGELOG 中的版本。
2. 提交一次包含版本变化的发布 commit。
3. 推送 `main`，确认公开仓库内容和验证结果一致。
4. 创建对应的 Tag 和 GitHub Release，并在 Release 说明中概述变化和限制。
5. 用 Release Tag 进行一次安装冒烟验证。

不要把私有源的 Git 历史、内部评测历史或开发记录复制到公开仓库。公开版本的可追溯性由公开 commit、CHANGELOG、Tag、Release 和验证报告共同提供。
