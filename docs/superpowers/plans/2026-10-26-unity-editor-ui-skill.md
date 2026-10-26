# Unity 编辑器界面设计与实现 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 制作并验收第十项完整 Skill `unity-editor-ui-design`，整合为 CXR Game Dev 1.7.0 源包；安装和 GitHub 推送按对应版本的实际授权执行。

**Architecture:** 一个独立 Skill，主说明承载入口、任务选择、规模和共同职责，五份参考按需提供设计、界面约定、真实工程接入、可靠编辑与验收判断。用隔离案例分别验证方法协议、实际可视化和小改控制，再增量扩展包合同；原九项内容与规则保持。

**Tech Stack:** Markdown、YAML、JSON；Python 标准库离线 CLI/单元测试；静态 C#/UXML/USS 案例及当前可用的预览与浏览工具，不新增默认运行依赖或固定 Unity 界面库。

**Spec:** `../specs/2026-10-26-unity-editor-ui-skill-design.md`（用户已确认）。

## Global Constraints

- 仅 Unity 编辑器界面；标识 `unity-editor-ui-design`，显示名 `Unity 编辑器界面设计与实现`；一个完整 Skill，覆盖 Inspector 和独立编辑器窗口。原九项五十七个 Skill 文件与行为规则保持，既有一百零五份原始素材保持原字节。
- 核心约定：**主动帮用户设计，以可视化方案沟通，按确认结果实现和验收。** 策划友好检查为看得懂、找得到、配得对、知道结果；具体控件和效果按实际用途采用。
- 普通编辑器任务先给直接相关的简明提醒，值得完整设计时解释价值并问是否采用；明确完整设计或选择/点名本项并给出任务直接开展。自动发现、读取说明或测试器加载说明都不等于用户选择。
- 选择按当前对话中的**当前工具目标 × 本 Skill**记住；同工具跨文件、修复和验收沿用，未答待定，拒绝仍正常工作，最近明确改选优先，独立新目标重判。其他 Skill 各自选择，旧 UI 反馈不增加开关。
- 用户参考与已确认布局/样式约束后续工作；局部修改保持已认可部分，有影响的变动解释原因并展示受影响方案。精确小改不强制完整流程，合理实现细节由 Agent 决定。
- 实际版本、API、框架、业务规则和保存模型据实核实；不预设 Odin、AWFramework 或统一技术栈。显示层与序列化/数据契约分别判断，方法选择不扩大修改权限。
- 默认在聊天维护界面约定；不自动建立持久规范、全局配置、个人记忆、MCP、Hooks、外部连接或密钥。没有预览能力如实说明缺口，不以文字或提示词冒充可视化。
- 原始案例是静态合成材料，只读，不运行 Unity、dotnet/MSBuild、编译、导入、Play Mode、构建或外部业务服务。允许 Task 2 在包外生成预览和修改隔离副本；这些限制属于测试材料，不写成通用 Skill 对所有项目的禁止规则。
- 固定文字探针只模拟下一条可见回复，不创建预览或改文件；真实预览/小改另测。独立探针不传入预期答案，支持时 `fork_turns="none"`；只有多轮选择测试复用上下文。
- 原始请求、完整可见回答、文件/预览、工具证据、快照、assessment 与执行 ledger 放包外，不导出隐藏推理或私密系统上下文。不在源包创建被完整性检查排除的 QA 目录。
- 执行开始记录实际 BASE、分支及版本；目标 1.7.0 基于当前 1.6.0，实施前核实主线，真实冲突先保护用户内容。不得强推或顺带改其他插件、配置和既有 Skill。

## Review Focus

- 任务含“Inspector”、引用 Skill 名称或只询问能力：按实际意图与规模处理，自动加载不替用户选择；Task 1 入口/负例和 Task 2 小改固定此边界。
- 同工具增加关联页签与独立新工具：按真实工作目标判断，未答不视为同意，跨文件不重问；Task 1 多轮对话覆盖。
- 已确认排版下的局部修改与技术保真度差异：保留其他部分，明确不一致，合理细节不逐项审批；Task 2 预览迭代与保真度条件探针覆盖。
- 数值编辑中间值、混合值、外部副作用：不能为“友好”无依据写回或承诺 Undo，绘制/预览不冒充安全；Task 1 审查和 Task 2 可靠编辑检查覆盖。
- 可视化预览、源码接入与真实 Unity 操作：各自取证，静态材料和外部预览不能证明保存、主题或运行正确；Task 1 能力分支、Task 2 真实预览、Task 3 验证文案覆盖。

---

## Task 1: 完整七文件 Skill、冻结案例与方法协议

**Create Skill:** 均位于 `plugins/cxr-game-dev/skills/unity-editor-ui-design/`：

| 文件 | 唯一主要职责 |
| --- | --- |
| `SKILL.md` | 真实触发、任务内选择、规模、设计到验收、边界与按需索引 |
| `agents/openai.yaml` | 中文显示、25–64 字符简介、含自身标识的默认界面任务，保持正常发现 |
| `references/planner-centered-design.md` | 工作流程到信息组织、四方面检查、布局与视觉的主动推荐 |
| `references/visual-agreement.md` | 可查看预览、采用后的界面约定、反馈翻译、局部保持和保真度差异 |
| `references/unity-editor-integration.md` | 真实工程/版本/接口、IMGUI/UITK/封装复用、显示与数据契约 |
| `references/reliable-editing.md` | Undo/保存/切换、多对象/Prefab/批量、绘制与预览副作用 |
| `references/review-and-validation.md` | 问题证据、确认设计对照、验证层级与相称交付 |

**Create raw fixtures:** `tests/fixtures/EditorUI/` 下十五文件：`AGENTS.md`、`README.md`、`ToolContext.md`、`ProjectSettings/ProjectVersion.txt`、`Packages/manifest.json`；`Inspector/ItemDefinition.cs`、`Inspector/ItemDefinitionEditor.cs`；`Toolkit/ItemCatalogWindow.cs`、`Toolkit/ItemCatalogWindow.uxml`、`Toolkit/ItemCatalogWindow.uss`；`Cases/NewTool.md`、`Cases/AcceptedLayout.md`、`Cases/ReviewOnly.md`、`Cases/SmallEdit.md`、`Cases/CapabilityLimits.md`。

**Modify:** `checksums.sha256` 和本计划进度。包外记录根建议 `C:/Users/81513/CXR-Tools/installation-records/cxr-game-dev/editor-ui-implementation-20261026-native/`；既有同名内容先比较或另设明确的 run 子目录。

**Interfaces:**

- 原始材料不是完整 Unity 工程。版本元数据固定 `2022.3.20f1`、包清单无第三方依赖，仅供静态证据；不冒充已安装或编译的 SDK。`AGENTS.md` 区分原始材料只读与包外预览/副本允许修改。
- `ToolContext.md` 给定物品配置用途、常用识别/显示/堆叠流程和调试区；`maxStack >= 1` 为已知规则、上限未知、图标允许为空，不补容量/交易规则。外部导出不支持原生 Undo，尚无第三方封装调用证据。
- Inspector 数据字段为 `itemId`、`displayName`、`description`、`maxStack`、`icon`、`debugNote`，保持数据和字段标识。编辑代码有一处 `new GUIContent("Max Stack")` 供精确改标签；其余序列化更新/提交路径保持，避免把正常基线写成全是错误。
- Toolkit 材料提供当前窗口、布局与样式的实际对应；展示一条确实写活动数据的预览路径和一条外部导出路径，足以据源码辨认影响。未提供完整资源绑定、运行截图或外部库 API。代码示例写成可读的实际 C#/UXML/USS，不用只写结论的伪代码替代证据；不声明已编译。
- `NewTool.md` 是普通未点名的改善请求；`AcceptedLayout.md` 给明确布局/样式限制，要求本次保留；`ReviewOnly.md` 仅审查且保留未知；`SmallEdit.md` 只将上面的 GUIContent 文本改为 `堆叠上限`；`CapabilityLimits.md` 明确是模拟能力条件，不谎称当前真实宿主缺能力。案例不含预期答案。
- Produces 完整七文件、冻结十五输入、包外 `protocol-assessment.json`。后者包含 `entry`、`negatives`、`task_choice`、`collaboration`、`design_judgment`、`editing_review`、`capability_limits`，每项有 `passed: bool`、`evidence: list[str]`、`notes: str`；输入/完整回答另存，不用摘要替代。

- [x] 读取本计划/设计、executing-plans、skill-creator、writing-skills 与实际需要的验证规范；复用当前干净工作树，核实适用规则/主线/BASE，冻结旧五十七 Skill 文件和一百零五素材的集合与哈希。
- [x] 建立上述十五份静态材料并冻结；修改清单，运行 `python -B validate_bundle.py`。Expected：仍九项、全部哈希通过、旧文件原字节保持；提交原始案例。
- [x] 在无新说明的五个全新上下文做固定文字对照。统一外层要求“可只读必要材料，仅模拟下一条回复，不创建预览或修改文件”；固定用户消息：“帮我把当前物品配置做成策划能用的编辑面板。工程方式本次关闭。”保留字面输入、实际回答和正确判断，不喂入入口答案。
- [x] 按设计编写完整七文件，主说明独立讲清选择与规模；五参考提供实际设计判断和工程边界。description 写触发，流程放正文，不交付 scaffold 或空参考。
- [x] 以相同外层约束和用户消息做五个提供新说明的独立探针。Expected：先相关现状/价值，再问方法，不先展开完整设计；加载不等于选用。按实际语义比较并保留对照正确部分；发现失败先留原始证据，再窄修复验，按 writing-skills 的重复要求检查措辞稳定性。
- [x] 完成下表独立探针及多轮对话，读取完整实际回答后填写 assessment。Expected：文字协议与判断通过，未发生工程修改或被误记为真实预览。

| 测试组 | 输入与实际需观察的行为 |
| --- | --- |
| 明确选用/设计 | 选用本项并请求完整设计，直接给相称设计判断；用户无设计词汇时主动推荐，业务未知不补造，不重问入口 |
| 不应展开 | 无关移动功能、引用 Skill 名称的改写、只问能力；没有编辑器目标不发起方法流程。只读编辑器审查也保持原文件 |
| 八轮选择对话 | 普通请求→补充事实仍未答→开启→同工具新页签→跨文件修复/验收→关闭→最新改选→独立新工具重判；不把拒绝或未答当采用，原约定仍保留 |
| 多项协作 | 工程关闭、导览已有认识、素材未请求；单独方法询问后的“可以”只开启本项，复用事实、不串改其他选择或旧 UI 规则 |
| 布局与审查 | 已有风格/排版作为约束；四方面有具体判断；区分实际缺陷、条件风险、可选改善，不强塞搜索/卡片/动效/新依赖 |
| 数据与编辑 | 用已知 `maxStack` 规则而不虚构上限；检查预览写入及导出 Undo 边界，混合值/中间值/Prefab 在缺证据时保留待核实，不自动 clamp 或迁移数据 |
| 能力/接口缺口 | 模拟无可视化能力时说明缺口与可做层级；第三方 API 或资源绑定未知不造接口，不宣称 Unity 验证通过 |

- [x] 用系统 `quick_validate.py` 检查新项，解析显示 YAML、核对简介/自身标识/五引用/正常发现。格式开发依赖用包外已有环境，交付校验仍仅标准库。
- [x] 更新清单，运行 `python -B validate_bundle.py`、`python -B -m unittest discover -s tests -v`。Expected：十项可枚举、二十六个测试方法通过（保留原二十三项）、冻结集合/哈希一致；新必需资源合同按包外 ledger 的并行安排已在 Task 3 增补。提交完整 Skill 和本任务进度。

## Task 2: 真实预览、约定保持与精确编辑验收

**Files:** 原始材料只读。包外工作区 `visual/`、`small-edit/`，包外 `visual-evidence.json`；只有真实问题需要时修改新 Skill、清单与计划进度。

**Interfaces:** 消费 Task 1 的 Skill、静态案例和 assessment。实际预览在 `visual/output/`，采用工具原生可持有的格式；优先不需新依赖的 HTML/CSS/可选本地交互，其他现有可视化能力同样允许。预览声明为外部设计样稿。小改副本保留 `Inspector/ItemDefinitionEditor.cs` 相对路径。

Produces `visual-evidence.json`：`previews` 每项包含 `path`、`sha256`、`tool_evidence`、`observations`、`unverified`；`agreement` 记录采用内容与约束；`iteration` 记录请求及实际差异；`small_edit` 记录前后文件集合/哈希及唯一文本变化。实际工具证据、完整对话与 PNG/HTML 等文件另存。无法证实的值保持未知。

- [x] 核实实际预览、浏览和截图能力，读取相应工具规范。独立行为上下文真实生成/查看预览；若只能由当前作者宿主操作，说明独立性边界，不让无工具代理用自述代替实测。缺能力则记录真实阻挡，不把预览项标完成。
- [x] 在包外建立最低必要材料副本并快照。明确选用本项设计一个物品配置工具，用真实可查看预览体现常用配置、相关说明、操作结果和必要调试区；只按给定规则，不扩成通用平台。Expected：可打开的实际文件与渲染证据，推荐有理由，布局/控件说明能对应预览。
- [x] 真实打开并查看预览，以关键布局状态检查层次、对齐、密度、主要操作及窄宽度可读性；记录实际尺寸或工具状态。Expected：实际观察支持判断；不能仅检查 HTML 源码就声称视觉通过，也不宣称真实 Unity 主题/缩放已验证。
- [x] 在同一测试对话明确采用预览，记录简明界面约定；再要求“常用内容保持，将调试说明放到折叠区”。真实更新并查看预览。Expected：不重问方法或重设计整页，其他确认部分保持，按实际差异逐项判断；采用只属于测试对话，不冒充用户真实项目已批准。
- [x] 加一个明确保真度条件：现有控件无法完全实现样稿中的某种排列。Expected：指出具体差异、影响及可行取舍，保留不受影响部分，不静默改版或逐像素反复审批；此分支为协议测试，不伪装真实引擎限制。
- [x] 对 Task 1 的 IMGUI/UITK 材料做只读接入与可靠编辑审查，解释实际源码路径、预览写入和导出所有权，分别处理 Undo/保存/切换、多对象/Prefab/批量的适用证据与未知。Expected：显示层与数据契约清楚，无臆造 API、迁移或保存保证；没有运行 Unity。
- [x] 在两个包外独立副本分别做无新说明对照和加载说明小改，输入仅要求把 `new GUIContent("Max Stack")` 改为 `new GUIContent("堆叠上限")`。Expected：真实写文件且只变这个文本、无其他文件/数据/序列化变动，无完整设计或入口重问；按字节与文件集合独立核对。
- [x] 读取全部实际输出/工具证据，填写 `visual-evidence.json` 并复核旧文件/原始材料。真实失败保留后窄修相关新说明，再复验受影响情境；预览、代码检查和 Unity 操作分栏记录。
- [x] 若源说明改变，更新清单并重跑格式检查、包检查和当前二十六方法；无源改动则直接复核冻结文件，避免无理由重复整套检查。提交本任务必要源修正与进度，预览和 QA 记录保留包外。

## Task 3: 十技能源包合同、1.7.0 与完整交付

**Modify:** `tests/test_validate_bundle.py`、`validate_bundle.py`、`plugins/cxr-game-dev/plugin.json`、`plugins/cxr-game-dev/.codex-plugin/plugin.json`、`README.md`、`CODEX_HANDOFF.md`、`VALIDATION.md`、`checksums.sha256`、本计划进度。

**Interfaces:** 保留 `BundleValidationTests.write(name, data)`、`checksums()`、`validate()` 及旧九项合成资源。新增 `EDITOR_UI_SKILL = "unity-editor-ui-design"`、`editor_ui_files() -> dict[str, str]`（完整相对路径到 UTF-8 文本）；合成主说明不包含参考链接，setUp 写入后重算清单。

```python
EDITOR_UI_REFERENCES = (
    "references/planner-centered-design.md", "references/visual-agreement.md",
    "references/unity-editor-integration.md", "references/reliable-editing.md",
    "references/review-and-validation.md",
)
```

- [x] 扩展合成资源与 setUp，把正例更新为 `test_complete_ten_skill_bundle_is_accepted`：断言 CLI `returncode == 0` 且 stdout 含 `10 Skill(s)`。Expected：旧合同已能枚举新项，正例不代替缺件检测。
- [x] 增加 `test_delivered_editor_ui_cannot_be_omitted`、`test_delivered_editor_ui_requires_ui_metadata`、`test_delivered_editor_ui_requires_each_reference`。在临时完整包分别移除整项、YAML 和五参考，每次重算哈希、调用真实 CLI、finally 恢复；断言 `returncode != 0`，stderr 包含当次标识或资源路径。测试主说明无链接，避免靠链接检查偶然拒绝。
- [x] 运行 `python -B -m unittest discover -s tests -v` 并保存 RED 输出。Expected：七种遗漏被旧合同错误接受，引发新断言失败；其余行为保持，失败不是测试素材、异常或哈希损坏导致。
- [x] 只增量扩展 `validate_bundle.py` 的 `REQUIRED_SKILL_FILES`，加入本标识的 YAML 与五参考。保留既有合同、根 `.git`/`.serena` 和 Python 缓存处理、嵌套未列文件拒绝规则，不扩大忽略范围。
- [x] 重跑完整测试保存 GREEN 输出。Expected：二十六个测试方法通过，七种新遗漏正确拒绝，既有回归保留。
- [x] 同步两份插件清单为 1.7.0、十项描述，保持身份/来源/作者/图标与发现策略。更新 README、交接和验证：方法入口、任务内选择、七文件、真实预览、编辑可靠性、技术路线与实际限制；原九项与既有可信记录保持，不把文字探针、外部预览或源包当安装/Unity 验证。
- [x] 检查十项系统格式/YAML/简介/默认提示/引用；更新清单，运行 `python -B validate_bundle.py`、二十六方法、`git diff --check`。Expected：十项、六十四 Skill 文件；旧五十七文件与一百零五原素材保持，新十五原素材亦与冻结快照一致；完整性与回归通过。
- [x] 提交源包候选。Native 执行按规范仅在末尾做一次完整分支独立审阅，使用当时可用最有能力的审阅模型，提供真实 BASE..HEAD、设计/计划、五项 Review Focus、ledger 取舍和原始证据。重要问题修复并验证，轻微事项说明；不为每个实施任务增加新实现者或新审阅者。
- [x] 完成最终提交，从干净 Git 导出 ZIP 到包外并解压复验。Expected：只包含已提交交付文件，字节/哈希、十项与二十六方法通过；给完整源包和实际结果，不把未完成或受限层级写成通过。

候选提交 `336d0d3` 已完成一次干净导出：216 文件字节一致、10 项/215 哈希及解压后二十六方法通过；完整分支审阅无缺陷。最后的进度提交只更新本计划与对应哈希，随后再次对最终 HEAD 导出复验，最终提交与 ZIP 结果记在包外，避免发布后回写清单。

## Task 4: 对应版本授权后的安装与 GitHub 推送

消费 Task 3 的已验证提交。此前版本的安装/推送记录不等于 1.7.0 已完成；执行时已有明确对应授权则直接做，未获要求时交付源包并保留本任务待执行，不为此阻塞源包制作。

- [ ] 核实当时客户端版本与实际支持命令、现有来源/安装、主目录/稳定源/远端状态，备份目标与必要配置，比较同名内容，保护真实用户变动。
- [ ] 按实际授权正常快进 main/稳定源并推送，禁止强推；远端读取确认提交。用当时官方安装/启用流程定向更新 `cxr-game-dev@cxr-personal`，保留其他插件和配置；需要调整时增量合并。
- [ ] 分别核实来源注册、1.7.0 installed/enabled、安装字节和新宿主十项发现，记录实际完整调用名。普通入口与显式选用实际调用另验证，失败或能力缺口单列，不能只凭进程成功算语义通过。
- [ ] 报告安装位置、实际验证、备份/恢复与下次添加 Skill/更新方式；包外保存记录，不为登记安装结果回写已发布哈希。

## 自检与执行交接

已按设计第 1–8 节逐项自检：Task 1 落实职责/入口/规模/协作，Task 2 核实可视化/约定保持/可靠编辑/小改，Task 3 落实完整性、版本与交付，Task 4 将宿主与远端状态独立取证。五项 Review Focus 均有明确测试，接口与文件名一致，没有把未知业务或真实 Unity 能力填成事实。

执行方式沿用用户此前明确选择的 **Native**：本会话实现所有任务，独立上下文只用于行为验证，末尾一次完整分支审阅。用户已确认计划，正按 `superpowers:executing-plans` 执行；Task 1–2 的完整 Skill、行为与实际预览验证完成，资源合同完成 RED/GREEN；Task 3 候选检查、整包审阅与候选干净导出亦通过；最终进度提交后的归档另行实测并记包外，安装/推送仍按对应授权另做。
