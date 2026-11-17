# Unity 粒子特效设计与制作实施计划

执行方式为主代理实施，末尾一次独立完整分支审阅。需求见 [设计](../specs/2026-11-17-unity-particle-effects-design.md)。

基线为 `02b7f6281f8444c52273625f21a5787ead6533ec`，CXR Game Dev 1.10.0。工作分支为 `codex/unity-particle-effects`。记录既有 13 项、91 个 Skill 文件和 142 份夹具的路径及 SHA-256。开发台账、实际回答、预览与验证产物存放在包外。

## Task 1 冻结案例并建立行为对照

- [ ] 保存设计和本计划，冻结 `tests/fixtures/ParticleEffects/` 下的合成输入。
- [ ] 在五个独立上下文中实际运行案例，保留完整无候选说明的回答。逐份检查入口待定、拒绝、程序任务、设计确认、方案推荐、实际工程限制、已有资源、工具选择与展示声明。

以实际回答为证据记录缺口和合理判断。五组冻结案例作为 Task 2 的对应输入。

## Task 2 完成 Skill 和动效验证

- [ ] 添加 `unity-particle-effects` 主说明、中文显示配置和七个参考文件。显示名用「Unity 粒子特效设计与制作」，默认提示包含 `$unity-particle-effects`。
- [ ] 参考依次为 `effect-design-and-style.md`、`concept-previews.md`、`particle-system.md`、`vfx-graph.md`、`ui-particles.md`、`resources-and-production.md`、`delivery-and-validation.md`。主说明独立交代入口、确认、工具选择、预览和操作边界。
- [ ] 在五个独立新上下文中加载候选说明并用相同案例复验。阅读完整回答，修订发现的问题并复验相关情况。检查 UTF-8、LF、显示配置和本地引用。
- [ ] 制作真实可播放、可重播的项目外 Codex 动效示意，查看画面与交互，核对当前聊天右侧打开和聊天内展示的路径。同一预览的生成、播放和打开状态分别取证。

本阶段用合成案例核对 Unity 制作、独立播放和 UIParticle。Unity 成品实际画面是未验证项。

## Task 3 校验和发布包

- [ ] 先运行新加的四个 CLI 测试方法，观察合成的源包整项、逐文件缺失，以及实际候选的缺件构建和重算哈希后的安装包缺失。登记九项必需资源，验证新增回归通过。
- [ ] 同步两份插件版本至 1.11.0、源码及安装 README、交接和验证说明。基于已核对的文件变化更新完整性清单。
- [ ] 运行 `python -m unittest discover -s tests -v` 和 `python validate_bundle.py`。预期 55 个测试方法通过。构建、解压并用 `validate_release.py --root <解压包根目录>` 校验。核对 14 项、100 个 Skill 文件与源码逐字节一致，精简包只携带安装需要的文件。路线见 [发布说明](../../RELEASING.md)。
- [ ] 最后一轮完整分支审阅。重点复查误启用、方案确认前的操作、新效果的工具选择、UIParticle 的实际适用范围、共享资源和预览证据。按发现修复必要问题并复验。干净导出源码，重建并验证精简包，交付两个归档、哈希和包外记录。

Task 2 的九个路径作为 Task 3 合同、测试矩阵和安装包的共同输入。冻结的旧文件集合及哈希是最终完整性回归的基准。
