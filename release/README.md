# CXR Game Dev @VERSION@

个人游戏设计与 Unity 开发技能插件，包含 12 项技能。完整开发资料保留在 GitHub 仓库；本安装包仅提供插件、技能及其资源。

## 安装

1. 完整解压 ZIP 到稳定目录，保留隐藏的 `.agents` 和 `.codex-plugin` 目录。不要只解压 `skills`。
2. 在 PowerShell 中将路径替换为解压后的包根目录，执行：

```powershell
codex plugin marketplace add 'C:\CXR-Tools\cxr-game-dev-@VERSION@'
codex plugin add cxr-game-dev@cxr-personal
codex plugin list --marketplace cxr-personal --json
```

CLI 命令以本机 `codex plugin --help` 为准；旧客户端不支持安装子命令时，在桌面端插件目录选择 `cxr-personal` 来源安装。已有同名来源时，先运行 `codex plugin marketplace list` 核对路径，保留旧版本作为回滚来源，不直接覆盖用户文件。

3. 新开聊天，在技能列表中检查 CXR Game Dev 的 12 项技能。若未出现，重启应用再检查。磁盘文件齐全不等于当前会话已发现技能。

## 使用

在技能选择器选择相应技能，再描述任务。例如选择“Unity 项目运行导览”后发送：

> 帮我看懂当前 Unity 项目整体怎样运转，先给简明全局概览，保持只读。

技能包括游戏设计共创与指导、游戏美术方向与视觉规划、项目导览、工程设计与审查、UI 反馈、角色/战斗/物品/场景反馈、游戏演出与时序编排、UI 素材生成、编辑器界面设计。实际调用名称以宿主技能列表为准。图像生成、预览和 Unity 操作依赖宿主能力，安装插件本身不提供这些工具。

游戏设计明确任务或明确选用后直接进入，例如“我会 Unity 编程但不知道做什么游戏，帮我寻找方向，主动提醒盲区并讲解专业术语和理论”。源包标识为 `$game-design-mentor`；普通功能实现不启动此流程。没有概念时会通过具体比较推荐，默认深入解释相关理论，创作取舍由你决定。默认聊天，适合形成 GDD 时先询问，明确要求生成则直接处理；验证开展时机由你选择。制作可行性和数字原型默认结合 Unity，设计推演、模型运行和真人证据分别判断。

美术规划可选择“Unity 游戏美术方向与视觉规划”，例如“使用 $unity-art-direction，我不懂美术，帮我规划这个 Unity 探索游戏的视觉方向，主动推荐、讲解，并用概念预览比较”。支持 2D、3D、混合及已有风格。明确美术任务直接进入，其他前期规划先询问；选择按当前规划任务维护。默认深入教学，关键视觉选择默认实际出概念预览，明确本轮不出图时遵循。正式指南先询问，明确保存/更新则处理；指南待定不关闭已进入任务的预览。概念图与正式资产、Unity 效果分别验证；普通编程、单张素材和局部评价保持原范围。

## 完整性

`checksums.sha256` 只覆盖此安装包，不包含开发仓库的测试素材。可以让 Codex 校验此文件列出的 SHA-256；它用于检查文件损坏，不是发布者数字签名。验证工具保留在开发仓库，运行 `python validate_release.py --root <解压后的包根目录>` 可以检查结构、引用和校验值。安装包本身无需 Python。

## 更新与卸载

更新时将新版解压到新目录，核对版本和文件；通过 `codex plugin marketplace remove cxr-personal` 移除旧来源注册，再注册新版包根目录并安装。此来源只包含本插件；不要删除其他来源。旧目录保留以便用相同流程重新注册并安装回滚。

仅卸载插件：`codex plugin remove cxr-game-dev@cxr-personal`。此操作不删除开发仓库或你的 Unity 项目。

源码与开发记录：https://github.com/elaina42ash/cxr-game-dev
