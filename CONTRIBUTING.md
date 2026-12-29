# Contributing to Sakura Dev

感谢你参与改进 `using-sakura-dev`！

## 贡献原则
1. **保持主 Skill 精简**：每个 `skills/*/SKILL.md` 应保持简洁清晰；具体框架经验、视觉底线或检查清单请放入对应 Skill 的 `references/*.md`。
2. **禁止提交私有内容**：严禁包含私有项目日志、内部 `evals/`、本地临时文件或任何密钥/Token。
3. **版本号由维护者统一递增**：普通 PR 请勿修改 `.codex-plugin/plugin.json` 或文档中的版本号。
4. **提交前必须跑校验脚本**：

```bash
python3 -B scripts/release.py source .
```

所有 PR 均由维护者 `@v20227` 人工审查后合入。
