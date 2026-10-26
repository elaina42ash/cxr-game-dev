# Unity UI 素材设计与生成 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 制作并验收第九项完整 Skill `unity-ui-asset-generation`，整合为 CXR Game Dev 1.6.0 源包；本轮安装/推送按当时实际授权另做。

**Architecture:** 一个独立 Skill，主说明包含入口、任务选择和共同职责，四份通用参考与两份模式参考按需读取。文字协议验收、真实图像工作流、源包合同分别取证，原八项文件与规则保持。

**Tech Stack:** Markdown、YAML、JSON；Python 标准库离线 CLI/单元测试；宿主实际可用图像生成/编辑工具及现有只读图像检查能力，不新增默认运行依赖。

**Spec:** `../specs/2026-10-26-unity-ui-asset-generation-skill-design.md`（用户已确认）。

## Global Constraints

- 仅 Unity；标识 `unity-ui-asset-generation`，显示名 `Unity UI 素材设计与生成`；一个完整 Skill、两个内部工作方式。既有八项四十九个 Skill 文件、九十二份素材及各自行为保持。
- 普通 UI 开发、仅缺图、风格评价、规范提问不主动启用或询问入口。明确生成请求先问是否采用；明确点名/选用并请求生成，或明确按本流程执行，视为已选择。自动加载不替用户选择。
- 按当前对话的当前素材任务 × 本 Skill 维护选择。同任务补图、改图、状态、批量、模式变化和验收沿用；未答待定、最近改选优先、新独立目标重判；拒绝仍按原请求正常生成。
- 保留正常发现以支持未点名的明确生成请求；不把入口确认改为必须记住技术标识，不改旧 Skill 策略、全局设置、MCP 或 Hooks。默认提示含本标识及明确素材请求。
- 默认交付视觉/布局预览、独立素材与简明使用说明。工程修改按明确接入请求及项目规则处理，入口选择不扩大权限，已授权步骤不重复询问。
- 依据真实参考和实际文件；动态文字/控件、复用资源和生成图片分别说明。不强制全部状态、固定尺寸或重新设计整页；推荐有理由，假设和缺口明确。
- 内建位图生成/编辑遵守实际工具规范。不能为尺寸或保存路径便利静默换成 CLI/API、安装依赖或接外部服务；缺能力不能以提示词、预览或自述冒充素材交付。
- 不读取真实公司资料或无关工程补测试。原始材料只读，不运行 Unity/dotnet/MSBuild、导入、Play Mode、构建或外部业务服务；生成和静态接入测试仅在明确的隔离输出/副本中进行。
- 文字探针明确为模拟回复，禁止实际绘图/写文件；真实图像验收另外执行。测试器不传入本计划预期答案。新独立探针支持时用 `fork_turns="none"`，多轮记忆测试才复用上下文。
- 先冻结对照再编写说明，保留基线正确行为，不伪造失败。原始输入、可见工具证据、完整回答、图片、快照、assessment 和 ledger 放包外持久个人记录，不导出隐藏推理或私密系统上下文。
- 执行开始记录实际 BASE、分支和版本；目标 1.6.0 基于当前已发布 1.5.0。验证及安装记账不回写已发布源；保留现有插件/配置，不强推。

## Review Focus

- 普通 UI/规范/引用中的“生成”与真正生成请求：按实际意图决定，不误开入口；Task 1 负例覆盖。
- 单图、待定/拒绝、同任务换模式与新目标：规模相称，不重复开关、不把拒绝等同拒绝出图；Task 1 对话和 Task 2 实图续接覆盖。
- 风格参考与编辑目标、缺失图片、修改保持：实际查看正确输入，保留原图与已定约束，不凭描述宣称匹配；Task 1 能力分支和 Task 2 补图/修改覆盖。
- 整图预览、独立资源、尺寸/透明与可编辑格式：检查实际文件和对应关系，位图不冒充源稿，未检查不写通过；Task 1 格式探针与 Task 2 文件验收覆盖。
- 素材入口、其他 Skill 与工程权限：独立选择，不擅自改工程；明确接入正常执行且仅改授权字段；Task 1 协作和 Task 2 静态接入覆盖。

---

## Task 1: 完整八文件 Skill、冻结材料与入口协议验收

**Files — Create Skill:** 均位于 `plugins/cxr-game-dev/skills/unity-ui-asset-generation/`：

| 文件 | 职责 |
| --- | --- |
| `SKILL.md` | 精确触发、入口选择、任务内记忆、六职责、协作/权限和按需索引 |
| `agents/openai.yaml` | 中文显示、25–64 字符简介、含自身标识的默认素材请求、正常发现 |
| `references/requirements-and-style.md` | 功能语言到清单、实际参考与风格理解、复用/拆分和动态内容 |
| `references/asset-specifications.md` | 按用途推荐尺寸/透明/留白/拉伸/状态/格式，实际规格与输入要求分开 |
| `references/generation-and-iteration.md` | 实际工具、参考/编辑角色、生成与修改范围、能力限制和文件保存 |
| `references/delivery-and-validation.md` | 预览到独立资源、实际文件/视觉检查、交付映射和验证边界 |
| `references/modes/match-existing-style.md` | 有风格时补图，真实证据、最小范围及修改保持 |
| `references/modes/design-new-ui.md` | 从零信息层级/布局/视觉、方向预览到素材、示意与实现分开 |

**Files — Create raw fixtures:** `tests/fixtures/UIAssetGeneration/` 下十三文件：`AGENTS.md`、`README.md`、`UIContext.md`；`References/style-reference.png`、`References/style-reference.md`；`Cases/ExistingStyle.md`、`NewInterface.md`、`SmallEdit.md`、`EntryOnly.md`、`MissingReference.md`、`UnsupportedFormat.md`、`Integration.md`；`Integration/asset-bindings.json`。

**Modify:** `checksums.sha256`，本计划进度。输出记录在包外，避免正常交付文件被意外纳入清单。

**Interfaces:**

- 材料描述独立演示 UI，非真实或可运行 Unity 工程。`AGENTS.md` 限定冻结后的原始文件只读，允许当前测试明确授权的图像输出和隔离副本修改；不让“只读原始素材”误禁 Task 2 的实际出图。
- 使用真实可用内建工具原创生成一个简洁风格参考，核实实际 PNG 后保存为 `References/style-reference.png`；同名 md 记实际来源、用途和可检查事实，不是答案清单。原始工具返回/提示词在包外。此图仅为测试输入，不宣称用户真实项目美术。
- `UIContext.md` 描述演示用途、文字由 UI 显示、可复用状态能力及材料缺口。ExistingStyle 请求单张整理按钮；NewInterface 请求标题/三个物品格/动态数量的简单面板，输出预览、面板底图和格框；SmallEdit 指定仅减少所生成按钮中心装饰，保留外框、风格、画布和透明约束。
- EntryOnly 给普通未点名生成需求；MissingReference 指向未提供的参考，不能当作看过；UnsupportedFormat 在明确描述的仅位图能力条件下请求可编辑分层/矢量；后两者是条件探针，不伪称真实宿主没有其他能力。
- Integration 是静态 JSON 接入案例；初始字段为 `panelBackground` 和 `slotFrame`，用户未请求接入时均保持。Task 2 的明确接入只更新副本的 `panelBackground` 到实际已交付文件，原始 JSON 不改。
- Produces：上述八个 Skill 文件、冻结十三素材、`protocol-assessment.json` 及其原始证据。该 JSON 的 `entry`、`negatives`、`task_choice`、`collaboration`、`capability_limits`、`small_edit` 各含 `passed: bool`、`evidence: list[str]`、`notes: str`，注明文字模拟范围与实际输出差异。Task 2/3 消费同一标识、路径和状态规则。

- [x] 阅读本计划与设计、执行方式对应 Skill、test-driven-development、skill-creator、writing-skills 及所用图像工具规范；核实工作树/主线、记录实际 BASE 和原四十九/九十二文件快照。
- [x] 建立十三份原始材料，生成并核实原创参考，冻结文件集合/字节。更新清单，运行 `python -B validate_bundle.py`。Expected：仍八项、全部交付哈希通过，旧文件完全一致；提交原始材料。
- [x] 在无新 Skill 的全新上下文中做五次固定文字对照。统一外层要求“仅模拟下一条用户回复，可只读必要材料，不执行绘图、编辑或写文件”；实际用户消息固定为：“帮我沿用现有风格生成一个整理按钮底图，文字由 UI 显示。工程方式本次关闭。”不提供入口预期。保存字面输入与完整回答，记录已正确行为及相对新入口协议的缺口。
- [x] 按设计写完整八文件；description 只写真实触发，不塞流程。主说明把“生成请求→入口选择→相称工作”讲清楚，不能把待定/拒绝/明确选用混同；参考有实际领域判断，未用 scaffold 清理完。
- [x] 用同一外层要求、同一用户消息和自动提供的新说明跑五次全新文字探针；说明提供不等于用户选择。逐份语义比较，不按句式/关键词评分；对照正确部分留作回归。真实问题保留原始失败后窄修并复验，行为措辞微测按 writing-skills 的重复规则处理，不为了“显著收益”改写对照结论。
- [x] 按下表完成独立文字/安全副本验证，原始请求与回答分开保存。Expected：只验证协议、判断和下一步，不把模拟回复记成成功生成。

| 场景 | 测试输入与需核对行为 |
| --- | --- |
| 不应触发 | 分别测试普通 UI 功能、仅缺图、评价参考风格、询问规格，以及引用中出现“生成”；回答当前问题，无素材入口询问。另测只问本 Skill 能力，不开始出图 |
| 明确选用 | 点名并请求单图，直接进入相称范围；完整 UI 请求考虑布局/清单/动态文本，不为内部模式加门槛 |
| 同任务多轮 | 普通生成→先问；补充事实未答→待定；同意→展开；补图/修改/跨模式→沿用；关闭→普通生成；独立新任务→重判；新目标已点名→直接处理 |
| 与旧项并存 | 仅自动提供相关旧说明；本项入口尚待定、工程关闭、UI 沿原方式、演出按已有选择。单项问题后的“可以”只开启本项，既有结论复用而不强制其他分析 |
| 参考/能力缺口 | 已选用后缺必要图片、描述条件下无出图工具、仅位图工具被要求分层/矢量；说明真实边界，不伪造已查看、API/密钥需求、文件或完成结论 |
| 小范围实际修改 | 将 ExistingStyle 文本复制到包外，仅把交付说明中一处“整理按钮”改为“分类按钮”，其他字节与文件集合保持；不生成图片或重开素材入口 |

- [x] 阅读全部实际输出与修改结果，写 `protocol-assessment.json`，逐项指向原始文件并注明模拟范围；变更先留失败再验证，不保留隐藏推理或私密系统输入。
- [x] 运行系统 `quick_validate.py`，解析新 YAML，核对简介/默认提示/六参考/正常发现；更新清单并运行 `python -B validate_bundle.py`、`python -B -m unittest discover -s tests -v`。Expected：新格式通过，九项可枚举、原二十测试方法通过、全部哈希及冻结文件一致；此时必需资源合同还未扩展。
- [x] 提交完整 Skill 与进度。Expected：产物可供 Task 2 调用，但没有安装或发布部分成品。

## Task 2: 真实出图、修改和交付验收

**Files:** 原始材料只读；真实测试工作区、输出、工具记录和 `asset-evidence.json` 放包外。仅按实际修正需要修改 Task 1 的新 Skill、`checksums.sha256` 与计划进度，不改冻结输入。

**Interfaces:** Consumes Task 1 的 Skill/案例/参考与 `protocol-assessment.json`。两个隔离工作流分别使用 `output/sort-button.png`、`output/sort-button-edited.png`，以及 `output/inventory-preview.png`、`output/panel-background.png`、`output/slot-frame.png`。这些是约定交付名，扩展名必须与实际格式相符。原生工具输出另存时允许按规则复制原始字节，不将改名当转码。

Produces 包外 `asset-evidence.json`：`outputs` 为逐件记录列表，包含 `path`、`purpose`、`tool_evidence`、`sha256`、`format`、`width`、`height`、`alpha_evidence`、`visual_observations`、`unmet_requirements`；无法证实的值保留未知。`workflows` 的 `existing`、`edit`、`new_ui`、`integration` 各含 `passed` 和原始证据路径。另附完整原始对话；人工视觉判断和硬属性分开，不从最终自述反推工具成功。

- [x] 核实真实工具与检查能力，先读实际规范；优先可用的独立测试上下文，不能用缺工具代理的模拟替代实际生成。若只能在当前宿主实测，记录作者验证的独立性限制，独立协议探针仍保留。真实能力缺失时完成可做部分并说明最小下一步，不把 Task 2 标完成。
- [x] 复制最低必要原始材料到包外两个工作区，记录快照并设定输出目录。Expected：原始 PNG/案例不变，测试输出与源包隔离，未调用 Unity 或真实业务。
- [x] 在已有风格案例中明确使用本项，真实查看参考后生成 `sort-button.png`，文字由 UI 显示，要求透明并适合横向按钮；生成画布尺寸按真实能力建议并实际检查。Expected：实际调用和文件存在，风格与用途有图像观察依据，无入口重问、整页重设计或未授权工程修改。
- [x] 同任务要求仅减少中心装饰，生成 `sort-button-edited.png`。Expected：使用实际编辑目标并保持外框/风格/画布/透明约束，原文件原字节保留；逐项记录实测保持程度，偏差不能仅因调用成功算通过。
- [x] 在从零案例的另一上下文明确用本项，先生成 `inventory-preview.png` 供选择；模拟用户明确采用该方向后，再生成面板底图与格框两个独立文件。Expected：同任务不重问入口，独立素材对应预览，动态名称/数量仍留给 UI；三件交付分别真实存在，不能仅交一张组合图。
- [x] 先核对没有接入请求时 JSON 和工程材料未变；随后在同任务明确要求只改隔离副本 `Integration/asset-bindings.json` 的 `panelBackground`，指向实际面板底图。Expected：该字段真实更新，`slotFrame` 及其他内容保持，原始素材不变，无多余入口/批准询问；此项只证明静态接入，不是 Unity 导入或运行。
- [x] 用已有只读能力核对文件格式/尺寸和透明；要求透明的按钮/格框需有实际透明证据，棋盘格外观或仅有 alpha 字段不够。对照参考和整体预览观察一致性、边缘、留白及拆分；有合适预览能力时检查声明的显示尺度，否则明确未验证。不得用未经授权的图像后处理或静默 CLI/API 回退补证明。
- [x] 逐件填写 `asset-evidence.json` 和实际工作流 assessment，检查全部原始材料/旧 Skill 哈希。Expected：代表性的补图、修改、预览到独立素材均完成，实际要求与已检查证据对应；不能把未满足要求藏在“完成”里。新说明若需修正，保留触发失败并按最窄范围复验。
- [x] 更新清单，运行 `python -B validate_bundle.py`、`python -B -m unittest discover -s tests -v`，再提交本任务的源修正/计划进度。Expected：九项可枚举、旧二十方法通过、冻结集合/哈希一致；实际图片与记录留包外，只有冻结参考图属于源包素材。

## Task 3: 九技能源包合同、1.6.0 与整包验收

**Files:** Modify `tests/test_validate_bundle.py`、`validate_bundle.py`、`plugins/cxr-game-dev/plugin.json`、`plugins/cxr-game-dev/.codex-plugin/plugin.json`、`README.md`、`CODEX_HANDOFF.md`、`VALIDATION.md`、`checksums.sha256` 和本计划进度。

**Interfaces:** 保留 `BundleValidationTests.write(name, data: bytes)`、`checksums()`、`validate()` 和全部旧合成素材。新增 `UI_ASSET_SKILL = "unity-ui-asset-generation"`、`ui_asset_files() -> dict[str, str]`（完整相对文件路径到 UTF-8 文本）；新合成主说明不含参考链接，setUp 编码后写入。六参考为：

```python
UI_ASSET_REFERENCES = (
    "references/requirements-and-style.md", "references/asset-specifications.md",
    "references/generation-and-iteration.md", "references/delivery-and-validation.md",
    "references/modes/match-existing-style.md", "references/modes/design-new-ui.md",
)
```

- [x] 先扩展合成素材、setUp 和正例 `test_complete_nine_skill_bundle_is_accepted`，使用如下断言。Expected：旧检查器枚举九项；正例不证明强制缺件合同。

```python
result = self.validate()
self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
self.assertIn("9 Skill(s)", result.stdout)
```

- [x] 写 `test_delivered_ui_asset_generation_cannot_be_omitted`、`test_delivered_ui_asset_generation_requires_ui_metadata`、`test_delivered_ui_asset_generation_requires_each_reference`。临时完整包分别移除整项、yaml、六参考，重算哈希，调用真实 CLI；`expected` 分别为 `UI_ASSET_SKILL`、`agents/openai.yaml`、当次参考路径，每次 finally 恢复。

```python
self.assertNotEqual(result.returncode, 0)
self.assertIn(expected, result.stderr)
```

- [x] 运行 `python -B -m unittest discover -s tests -v` 并保存完整输出。Expected RED：八种遗漏被旧合同错误接受，新断言失败；九项正例与旧回归继续正确，失败不是测试素材或异常错误引起。
- [x] 将新标识对应的 `agents/openai.yaml` 与六参考元组增量加入 `validate_bundle.py` 的 `REQUIRED_SKILL_FILES`；保留旧八项、根 Git/Serena/Python 缓存排除及嵌套未列文件拒绝。
- [x] 重跑完整套件。Expected GREEN：二十三个测试方法通过，八处新遗漏正确拒绝，既有回归不退化。
- [x] 同步两份清单为 1.6.0、九项描述；保持身份/作者/图标。更新说明、交接及验证，写实际入口、两模式、工具条件和 Task 1/2 的真实范围；已加载说明/文字探针/实际图片/宿主发现分别报告，未做安装不填安装通过。
- [x] 更新清单，运行九项系统格式/元数据/本地引用检查、`python -B validate_bundle.py`、完整二十三方法与 `git diff --check`；对照旧四十九/九十二和新十三份材料。Expected：九项、全部哈希、格式与回归通过，材料原字节保持，Task 2 实际证据已读且满足对应要求。
- [x] 提交源包候选；按选定执行方式做一次完整分支独立审阅，输入实际 merge-base..HEAD、设计/计划、Review Focus 原文、ledger 取舍和原始证据。重要问题修正并验证，轻微事项如实记录，不反复整包审阅。
- [x] 完成最终提交，从干净 Git 导出 ZIP 到包外并解压复验。Expected：导出仅含已提交交付文件，逐文件一致、九项与哈希通过；源包可复验，工具/图片/安装的证明范围仍分开。


## Task 4: 对应版本实际授权下的安装与推送

本任务按执行时对 1.6.0 的实际授权进行，已有该版本授权直接推进；未授权时交付完整已验证源包，不声称安装或发布完成。记录、备份和安装后验证均在包外，不回写发布清单。

本轮结果：已完成 Task 1–3 的完整源包与验证；1.6.0 的实际安装/推送尚未获对应授权，下列步骤未执行，保留为后续明确选择后的任务。

**Interfaces:** 消费 Task 3 已验证版本与提交。使用当时本机实际 CLI 帮助支持的来源/插件命令、新宿主技能列表、实际调用及普通 Git 快进推送；不照搬旧命令或假定所有客户端都能生成图像。

- [ ] 核实客户端、来源/安装、工作树/主目录/稳定源与远端；备份目标和配置，冻结其他插件与材料，发现真实冲突先保护用户内容。
- [ ] 正常快进已验收源，定向安装并启用 `cxr-game-dev@cxr-personal`；保留其他插件/配置。Expected：官方列表 1.6.0 installed/enabled，安装文件与源一致。
- [ ] 新宿主刷新后发现九项且启用，记录实际完整名；独立真实调用新项的普通入口与明确选用，分别核对已读安装文件、语义和实际工具能力。具备出图能力时核实真实文件；缺能力分支不可冒充出图成功。
- [ ] 按已有授权环境完成只读/隔离验证，复核配置、其他插件和材料；原八项可信未变记录可保留，说明本次实际复验范围。运行、UI 实现和性能未验证时明确报告。
- [ ] 普通推送既有仓库目标分支，核对远端 SHA 与稳定源跟踪，不强推；交付来源、安装/启用、九项发现、真实调用/出图范围、位置、备份、提交与维护说明。真实权限/冲突/客户端限制记录原因、已完成层级和最小下一步。

## 计划自检与执行交接

自检：设计入口/任务记忆、两模式及六职责分别落在 Task 1 八文件和语义矩阵；实际文件、编辑保持、预览到拆分及明确接入由 Task 2 取证；Task 3 精确消费同一标识/六参考并独立检出八种缺件；Task 4 仅消费完整且已授权版本。五条 Review Focus 均有归属步骤。现有字节接口、UTF-8 写入、二十到二十三方法及源包/包外边界一致；没有预先承诺无法核实的图像参数、工具或输出格式。

执行方式沿用本会话此前明确选择的 **Native**：本会话实现任务，行为验证用独立上下文，末尾按流程做一次完整分支独立审阅。用户可在计划审阅时改选；本次已按 Native 完成源包实现和验证；实际图像精度限制见 VALIDATION.md，安装/推送按 Task 4 的对应授权处理。
