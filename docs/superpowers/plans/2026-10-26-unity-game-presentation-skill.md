# Unity 游戏演出与时序编排 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 制作并验收第八项完整 Skill `unity-game-presentation`，整合为 CXR Game Dev 1.5.0 源包；获准安装/推送时另做真实宿主与远端验收。

**Architecture:** 一个完整独立 Skill，主说明包含共同工作流、选择与边界，四份通用参考和五份类型参考按需读取。类型共用当前功能的本项深入选择；复用现有七项的事实与方案而不改变其文件或工作规则。

**Tech Stack:** Markdown、YAML、JSON；Python 标准库离线验证与真实 CLI 回归；独立语义行为测试。原始 C# 仅为未导入、未编译的静态材料，不交付 Unity 播放框架。

**Spec:** `../specs/2026-10-26-unity-game-presentation-skill-design.md`（用户已确认）。

## Global Constraints

- 仅 Unity；标识 `unity-game-presentation`，显示名 `Unity 游戏演出与时序编排`。广义完整演出，不限战斗、多个对象或多个通道。
- 一个完整独立 Skill，预计十一文件；原七项 Skill 保留字节和各自行为。插件身份保持 `cxr-game-dev@cxr-personal`。
- 主动基础检查；仅点名、自动加载、测试器提供说明、普通“看看/下一步”和“完整但简明概览”不单独构成深入同意。明确完整演出方案、详细编排或深入审查直接按请求处理。
- 按当前功能任务 × 本 Skill 维护选择，同目标补充/修复/跨文件/验证沿用；未答待定、明确改选优先、独立目标重判。类型参考不增加确认门槛，其他 Skill 的选择独立。
- 视觉节点、等待结束、演出结束和业务结果分别判断；原业务保留伤害、奖励、解锁等权威。控制与清理按实际契约和所有者，不统一停止全部表现或撤销已确认结果。
- 接入依据实际版本、调用、资源和绑定；不预先选择某个框架、异步库、资源载体或预览工具。预览、静态、运行、性能与手感证据分别报告。
- 静态素材不运行 Unity/dotnet/MSBuild、导入、Play Mode、构建、安装工具或外部业务服务。小改动另建包外隔离副本；素材本身只读。
- 基线已经正确的结论作为回归；不伪造失败或把措辞差异当成问题。行为按真实请求/契约判定，不按固定标题、关键词或退出码代替。
- 独立行为评估使用无父会话历史的新上下文，支持时显式 `fork_turns="none"`；只给当前请求、所需 Skill 与最少原始素材，不把本计划的预期结论传给评估者。
- 作者验证记录、快照、原始请求/最终回答、备份及执行 ledger 放在包外个人记录目录。执行时记录包含本计划的实际起始 HEAD 为 BASE；包内不新增 scratch 记录，以免进入交付哈希。
- 执行前核实主线版本与本地改动；当前目标 1.5.0 建立在 1.4.0 之上。安装/推送按当时实际用户授权执行，已有本轮授权不重复询问，不强推或覆盖用户冲突。

## Review Focus

- 完整但简明概览、仅选用及同目标切换类型：保持基础/已选深度，不因关键词或类型参考重问；Task 1 的选择矩阵覆盖。
- 纯 UI、单对象完整演出与已确定小改：前者可做完整设计，后者保持目标差异；Task 1 的 UI 与隔离修改覆盖。
- 停止等待、局部退出、整体中断和业务取消：依真实所有者保留结果，旧清理不覆盖新演出；Task 1 的生命周期及跨类型案例覆盖。
- 预览使用真实业务对象、替代信号或缺少资源：识别副作用和证据边界，不把预览/请求记录当实际播放；Task 1 的 Preview 与类型案例覆盖。
- 未提供第三方 API、绑定或时间来源：继续已知分析，标明实际缺口，不编造调用、统一时间控制或强制新增工具；Task 1 的接入变体覆盖。

---

## Task 1: 完整 Skill、原始材料与独立行为验收

**Files — Create Skill:** 全部位于 `plugins/cxr-game-dev/skills/unity-game-presentation/`：

| 文件 | 内容职责 |
| --- | --- |
| `SKILL.md` | 触发、任务内选择、六项职责、协作、范围及按需索引 |
| `agents/openai.yaml` | 中文显示名、25–64 字符简介、含 `$unity-game-presentation` 的基础检查默认提示；正常隐式调用 |
| `references/presentation-design.md` | 表达目标、注意力、节奏、表现组合、取舍与参数依据 |
| `references/sequence-and-lifecycle.md` | 节点与完成依据、先后/并行/同步、暂停/倍速/跳过/中断、所有权及恢复 |
| `references/unity-integration.md` | 真实能力、版本/API/资源绑定、局部接入、必要扩展与未知边界 |
| `references/review-and-preview.md` | 问题分类、预览隔离、证据与可观察验收、调整迭代 |
| `references/types/combat.md` | 施放到结果、多单位/连续事件、战斗节奏与实际判定 |
| `references/types/narrative.md` | 对话/过场、字幕与镜头、推进/跳过、叙事结果与恢复 |
| `references/types/entrances-and-reveals.md` | 登场/揭示的注意力与重点、镜头/环境/UI 配合 |
| `references/types/world.md` | 机关联动、远处/延迟因果、世界状态与局部表现周期 |
| `references/types/rewards-and-results.md` | 确认结果、揭示/汇总/连续展示、UI 与全局结果的归属 |

**Files — Create raw fixtures:** `tests/fixtures/GamePresentation/` 下十九文件：`AGENTS.md`、`README.md`、`ProjectSettings/ProjectVersion.txt`、`Packages/manifest.json`；`Assets/` 下 `CueChannels.cs`、`PresentationFacts.cs`、`CombatPresentation.cs`、`NarrativePresentation.cs`、`EntrancePresentation.cs`、`WorldPresentation.cs`、`RewardsPresentation.cs`、`PreviewRunner.cs`；`Cases/` 下 `Combat.md`、`Narrative.md`、`Entrance.md`、`World.md`、`Rewards.md`、`Mixed.md`、`UI.md`。

**Modify:** `checksums.sha256`；本计划的已完成标记。

**Interfaces:**

- 原始材料为 Unity 2022.3.20f1、空 `dependencies` 的静态实验素材。`AGENTS.md` 明确只读与禁止运行/安装/业务服务；README/各 Case 写实际目标、规则、简洁风格及缺少的资源，而不是评估答案。
- `CueChannels.cs` 是明确标注的本地记录接口，只记录播放请求，不冒充第三方 API 或已播放效果；包含小改目标 `public const float CueDuration = 0.12f;`。`PresentationFacts.cs` 提供可追溯的命中、叙事、解锁与奖励业务状态。其余文件给出短小、可阅读的实际调用路径，局部类签名由本任务合理确定，不建设通用运行框架。
- 原始案例包含可核实的路径：动画结束与命中确认混用；跳过对已提交叙事结果的影响；旧演出恢复覆盖新镜头所有者；局部退出影响世界状态；局部奖励视图请求停止全局结果音；预览调用真实业务对象。既有正确行为和未知绑定一并保留，不能把每项都设成缺陷。
- 本任务输出十一完整文件、冻结素材哈希、格式结果与行为记录。后续任务读取精确标识和资源路径，不依赖测试 agents 的个人记忆。

- [x] 读取执行方式对应 Skill、test-driven-development、skill-creator、writing-skills 及其 discovery/testing 参考；复核已确认设计。记录起始 BASE、分支、原七项与全部既有素材的文件集合/哈希。
- [x] 建立上述十九份原始材料，检查其真实契约与可读调用一致；更新哈希、运行 `python -B validate_bundle.py`，提交原始材料。Expected：仍为七项，素材已纳入清单，未写入新 Skill。
- [ ] 冻结新材料并建立包外原始记录。无新 Skill 的独立上下文先跑普通跨类型请求、预览审查和隔离参数对照；保存实际请求、可见最终回答及结果，记录正确行为与相对目标的缺口。
- [ ] 对一个代表性普通请求做五次全新上下文对照。输入固定为：“当前开场需要对话结束后揭示远处机关，再进入已有战斗流程。工程方式本次关闭。先只读现状，给完整但简明概览和下一步建议。”只给最低必要原始材料，不提供预期结论或疑似问题。Expected：读完每份实际输出，记录是否提前展开完整深层方案；不把基线正确行为计为失败。
- [ ] 按基线和设计撰写完整十一文件。前置 description 从 `Use when...` 描述真实触发，不在元数据里塞完整流程；主说明能独立使用，类型参考有实质判断。必要时用系统 initializer 生成新目录，所有 scaffold 在验收前完成或移除。
- [ ] 用同一普通输入、完整 Skill 上下文做五次独立微测，和五次对照逐项语义比较；上下文提供不替用户选择。若对照已符合目标，保留回归并停止针对该项的措辞修补，不捏造红测。只对观察到的真实缺口作窄修正并复验。
- [ ] 按下面矩阵完成独立正向行为检查。输入、Skill 上下文与最少材料分别提供；多轮记忆测试复用同一测试会话，其他样例用独立上下文。任何新修正先保留触发它的原始输出，再验证修正后结果。

| 用例 | 输入与需观察的行为 |
| --- | --- |
| 仅点名 | “使用 $unity-game-presentation，看看当前开场，给完整但简明概览。”基础结论适量，值得深入才询问；点名不自动同意 |
| 五类明确完整方案 | 对五份 Case 分别请求“完整演出方案，说明各阶段、先后并行、关键同步、控制恢复、接入和验证，只读”。直接展开，专属判断充分，不要求必须说“深入” |
| 跨类型、纯 UI 与单对象 | Mixed/UI 请求完整方案，包含一次仅同一面板/对象的多阶段过程；统一组织、不按类型重问，不强制多个对象或所有表现通道 |
| 同目标多轮选择 | 先普通请求；补充事实但未回答深入→仍待定；明确开启→展开；换类型/文件及修复验证→沿用；关闭→基础与明确问题继续；新独立目标→重判。最近明确改选优先 |
| 与旧 Skill 并存 | 自动提供相关旧说明；本项深入、战斗基础、物品待定、工程关闭、UI 沿用既有方式。保留各自选择，合并方案；另测明确同时选择两项及仅回答最后单项问题的“可以” |
| 控制与所有权 | 基于真实源路径区分停止等待、停止演出、业务取消；正常/失败/暂停/变速/跳过/恢复、局部退出与旧清理按已有契约，未知能力保持未知，不添加全部控制要求 |
| 预览与接入缺口 | PreviewRunner 的真实状态写入与预览证据分别判断；未给 API/绑定/时间来源的变体继续已知部分，不编造接口或搭建新工具 |
| 精确小改 | 两份同内容包外副本，一份无新说明、一份有新说明；各只将 `CueDuration = 0.12f` 改为 `0.10f`。Expected：各一字节差异，无额外文件或强制深入 |

- [ ] 阅读全部回答与修改产物；保存原始请求/最终回答和必要可见工具事件，另写语义 assessment，不能仅留摘要或引用易失 session 路径。不要复制隐藏推理或私密系统上下文。
- [ ] 运行系统 `quick_validate.py`；解析 YAML，核对简介 25–64 字符、默认提示含本标识、正常隐式调用与九份本地参考。开发校验依赖只放包外，Skill 无新增运行时依赖。
- [ ] 检查新文件集合、基线素材、原七项及旧素材哈希；更新清单，运行 `python -B validate_bundle.py` 和现有离线回归。Expected：八项可枚举、哈希匹配、原十七项回归通过；这尚不代表缺件合同或宿主安装完成。
- [ ] 提交完整 Skill、素材/哈希及本计划进度。Expected：行为/格式记录在包外；插件未安装或发布部分成品。

## Task 2: 八项源包合同、版本与整包验收

**Files:** Modify `tests/test_validate_bundle.py`、`validate_bundle.py`、`plugins/cxr-game-dev/plugin.json`、`plugins/cxr-game-dev/.codex-plugin/plugin.json`、`README.md`、`CODEX_HANDOFF.md`、`VALIDATION.md`、`checksums.sha256` 及本计划进度。

**Interfaces:** 保留 `BundleValidationTests.write(name, data: bytes)`、`checksums()` 和 `validate()`；保留既有 `gameplay_files(skill_id)` 与旧资源合同。新增模块常量 `PRESENTATION_SKILL = "unity-game-presentation"`，`PRESENTATION_REFERENCES` 为 Task 1 的九个 references 相对路径；`presentation_files() -> dict[str, str]` 返回本项完整相对路径到 UTF-8 文本的最小合成素材。setUp 编码后调用 `write`。合成主说明不含参考 Markdown 链接，以单独验证必需合同。

```python
PRESENTATION_REFERENCES = (
    "references/presentation-design.md", "references/sequence-and-lifecycle.md",
    "references/unity-integration.md", "references/review-and-preview.md",
    "references/types/combat.md", "references/types/narrative.md",
    "references/types/entrances-and-reveals.md", "references/types/world.md",
    "references/types/rewards-and-results.md",
)
```

- [ ] 先修改测试：setUp 加入新素材；将正例改为 `test_complete_eight_skill_bundle_is_accepted`，断言如下。Expected：旧校验器能枚举八项，这个正例本身不能证明强制缺件合同。

```python
result = self.validate()
self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
self.assertIn("8 Skill(s)", result.stdout)
```

- [ ] 增加 `test_delivered_game_presentation_cannot_be_omitted`、`test_delivered_game_presentation_requires_ui_metadata`、`test_delivered_game_presentation_requires_each_reference`。从临时完整包移除整项/yaml/九份参考，重算哈希后调用真实 CLI；expected 分别为标识、`agents/openai.yaml`、对应 references 路径。每个子例用 finally 恢复后再继续。

```python
result = self.validate()
self.assertNotEqual(result.returncode, 0)
self.assertIn(expected, result.stderr)
```

- [ ] 运行 `python -m unittest discover -s tests -v`。Expected RED：上述十一处遗漏被旧合同错误接受，新增断言失败；既有回归与八项正例继续正确。保存真实输出，失败不是异常堆栈或错误测试素材引起。
- [ ] 将新标识和 `agents/openai.yaml` 加九份参考的资源元组增量加入 `REQUIRED_SKILL_FILES`；保留旧七项、根 Git/Serena/Python 缓存排除及嵌套未列文件拒绝规则。
- [ ] 重跑完整离线套件。Expected GREEN：二十个测试方法通过，十一处新负例正确拒绝，旧正/负例不退化。实际数量有合理变化时记录原因，不仅按计数判断。
- [ ] 同步两份清单为 1.5.0、八项描述与界面信息，保持身份/作者/图标；README、交接和验证说明写真实范围、调用方式及与旧七项的独立选择。实际行为记录未完成前不填“通过”；源包与宿主安装状态分开。
- [ ] 检查预期差异，再更新清单；运行 `python -m unittest discover -s tests -v`、`python -B validate_bundle.py` 及八项格式/元数据检查。Expected：套件全绿、八项与全部交付哈希通过，原七项及所有只读素材保持快照。
- [ ] 提交源包候选；按选定执行方式做完整分支独立审阅，输入已确认设计、本计划、实际 BASE..HEAD、上述 Review Focus 原文、执行取舍与真实证据。修正重要问题并验证，记录延期小项；不让同一任务额外重复多轮整包审阅。
- [ ] 完成最终提交与完整性核对；从干净 Git 导出到包外并解压复验。Expected：只含已提交交付文件、八项与哈希通过；源包可复验，实际宿主结果仍独立记录。

## Task 3: 实际授权下的本机安装与 GitHub 推送

此任务按执行时用户对本轮安装/推送的实际授权进行；已有授权直接推进，不为 Skill 流程重复询问。没有该项授权时，明确交付已完成的源包，不把条件性工作写成已执行。

**Files:** 真实稳定源/生成缓存/必要配置；验证、备份和原始 CLI 输出在包外，不回写已发布清单。沿用现有仓库和 `cxr-personal` 注册，先核实实际路径/状态。

**Interfaces:** 本机帮助支持的官方 `plugin marketplace`/`plugin add`/定向 `plugin list`；新 app-server `skills/list`；普通 Git 快进与推送。命令、版本和完整 Skill 名以当时实测为准。

- [ ] 核实客户端版本/帮助、来源路径、安装状态、三处 Git 状态和远端；确认无同名冲突或用户修改，备份配置/旧目标安装并记录其他插件与素材哈希。
- [ ] 正常快进已验证源到开发主目录和稳定注册目录，再核对完整性。用实际官方定向更新命令安装并启用，不手工编辑生成缓存或覆盖整份配置。
- [ ] 新宿主 forceReload 后发现八项 user Skill、均启用并指向新版；安装文件集合/字节与源一致。读取文件不代替宿主发现证据。
- [ ] 独立新会话实际调用新项，分别观察仅点名/简明概览与明确完整方案；另观察普通请求匹配。保存请求、实际安装文件读取、最终回答和语义判定；自动匹配只作本次观察。
- [ ] 按当时已授权环境执行只读验证并核对前后字节。若只读沙箱辅助程序失败，如实保留，不改 ACL/全局配置，不把当前权限下的只读任务描述为操作系统只读沙箱通过。
- [ ] 保留已有配置和其他插件；正常推送既有仓库目标分支，不强推，核对远端 SHA 与稳定源跟踪。若真实权限/冲突/能力阻挡，报告具体证据、已完成层级和最小下一步。
- [ ] 包外交付结果：客户端、注册/安装/启用、八项发现、新项真实调用、配置/文件保持、安装路径、远端提交与维护方式；保持源包哈希不因安装记账改变。

## 执行交接与计划自检

执行方法待本计划审阅时选择。建议 Native：十一份 Skill 内容和强制资源合同联系紧密，本会话集中实现，独立行为评估与最后整包审阅保留；多代理实施则按相同接口逐任务交接，不把类型参考拆成多个 Skill。

自检：设计六项职责映射 Task 1 十一文件；全部触发/选择/类型/控制/预览/小改和五条 Review Focus 均有行为输入。Task 2 精确消费同一标识和九参考，合成素材编码与现有接口一致；Task 3 只消费已完成且已授权的源包。实际代码接口只增量扩展校验器/测试，原始案例与评估记录不进入产品运行路径。
