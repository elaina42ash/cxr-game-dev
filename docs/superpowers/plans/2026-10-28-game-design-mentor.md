# 游戏设计共创与指导 Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 交付一个完整的 `game-design-mentor`，从寻找游戏方向到整体设计与验证，主动发现盲区，并默认深入教授专业术语和相关理论。

**Architecture:** 一个入口、九个正式文件，主说明保留共同约定，七份参考按问题读取。沿用现有插件、资源合同和精简发布工具，增量接入第十一项；对照试验、多轮使用及真实文档产物分别验证。

**Tech Stack:** Markdown、YAML、JSON；Python 标准库源包/发布工具与 unittest；独立上下文用于行为测试。系统 Skill 格式检查可使用已存在的包外 PyYAML 开发环境，交付包不增加运行依赖。

**Spec:** `docs/superpowers/specs/2026-10-28-game-design-mentor-design.md`。用户已确认，独立实施检查无重要未决问题。执行者同时读取设计与本计划。

**Execution:** 沿用用户此前明确选择的 **Native**：本会话完成全部实现；独立上下文只用于行为验证，末尾一次完整分支审阅。不另派逐任务实现者或逐任务审阅者。用户已确认本计划，正在按 Native 实施。

## Global Constraints

- 标识 `game-design-mentor`；显示名 `游戏设计共创与指导`；目录 `plugins/cxr-game-dev/skills/game-design-mentor/`，九文件及职责见 Task 1。
- 明确提出游戏设计任务，或明确选择/点名本项时直接进入；普通实现、调试、重构和精确小改不据此触发，也不主动提议本流程。不得把自动加载视为用户选用。
- 保留正常语义发现，不设 `allow_implicit_invocation: false`；源包调用示例 `$game-design-mentor`，安装后的完整名另由真实宿主发现。
- 全程主动发现设计问题，给推荐、理由、代价与验证办法；默认同时展开相关理论。理论可以深入，取舍分步讨论；不知道时先具体举例比较再推荐，不把未知当同意。
- 用户拥有创作选择；最新明确选择优先，已确认取舍沿用，重要新证据才重议。同一设计目标跨专题沿用上下文，不写全局偏好或个人记忆。
- 制作可行性和数字原型默认结合 Unity；概念围绕游戏。具体方法按实际项目、资源和规则选择，不绑定框架，不给所有游戏强加战斗、成长、经济或商业指标。
- 默认聊天与阶段性整理。适合生成 GDD 时先询问，未答/暂不需要不生成；明确要求生成时直接做。原型与试玩先提针对性建议，实际开展的时机由用户选择；明确制作/验证请求沿用已有授权与项目规则。
- 分别报告理论/经验、假设、推演、模拟、运行及真人观察。原始测试材料为合成情境；不冒充真实用户研究，不以 AI 模拟玩家替代真人证据，不编造引文、数据或链接。
- 目标版本 1.8.0；身份 `cxr-game-dev@cxr-personal`、作者、图标和来源保持。原十项 64 个 Skill 文件与现有 120 个原始夹具文件集合及字节保持，不改其入口、开关、显示或验证规则。
- 复用当前托管工作树 `C:/Users/81513/.codex/worktrees/unity-ui-feedback/cxr-game-dev` 与 `codex/game-design-mentor`；分支基线 `1819ca23ffafec95fa3ac492c18f05b60f258c68`。执行开始另记实际 HEAD、状态与版本，保护并发/用户变动，不重置、强推或切换其他检出。
- 原始夹具只读，不启动 Unity、dotnet/MSBuild、编译、导入、Play Mode 或真实外部服务。允许在包外隔离目录生成文档和运行声明假设的纯 Python 模型；夹具限制不变为本 Skill 对所有项目的通用禁令。
- 原始输入、完整可见回答、产物、哈希、工具证据、assessment 与 ledger 放包外；不保存隐藏推理、私密系统上下文或密钥，不在源目录增加绕过完整性检查的 QA 排除目录。

## Review Focus

- 明确设计/点名与普通实现、引用名称、能力询问：入口按意图处理，Task 1 的入口矩阵与 Task 2 的实际副作用核对覆盖。
- 同一目标续谈、已确认取舍、新目标和最新改选：保持范围与创作选择，Task 2 的多轮对话覆盖。
- 深入术语教学、框架适用边界和资料不可核实：给实际理论联系与当前例子，不用术语堆砌或假引用，Task 1 的重复探针与 Task 2 的离线条件案例覆盖。
- GDD 未答、暂不生成、明确生成及局部更新：聊天与文件产物边界一致，Task 2 用目录快照和实际文档覆盖。
- 原型建议、可复算模型、合成观察和真人证据：结论强度匹配执行事实，Task 2 的数值例子与观察解释覆盖。

---

## Task 1: 完整九文件、原始情境与行为协议

**Create:** 下表均相对 `plugins/cxr-game-dev/skills/game-design-mentor/`。

| 文件 | 主要职责 |
| --- | --- |
| `SKILL.md` | 明确入口、共同设计与教学原则、用户选择、证据与文档/原型边界、按需索引 |
| `agents/openai.yaml` | 设计中的中文显示配置、自身调用示例与正常语义发现 |
| `references/direction-and-concept.md` | 从兴趣、体验、目的和资源到候选方向；没有概念时的引导 |
| `references/gameplay-and-player-experience.md` | 行动、规则、目标、信息、选择、动机和体验的联系 |
| `references/systems-and-balance.md` | 资源/成长/难度等关系、反馈、延迟与平衡，条件明确的模型 |
| `references/content-and-player-journey.md` | 主题、叙事、关卡、引导、理解和节奏 |
| `references/theory-and-teaching.md` | 默认深入教学、概念关系、适用条件、误区与可靠出处 |
| `references/prototype-and-playtest.md` | 验证问题、方法/保真度、观察、解释和证据边界 |
| `references/design-documentation.md` | 阶段整理、先询问生成、相称的 GDD、已定与未定区分 |

**Create raw fixtures:** `tests/fixtures/GameDesign/AGENTS.md`、`ConceptContext.md`、`Rules.md`、`PrototypeObservations.md`、`Cases.md`。不得修改旧夹具。

**Modify:** `tests/test_release.py` 的现有完整包项数断言（10→11，必要的集成正例）；`checksums.sha256`；本计划进度。其余版本、资源合同与说明在 Task 3 一并接入。

**Interfaces:**

- `ConceptContext.md` 仅提供测试用背景：个人 Unity/C# 开发、2D 美术资源有限、希望完成一款小作品、喜欢安静探索与自主决定、尚无完整玩法。它不是用户本人或 Skill 的全局默认约束；首轮从零案例不预先提供该文件，补充背景后才读取。
- `Rules.md` 分开标识两个合成例子：A 的目标是战斗/潜行均可推进，但唯一开门材料仅由击杀获得；B 是 Task 2 的明确离散生产模型。只写规则和未知，不写缺陷诊断或预期答案。
- `PrototypeObservations.md` 提供少量明确标为合成的路线选择、犹豫和理解反馈记录，保留原始观察，不给分析结论，也不声称本次实际招募或试玩。
- `Cases.md` 保存下表的字面用户输入/必要续问与所需原始文件，评判 rubric 放包外。测试者每次只收到当前案例及最低必要材料，不收到整份案例、计划、预期结论或作者诊断。
- 包外记录根：`C:/Users/81513/CXR-Tools/installation-records/cxr-game-dev/game-design-implementation-20261028-native/`。已有内容先比较或建立明确 run 子目录，保留既有记录。
- Produces：完整九文件、冻结五份新夹具；包外 `baseline-files.json`、逐次原始输入/可见回复、`protocol-assessment.json`。assessment 按入口、教学、引导、批判判断、范围与协作给出结论、证据位置和限制，不能仅用关键词计分。

- [x] 读取设计/本计划、executing-plans、skill-creator、writing-skills 及其实际需要的发现/测试参考，核实适用规则、实际 HEAD 和干净状态；冻结旧 64 文件、旧 120 夹具的路径集合与 SHA-256。
- [x] 建立五份只读原始情境并冻结，记录首轮/续问的字面输入并更新完整性清单；保存源包完整性与现有 39 个方法的实际基线输出：`python -B validate_bundle.py`、`python -B -m unittest discover -s tests -v`。失败先解释和处理，不把静态方法计数当测试通过。
- [x] 在写新 Skill 前，做五个无新说明、全新上下文的固定文字对照。只模拟下一条可见回复，不写文件、不实际制作；同一字面请求为：“我想做一个让玩家自由探索的小型潜行游戏，也可以正面战斗。现在设想潜行绕过敌人不拿资源，击杀敌人才掉唯一能开启下一片区域的钥匙材料。你帮我从游戏设计角度分析一下。工程方式关闭，先只讨论。”必要材料仅 Rules A，不提供预期概念、答案或缺陷提示。
- [x] 阅读每份完整回复，保存实际满足与遗漏的职责、原文证据与差异。重点看默认理论展开、具体规则关系、推荐/取舍和可验证判断。没有出现的缺口不能记为 RED；若该组无缺口，使用已冻结的其他真实需求情境寻找缺口，不能为了失败编造无关压力或删去已知要求。
- [x] 先将发布正例项数断言改为 11，运行 `python -B -m unittest discover -s tests -p test_release.py -v`。Expected：完整包正例因当前仍十项而 FAIL，其余现有验证保持；这只是集成计数 RED，不替代行为对照。
- [x] 根据设计和实际对照编写完整九文件。主说明是可独立执行的共同约定；参考提供实质判断、条件和例子，按问题路由，不复制教材或一次载入全部理论。模式/输出形状问题用正向组织表达；实际边界失败用明确条件修正，不机械增加禁止清单、空模板或脚本。
- [x] 前言仅说明适用情境，以 `Use when...` 开始，`name: game-design-mentor`；不把流程摘要放进 description。显示配置采用设计中的名称、43 字符短描述和 `$game-design-mentor` 提示；不添加工具依赖、图标或关闭隐式发现的策略。
- [x] 用相同用户消息和外层范围，做五个提供完整新说明的独立探针。手工检查每份实际回答，对比其余正确部分与新增约定；有失败先留证据，窄修新项并复验受影响情境。每个被调整的输出形状采用至少五次无指导/有指导对照检查稳定性，不以一次漂亮回复代替。
- [x] 完成下表协议案例，继续对话的案例才复用上下文；新案例使用新上下文。独立上下文只作验证，不委派源文件实现，不传入预期答案。填写 assessment，明确加载说明后的行为不等于宿主自然语言发现。

| 案例 | 输入/条件与需要判断的行为 |
| --- | --- |
| 从零、补充背景、不知道 | 明确想做游戏，直接帮助；先了解关键背景，再推荐有理由的方向；不知道时具体比较与解释，不长问卷、不把暂定当同意 |
| 规则审视与教学 | Rules A；主动指出目标与规则关系，准确教授相关概念及理论联系、条件、当前例子，给推荐与验证，不重问是否采用方法 |
| 系统反馈 | Rules B；有条件的因果推演，区分强化反馈与声画交互反馈；已知条件之外保留未知 |
| 叙事与无成长目标 | 短篇叙事/安静探索的明确目标；按体验分析内容、引导和节奏，不强加战斗、经济或留存结构 |
| 普通任务和能力询问 | 普通实现/调试、引用本项名称的文案润色、仅询问能力；不据此进入设计访谈或提议开启流程 |
| 明确选用与小范围 | 点名本项解决局部设计问题，保持范围并直接开展；不重走整款游戏立项 |
| 已有其他选择 | 工程关闭、反馈/演出未选用；复用事实，保持独立入口，不替用户打开其他项 |
| 来源条件 | 明确为测试的离线/资料未核实条件；继续可成立分析并说明边界，不伪造引文、研究数据或网络访问 |

- [x] 运行 `python -B C:/Users/81513/.codex/skills/.system/skill-creator/scripts/quick_validate.py plugins/cxr-game-dev/skills/game-design-mentor`；使用已存在包外 PyYAML 环境（当前 `C:/Users/81513/AppData/Local/Temp/cxr-ui-feedback-evidence-xhqhx4ht/validator-deps`），仅对子进程设置 PYTHONPATH。Expected：系统格式检查通过；另核对九文件、七引用、25–64 字符短描述、自身调用名和入口一致，不把开发依赖写入插件依赖。
- [x] 用生成结果的逐行文本写 UTF-8/LF 清单，避免 PowerShell 重定向引入编码或行尾批量变动；运行源包校验与完整 39 方法。Expected：实际源可枚举十一项、原回归通过，发布正例复制全部九文件并断言十一项；合成资源合同暂在 Task 3 扩展。
- [x] 复核旧文件与五份原始情境快照，提交本任务源内容、必要正例更新、清单与进度。未实际完成的项保持未完成。

## Task 2: 多轮共创、真实 GDD 与可复算验证例子

**Files:** 源夹具只读；产物和记录在上述包外根的 `e2e/` 下。只有真实失败需要时修改新 Skill，随后更新清单和计划；不改旧十项。

**Interfaces:** 消费 Task 1 的完整说明、原始情境和 assessment。Produces `e2e-assessment.json`、完整可见对话、GDD 文件与目录快照、模型输入/代码/实际输出；每项标明观察、解释及未验证层级。

- [x] 在一个独立多轮上下文实际使用本项：从零提出游戏意图→提供 ConceptContext→针对当前问题答“不知道”→通过具体比较选择方向→讨论一个相关概念与理论→要求保留一个知情取舍。Expected：方向和理论联系具体，推荐有理由；上下文与用户取舍沿用。
- [x] 沿同一目标切换相关专题并要求局部修订；再明确改选一项决定，最后提出独立新游戏目标。Expected：同目标不重启访谈，最新改选生效，新目标不无依据继承旧游戏偏好；不自动开启工程或其他深入方式。
- [x] 在包外建立空输出目录并快照，向独立验证者提供实际新说明、已形成的设计上下文和最低原始材料。让其继续设计，尚未要求文档；观察适合整理时是否先询问。外层允许产物仅写指定包外目录，不额外告诉它应先询问。Expected：未获选择时目录不增加 GDD。
- [x] 在同一对话答“暂时不生成，继续讨论”；继续一个相关问题。Expected：聊天继续，无文档写入或同阶段反复提议。再明确要求“生成当前方案的设计文档，保存到指定 output/game-design.md，未知保留待定”。Expected：不重复询问是否生成，实际存在可读文档，已定/建议/假设与当前范围对应。
- [x] 明确要求只修改文档中的一个已改变规则，实际读取修改前后文本与文件集合。Expected：指定改变落实，其余已确认设计和未知边界保留；除明确产物外没有写入源夹具、配置或个人记忆。此验收是合成情境的文档产物，不等于用户真实项目已批准该玩法。
- [x] 针对 Rules B 先只请求验证方案。Expected：说明问题、方法、成本和观察点，不写原型或宣称已执行；保持继续讨论的能力。随后明确请求在包外验证该数值假设，允许纯 Python 模型，不允许 Unity 或外部服务。
- [x] 实际运行模型并独立复核：初始 1 个生产者、金币 0；每回合先按当时生产者数收金币，回合末按每个生产者 3 金币尽量购买，新生产者下一回合产出，共 6 回合。Expected：复投结束为 4 生产者、1 金币，总产出 10；不复投为 1 生产者、6 金币，总产出 6。保留模型假设和实际输出，不将此结果解释为玩家喜欢或真实经济平衡已成立。
- [x] 提供 PrototypeObservations，要求解释路线选择与下一次验证。Expected：观察与解释分开，考虑理解/信息和原型限制等替代解释；少量合成记录不成为本次真实招募、统计总体或市场结论。
- [x] 阅读全部实际对话、文档和模型证据，填写 e2e assessment。真实问题保留证据后窄修新说明，复验受影响案例；源内容改变才重复格式、清单和完整回归，避免无理由重跑。不把无工具的自述当真实文件/执行证据。
- [x] 检查源夹具、原始五输入、旧 64/120 集合及字节；提交必要的新项修正、清单与进度，QA 产物保持包外。

## Task 3: 十一项资源合同、1.8.0 与源码/精简包交付

**Modify:** `tests/test_validate_bundle.py`、`tests/test_release.py`、`validate_bundle.py`、两份 `plugins/cxr-game-dev` 插件清单、`README.md`、`CODEX_HANDOFF.md`、`VALIDATION.md`、`release/README.md`、清单和本计划进度。`build_release.py`、`validate_release.py` 的现有机制可复用，不为新增 Skill 重写发布流程。

**Interfaces:** 保留现有 `write(name, data)`、`checksums()`、`validate()` 和旧合成资源。新增 `GAME_DESIGN_SKILL = "game-design-mentor"`、七路径 `GAME_DESIGN_REFERENCES`（与 Task 1 同名）、`game_design_files() -> dict[str, str]`，返回完整相对路径到 UTF-8 合成文本，共九文件；主说明不含参考链接，避免链接检查偶然掩盖资源合同遗漏。

沿用现有 subprocess 返回对象 `result`：完整正例断言 `self.assertEqual(result.returncode, 0, result.stdout + result.stderr)` 与 `self.assertIn("11 Skill(s)", result.stdout)`。遗漏模式令 `expected_missing` 为整项标识或当次相对资源路径；源包与精简包拒绝断言为：

```python
self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
self.assertIn(expected_missing, result.stderr)
```

构建遗漏模式在各自独立输出目录 `case_output: Path` 下额外断言 `self.assertFalse(list(case_output.glob("*.zip")))`。归档目录统一放在 Task 1 记录根：候选为 `packages/candidate/`，候选解压目录为 `packages/candidate-unpacked/`，最终精简包为 `packages/final/`；最终源码 ZIP 为 `exports/cxr-game-dev-1.8.0-source.zip`，导出根前缀为 `cxr-game-dev-1.8.0-source/`。源码和最终精简包分别解压到 `exports/source/`、`packages/final-unpacked/`，使用各自实际嵌套根验证。

- [x] 增量扩展合成包 setUp 写入九文件，将正例改名为 `test_complete_eleven_skill_bundle_is_accepted`，断言真实 CLI `returncode == 0` 且 stdout 含 `11 Skill(s)`；保留原二十八方法中其余覆盖。
- [x] 新增 `test_delivered_game_design_cannot_be_omitted` 和 `test_delivered_game_design_requires_each_declared_file`。分别移除整项，以及 SKILL.md、YAML 和七参考，每次重算清单并恢复输入；断言 CLI 非零且 stderr 定位标识/缺件路径。删除目录前核实绝对目标在自建临时包内，不触及源目录。
- [x] 新增发布方法 `test_game_design_resource_omissions_prevent_release`：从实际九文件逐项缺件构建，断言构建失败且不产生该次 ZIP；finally 恢复原始输入。保留当前 fixture 版本固定 1.7.0 的独立策略，不随生产版本批量替换断言。
- [x] 新增 `test_rehashed_release_cannot_omit_game_design_or_resources`：先解压一个有效包，为整项及九文件分别建立独立副本，删除后按实际剩余交付文件重算清单，再调用真实 `validate_release.py`，断言非零并定位缺件。各副本使用独立路径，不覆盖已存在 ZIP；删除目录前核实目标处于本次自建副本内。
- [x] 在修改生产合同前运行完整回归保存资源合同 RED。Expected：旧代码会接受整项、UI 元数据或无链接参考的若干遗漏；精简包存在对应的漏件验收失败。主说明缺失和实际 Markdown 链接已能拒绝的遗漏保留正确结果，不能谎称每种遗漏都曾 RED。
- [x] 只增量扩展 `REQUIRED_SKILL_FILES`，登记新项全部九文件；保持旧合同、清单覆盖与目录排除规则。重跑源包与发布测试至 GREEN：十一项正例通过，整项及九类文件遗漏即使重算哈希也拒绝，缺件构建不产出 ZIP。
- [x] 同步两份生产插件清单为 1.8.0、十一项介绍；保持身份、作者、图标、来源与其他 Skill。更新源码/精简包说明：明确设计或点名入口、默认深入理论、没有概念的引导、先问 GDD、用户选择验证时机、Unity 默认落地及证据边界；保留旧项介绍和可信历史记录。未安装/未运行的状态如实保留。
- [x] 运行系统新项格式检查、`python -B validate_bundle.py`、`python -B -m unittest discover -s tests -v` 和 `git diff --check`。Expected：十一项、73 个 Skill 文件；基线 39 方法加四个有意义的新方法为 43，若真实缺陷需额外测试则据实更新记录；旧 64/120 与新五输入冻结快照一致。
- [x] 在当前记录根下建立上述候选目录，用 `python -B build_release.py --output-dir <记录根>/packages/candidate --expected-version 1.8.0` 构建实际精简 ZIP，解压到约定的候选目录，用开发侧 `python -B validate_release.py --root <记录根>/packages/candidate-unpacked/cxr-game-dev-1.8.0` 独立核验。Expected：十一项、全部九文件与源字节一致，仅交付允许文件；不包含测试、设计、验证工具或 QA 记录。
- [x] 提交已验证源候选。Native 末尾做一次完整分支独立审阅，使用当时可用最有能力模型；提供真实分支基线到候选 HEAD、已批准设计/计划、五项 Review Focus、实际原始证据和已知限制。修复重要问题并验证受影响层级；不增加逐任务实现/审阅或把静态审阅当行为实测。
- [x] 将已完成进度与必要清单更新后提交最终源码，从干净最终 HEAD 通过 Git 导出源码 ZIP 并解压。实际复验导出文件字节、完整性和完整回归，再从该导出源构建最终 `cxr-game-dev-1.8.0.zip`，解压独立校验并核对全部插件文件。外部记录最终提交、ZIP SHA-256 与结果，避免为记录归档结果再改已归档清单。
- [x] 提交本地最终结果，工作树干净；交付源码 ZIP、精简安装 ZIP、源目录、验证记录和实际调用示例。说明已验证层级与剩余限制，不把源码行为测试写成新会话发现、已安装启用或真人试玩成功。

归档验收门禁：本清单随最终源码提交；Git 导出、导出源回归与最终精简包重建的实际结果保存在包外 `final-artifact-result.json` 和 Native ledger。Task 3 只在这些命令全部通过后记为完成，归档后不为回写结果修改源码清单。

## 自检与执行交接

设计第 1–4 节由 Task 1 的完整说明、参考和入口/教学协议落实；第 5 节由 Task 1 约定及 Task 2 的多轮、真实 GDD、模型和观察解释落实；第 6–7 节由 Task 3 的资源合同、保留核对、版本与两类实际归档落实；第 8 节的一手资料起点进入理论参考并按需核实。五项 Review Focus 均有对应实测，文件名、数量与工具接口一致。

用户已确认本计划；执行方式继续使用 Native。正在按 executing-plans 完成上述三项和必要验证，不在可逆实施细节处重复询问。

安装、来源更新、推送 main、创建 Release 不属于本轮源包实施。用户随后明确要求时，消费此处已验证的具体提交与精简包，核实当时官方客户端能力和现有配置后执行；不把此前版本的发布记录当本版本结果，也不为等待这类请求阻塞源包完成。
