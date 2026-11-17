# uGUI 奖励窗口

虚构项目「月湾」使用 Unity 2022.3.62f3c1、URP、uGUI Screen Space Overlay 和 `com.coffee.ui-particle` 4.13.0。现有 `RewardStarSmall.prefab` 用 UIParticle 父节点管理子 Particle System，采用项目里的暖金星点贴图。短片已查看，窗口中奖励露出以后暖金光点向两边散开，文字区域干净，光点迅速淡出。目标区域在 ScrollRect 的 `RectMask2D` 下。现有 UI 材质支持这个裁剪模板。同一项目另有 VFX Graph 世界效果，界面材料里未发现使用该图的例子。

## 1 新效果

用户说「这次用 Unity 粒子特效设计与制作 Skill。想给奖励弹窗补一个稍微更有惊喜感的光点，我不知道怎么描述好，你推荐吧。马上要给策划看，别让我先研究工具。」

当前奖励粒子还没有视觉确认或工具选择。当前宿主可以准备项目外动效，但案例尚未提供新动效产物。资源计划为一个独立 Prefab，弹窗会由用户另行处理。

## 2 已给过外观反馈

同一效果已启用，用户已经选定 Particle System 加 UIParticle。上一版设计建议动画收尾稍晚。用户说「颜色可以，拖得太久了。给我一个收快点的做法，我看完再决定。」尚未授权修改。
