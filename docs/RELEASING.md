# 开发仓库与精简安装包

开发仓库保留 `tests/`、`docs/`、验证脚本和开发记录。发布 ZIP 采用明确的文件清单，只有来源清单、插件两份清单、图标、完整 Skills、安装 README 和独立校验清单。不修改技能内容，不在本次打包改动中递增插件版本。

## 本地打包

在完整开发仓库根目录依次执行下列命令。可使用与发布工作流一致的 Python 3.12，仅需标准库。

```powershell
python -m unittest discover -s tests -v
python validate_bundle.py
python build_release.py
```

产物为 `dist/cxr-game-dev-<清单版本>.zip`，顶层目录同名；保留隐藏目录。`dist/` 不纳入 Git 或开发校验清单。默认拒绝覆盖已有同名产物；可以用 `--output-dir <新目录>` 另存。1.17.1 起，按包内完整相对路径逐字符排序，避免平台的大小写规则改变成员顺序。同一内容在同一 Python/zlib 环境中重复打包产生相同 ZIP 字节。跨环境核对时，以实际发布附件的 SHA-256 为准，同时比对包内清单与每个文件的内容。

打包只验证安装所需文件，因此测试示例 PNG 缺失不会阻止精简包生成；这不等于开发仓库完整。正式发布应先通过完整开发仓库验证，不应重建校验清单来掩盖缺失文件。

解压后，用开发仓库的验证器检查安装包：

```powershell
Expand-Archive -LiteralPath '.\dist\cxr-game-dev-1.7.0.zip' -DestinationPath 'C:\CXR-Preview'
python validate_release.py --root 'C:\CXR-Preview\cxr-game-dev-1.7.0'
```

版本号请以实际产物为准。安装包不需要携带 Python 验证器或测试。验证器检查独立校验清单、清单一致性、来源路径和 Skill 引用，拒绝多余的开发目录；宿主安装、技能发现、图像工具与 Unity 运行须分别验证。

## GitHub 发布

1. 合并代码后，可从 Actions → Slim plugin package → Run workflow 手动构建并下载 `cxr-install-package` 构建产物。
2. 正式版本更新时，两份插件清单的版本必须一致；保留原有技能内容，只修改本次需要的部分。
3. 检查真实改动后更新开发仓库的 `checksums.sha256`，再次运行测试与 `python validate_bundle.py`。校验清单不包含自身；不要因为缺文件而删除对应记录。
4. 将版本提交合并后，在该提交上创建并推送匹配标签，例如 `v1.7.1`。工作流会核对标签与清单版本、运行测试与开发校验，然后构建精简包。
5. 工作流创建带 ZIP 附件的 **Draft Release**；检查附件和说明后，在 GitHub 上手动发布。不会自动公开发布，也不会自动创建标签。

用户应下载 Release 附件中的 `cxr-game-dev-<版本>.zip`。GitHub 自动提供的 “Source code (zip/tar.gz)” 始终是开发源码，仍会包含测试和文档。仓库私有性不由打包或 Release 改变。

GitHub Actions 执行尚需仓库启用 Actions。PR 和手动构建只有只读仓库权限；仅标签事件的草稿发布任务请求 `contents: write`。不需要新增个人令牌。已经存在同名 Release 时，创建步骤报错，不覆盖已有发布附件；可从构建产物下载后人工处理。

## 完整性清单的边界

- 根目录 `checksums.sha256`：开发仓库的文件集合。
- ZIP 内 `checksums.sha256`：本次安装包的文件集合。
- 两者独立生成，不能互相替代；校验值用于完整性检查，不构成发布者签名。

更新安装时按安装包 README 操作；旧安装源和已有插件不由打包脚本修改。回滚可以重新注册旧包根目录，并安装同一 `cxr-personal` 来源下的旧插件。
