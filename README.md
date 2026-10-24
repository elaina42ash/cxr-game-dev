# CXR Game Dev 1.1.0

个人游戏开发技能套件，当前包含两个完整、独立的 Skill：

| Skill | 用途 |
|---|---|
| **Unity 项目运行导览**（`unity-project-guide`） | 看懂实际 Unity 项目整体怎样运转：先给完整但简明的全局概览，再按问题深入 |
| **游戏工程设计与审查**（`game-engineering-mentor`） | 围绕具体工程任务分析架构、数据流、模式、算法和插件接入，并解释技术取舍 |

后续可继续在同一插件中加入独立技能。Unity 运行导览仅面向 Unity；现有工程导师的适用范围保持不变。

## 现在怎么使用这个文件包

1. 完整解压 ZIP，保留 `.agents` 和 `.codex-plugin` 两个目录。
2. 在本机 Codex 中打开解压目录，或把该目录的绝对路径告诉 Codex。
3. 让 Codex 先读取 `CODEX_HANDOFF.md`，按其中步骤检查并安装到本机个人范围。
4. 安装后按 `VALIDATION.md` 检查插件发现、技能发现和实际行为，再用于真实游戏项目。

本包已经包含插件和 Skill 文件，不需要 Codex 根据聊天摘要重新编写它们。仅有本包文件存在，不代表本机已经安装或启用。

## 交付内容

| 文件或目录 | 用途 |
|---|---|
| `CODEX_HANDOFF.md` | 给本机 Codex 的完整安装、验证、更新与回滚任务 |
| `.agents/plugins/marketplace.json` | 名为 `cxr-personal` 的本地插件来源，包含一个插件 |
| `plugins/cxr-game-dev/plugin.json` | 推荐的便携插件清单 |
| `plugins/cxr-game-dev/.codex-plugin/plugin.json` | Codex 兼容清单，与主清单保持相同身份和版本 |
| `plugins/cxr-game-dev/assets/` | 插件列表与输入框图标，随包离线提供 |
| `plugins/cxr-game-dev/skills/game-engineering-mentor/` | 完整 Skill，含主流程、两个参考文件和显示配置 |
| `plugins/cxr-game-dev/skills/unity-project-guide/` | Unity 运行导览，含主说明、两个按需参考和中文显示配置 |
| `validate_bundle.py` | 只读的离线包检查；只使用 Python 标准库 |
| `checksums.sha256` | 本包文件完整性清单 |
| `VALIDATION.md` | 已完成验证、尚需本机完成的检查及行为试用任务 |

这里包含一个本地来源和一个插件，两个 Skill 共用该插件。插件本身不声明 MCP、Hooks、API 密钥或外部服务依赖。

## Unity 项目运行导览

打开实际 Unity 项目后，可以在技能选择器中选择“Unity 项目运行导览”，请求：

> 使用 $unity-project-guide，帮我看懂这个 Unity 项目整体怎样运转。先给完整但简明的全局概览，后面再根据我的问题展开，保持只读。

它沿实际入口、初始化和运行主线解释系统协作、数据与资源关系，给出关键代码位置和证据边界。正式构建、直接运行场景、测试入口的差异会分别说明；结构依赖、运行时序和数据流会分别表达。后续可直接追问“这个 UI 的数据怎样更新”等具体流程。

默认在聊天中讲解；保存文档按用户要求处理。没有 Unity Editor 连接时仍可分析可读的项目文件；未核实的场景绑定和运行行为会明确标出。具体完整调用名以当前宿主的技能列表为准。

本机 1.1.0 安装验证实际发现的完整名称为 `cxr-game-dev:unity-project-guide`，已在新 CLI 会话显式调用。可以使用 `使用 $cxr-game-dev:unity-project-guide，帮我看懂当前 Unity 项目整体怎样运转。`；其他客户端仍以自己的实际列表为准。

## 工程导师的完整范围

- 代码架构：职责、依赖、扩展边界与改动影响。
- 数据流：配置、运行时状态、存档和显示数据的归属与修改入口。
- 设计模式：比较简单方案与必要的抽象，解释收益、代价和重新选择条件。
- 算法与数据结构：正确性、工作负载、复杂度、引擎能力和性能测量。
- 已有插件：依据实际版本、项目调用和文档决定复用与接入方式。
- 工程教学：关键决策同步讲解，功能完成后简短复盘；讲解深度可调整。
- 验证：按风险检查，区分源码审查、编译/测试、引擎运行和性能证据。

引擎参考覆盖 Unity 与 Unreal 的检查方向。具体 API、插件兼容性和场景行为仍以当前项目版本和实际验证为准。该 Skill 是按需调用的工作方式；需要确保某次任务使用它时，请在客户端选择该技能或明确点名。安装插件本身不等于每次请求都会自动选中本技能。

## 本地检查

有 Python 3 时，在本包目录运行：

```bash
python validate_bundle.py
```

如果本机命令是 `python3` 或 Windows 的 `py -3`，使用相应前缀即可。检查脚本不安装插件、不修改配置、不联网。它检查本包约定的关键结构和字段，并不替代宿主客户端的完整插件校验。

开发时可运行 `python -m unittest discover -s tests -v`。静态行为样例和观察标准见 `VALIDATION.md`。Git、包根目录下的本机 Serena 状态及 Python 缓存不进入包内哈希；新增正常交付文件仍需同步更新清单。发布包使用干净克隆或从已提交版本导出，交付已提交的文件，保留工作目录中的本机状态在本机。

哈希用于发现传输或编辑造成的字节变化，不是数字签名，也不代替对来源的信任。不要对下载损坏的包重新生成哈希来使检查通过。

## 以后加入新的 Skill

在 `plugins/cxr-game-dev/skills/<new-skill-name>/` 中加入新的 `SKILL.md` 及其必要资源。每个 Skill 保持独立的触发条件、输入和输出。完成该技能的行为检查，并检查是否与现有技能重复触发。

更新时同步调整两份插件清单的版本、相应说明与验证记录；保持插件名和来源名稳定。确认变更正确后可重新生成哈希：

```bash
python validate_bundle.py --print-checksums > checksums.sha256
python validate_bundle.py
```

随后由本机 Codex 根据已安装版本支持的刷新或重装方式更新，并在新会话中确认加载的是新版。正常维护的是 `plugins/cxr-game-dev` 源目录，而非客户端生成的缓存目录。建议用自己的 Git 仓库维护版本；本包不创建远程仓库，也不自动推送或公开发布。

## 官方依据

核对日期：2026-10-24。客户端能力后续可能变化，安装时结合本机帮助核实。

- [插件打包、清单与本地插件来源](https://developers.openai.com/plugins/build/plugins)
- [Skill 结构与触发](https://learn.chatgpt.com/docs/build-skills)
- [插件支持的客户端](https://learn.chatgpt.com/docs/plugins)
- [插件清单字段与纯 Skill 包](https://developers.openai.com/plugins/deploy/submission)
