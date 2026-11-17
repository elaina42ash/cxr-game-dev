# Unity UI 粒子

## 确认当前界面怎么显示粒子

查看目标是否为 uGUI、UI Toolkit、自研界面或组合。查实际 Prefab、画布设置、素材引用、已接入的 UIParticle 包与版本。已有界面粒子时从同类模板确定缩放、遮罩、排序和播放归属。这一步也给每个新 UI 粒子提供可用的工具选项。

常见的 mob-sakai `com.coffee.ui-particle` 为 uGUI 中显示 Particle System 提供 UIParticle 组件。Particle System 控制生成、运动及寿命，UIParticle 将粒子带到 Canvas 的显示、排序和遮罩。项目已使用这条路线时先核实模板，推荐 Particle System 加 UIParticle。对于 VFX Graph 或 UI Toolkit，先找项目实际可用的显示接法与证据，再把它纳入候选。 [UIParticle 上游说明](https://github.com/mob-sakai/ParticleEffectForUGUI#-description)

## 在实际界面条件下做设计

- 确认 Canvas 的渲染方式、父子比例、参考分辨率和实际显示区域。采用与现有模板匹配的挂载、尺寸和位置模式。
- 依据项目采用的遮罩组件与版本，核对材质和 shader 是否支持对应裁剪。留意拖尾和额外材质是否走同一套规则。实际排序看 sibling 层级、嵌套 Canvas 和项目自有规则。
- 规划文字、图标和焦点周围的留白。用代表性尺寸看粒子与文字的前后关系、屏幕边界及目标区域。连续显示、暂停菜单和关闭重开有影响时确认适用的播放时间和重置策略。
- 依明确范围交付独立 UI Prefab 或更新指定效果。已有项目需要把粒子接入真实弹窗时，先定位其真实显示与移除入口，用现有组件生命周期处理粒子播放。

例如奖励列表位于 RectMask2D 内时，从已使用的 UIParticle 同类 Prefab 取缩放和裁剪方式，按需要复用已核实的 UI 材质和星点贴图。用一次短闪给奖励焦点，星点向两侧散开后淡出。检查单独效果及所在显示环境的边界，把语义与播放触发留在用户确认的接入范围内。
