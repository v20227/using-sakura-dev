# 核对分发包

在插件开发目录使用独立的输出路径。以下命令保留源仓并拒绝覆盖已有产物。

```sh
python3 -B scripts/release.py source .
sh scripts/test-release-scripts.sh .
stage="$(mktemp -d)"
sh scripts/build-public-release.sh . "$stage/package"
sh scripts/verify-public-release.sh "$stage/package"
```

分别核对七个入口和相对引用。使用小型样例项目检查续做、缺失证据、连续修复失败、复核后变更、只打包等场景。确认目标版本在实际插件列表处于启用状态，再从新对话验证入口选择。
