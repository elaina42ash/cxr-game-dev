# Unity 游戏美术方向与视觉规划实施计划

> For agentic workers: REQUIRED SUB-SKILL: Use superpowers:executing-plans. Native 已由用户明确选择。主代理实施所有任务；测试上下文只处理原始测试任务，不代写产品。末尾一次独立完整分支审阅。

**Goal:** 交付完整、可验证的 unity-art-direction，帮助缺少美术经验的 Unity 程序员通过教学和真实概念预览形成前期视觉规划。
**Architecture:** 独立完整 Skill；主说明、显示配置和七份按需参考；沿用现有插件、源码/精简发布合同。
**Tech Stack:** Markdown、YAML、Python标准库；格式验证复用包外PyYAML；图像使用宿主实际内建能力。
**Spec:** ../specs/2026-10-29-unity-art-direction-design.md

## Global Constraints

- 产品版本1.9.0，来源身份 cxr-game-dev@cxr-personal，中文显示“Unity 游戏美术方向与视觉规划”。
- 保留旧73个Skill文件和125份夹具集合/字节；不修改旧Skill入口，不新增运行依赖、MCP、Hooks或完整性排除项。
- 范围仅前期规划，支持Unity 2D/3D/混合；入口、默认深入教学、关键预览和文档选择严格依Spec。
- 新文件UTF-8 LF。所有QA、台账、原始对话和临时产物在包外；仅合成原始材料进入新fixture目录。
- 不运行Unity、dotnet/MSBuild、编译或游戏工程；不执行安装、Main推送、标签或Release发布。
- 使用现有隔离工作树和codex/unity-art-direction；开始BASE为852d1ac24d6ab7a661de13bee77bbc3a14afb031。
- Native 台账使用包外等价协议，逐任务记录brief、BASE、命令、exit、commit、裁定；必要证据归档后只清理本计划scratch。

## Review Focus

- 阶段1/2：普通前期规划只提议，未选择时不深入或生成；明确美术任务直接进入。
- 阶段2：已有风格与冲突参考的实际查看、主基准和用户确认保持。
- 阶段2：指南选择待定与已授权预览分离。
- 阶段2：模糊反馈、局部改选保持其他已确认约束。
- 阶段2：能力缺失不冒充生成、可编辑资产或真实Unity表现。

## Task 1: 完成Skill与对照验证

**Files:** 新建 plugins/cxr-game-dev/skills/unity-art-direction/ 下9文件；新增 tests/fixtures/ArtDirection；文档为本计划和Spec。仅将tests/test_release.py的真实安装包Skill数量期望提前改为12，以保持阶段门为绿；资源合同仍在Task3。
**Interfaces:** 消费冻结原始材料和旧文件哈希。产出九文件及其哈希、对照与guided评估、实际格式检查；供Task2加载、Task3登记资源。

- [x] 核实隔离/版本/干净状态，建立包外台账和日志，运行原43项suite和源验证；Expected: 43通过、11项239哈希通过。
- [x] 保存已确认设计与本计划；准备只读合成2D、已有风格3D、混合/冲突参考，真实生成/查看参考图片，冻结新原始材料。
- [x] 同一代表性请求5个独立无新说明上下文，保存可见输入/回答并人工评价；已有分析能力照常记录，不捏造失败。
- [x] 先把真实发布测试的数量期望改12，运行test_release；Expected: 仅数量断言因现有11项失败。
- [x] 写SKILL.md、agents/openai.yaml和references下direction-and-references.md、visual-language.md、domain-planning.md、concept-previews.md、theory-and-teaching.md、production-feasibility.md、planning-documentation.md。
- [x] 显示配置25–64字符简介、default_prompt包含$unity-art-direction；保持默认隐式发现，主说明控制采用选择。按需参考、自包含、完整正式内容，无占位。
- [x] 同一请求5个新guided上下文，逐份阅读；围绕观察到的问题修订并复验，保留真实差异证据。
- [x] quick_validate、真实YAML解析、链接/字符/UTF8LF检查；更新源哈希；运行完整suite和validate_bundle。Expected: 43通过，源结构/全部哈希通过，旧73/125不变。
- [x] 提交并记录Task1 BASE/HEAD、测试命令结果及裁定。

## Task 2: 实际预览与连续规划

**Files:** 产品仅按真实失败最小修改；所有对话、图片、明确请求的指南在包外。
**Interfaces:** 加载Task1九文件与冻结原始案例；产出真实预览、连续选择、文档/局部差异和人工评估证据，供最终验收与review。

- [x] 独立协议上下文验证明确进入、候选先问、未答、拒绝、改选、承接与独立新目标；普通代码、单张素材、局部评价和能力询问保持范围。
- [x] 连续场景实际查看参考，主动推荐方向，调用真实内建图像能力制作并查看预览，再处理模糊反馈、局部修改和用户选择。Expected: 有真实文件与查看证据，已选约束保持，概念身份清楚。
- [x] 连续文档场景分别记录未选择、拒绝、明确保存与更新；指南目录未选时无新指南，但图像目录允许已有入口选择授权的预览。Expected: 真实读取产物、变化范围正确。
- [x] 分别检验已有风格3D、混合/冲突参考，以及工具缺失/参考不可访问/生成失败的条件案例；明确模拟条件，不把它们写成真实宿主故障。
- [x] 人工读取全部可见回答与实际图片/文档，解释术语教学、视觉依据、规划完整性和协议遵循。Expected: 未观测/未执行均不冒充通过。
- [x] 如有产品修订，针对失败重验并运行完整suite；更新哈希和相关验证记录。提交并记录Task2完成证据。

## Task 3: 十二项资源合同与发布交付

**Files:** 增量修改validate_bundle.py、tests/test_validate_bundle.py、tests/test_release.py；双清单、源码/安装README、CODEX_HANDOFF.md、VALIDATION.md、checksums.sha256。
**Interfaces:** 消费九文件资源集合与Task1/2证据。产出47项回归、1.9.0完整源码、精简包和最终review证据。

- [x] 新增art_direction_files() -> dict[str,str]合成资源helper，主说明不含本地引用；新增整项和逐件遗漏两方法。为release增加缺件构建、重算哈希后的整项/逐件遗漏两方法。
- [x] 注册新资源前先运行，Expected: 观察到旧合同错误接受造成的断言失败；原已拒绝的主说明/链接遗漏不谎称RED。
- [x] 仅增量登记9个必需资源并同步12项fixture/count。Expected: 47测试方法全部通过，缺件构建不生成ZIP，重算哈希不能隐藏遗漏；release fixture版本仍独立固定1.7.0。
- [x] 生产双清单更新1.9.0和介绍，更新README、release/README、交接、验证，保留旧历史范围；更新源哈希。Expected: 身份/来源/图标/排除项不变，12项82个Skill文件齐全。
- [x] python -m unittest discover -s tests -v；python validate_bundle.py；python build_release.py --output-dir <包外新目录>；解压并运行validate_release.py --root <实际目录>。Expected: 全通过，安装包不含QA/开发资料，插件每字节与源码一致。
- [x] 提交候选，打包BASE..HEAD审阅材料、Spec、Plan、Review Focus及台账裁定。只派一次最强可用模型独立完整review；重要问题一轮TDD修复+全suite，Minor记录不混作裁定。
> 以下两项在源码封存后执行，实际完成状态、最终归档哈希与清理记录写入包外 RESULTS.md 和 Native 台账，不回写已封存源码。

- [ ] 干净源码导出、源码复验、最终精简包复建与解压复验，记录ZIP SHA256与实际文件集合；旧73/125和冻结新fixture保持。
- [ ] 保存完整结果、裁定和Minor；归档台账后只清理本计划scratch。交付源码/精简包/使用示例，安装与推送另按请求执行。
