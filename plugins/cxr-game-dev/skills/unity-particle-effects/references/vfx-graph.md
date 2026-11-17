# Unity Visual Effect Graph

## 选择前核实条件

查项目真实 Unity 和 VFX Graph 版本、活动渲染管线、目标设备及图形 API。按版本资料确认当前管线、GPU 计算和所用输出的支持情况。查看已有 Visual Effect 组件绑定的图、暴露属性、事件和可编辑入口。包已安装时仍要检查实际目标能否显示和运行。 [Unity 粒子工具对照](https://docs.unity.com/en-us/engine/6000.0/manual/visual-effects/particle-systems/choosing-your-particle-system)

适合大量粒子、复杂粒子行为或沿用已有图时，说明具体收益、兼容条件和制作代价。用户明确想用 Graph 却遇到条件不符时，可以继续做视觉方案，明确当前可以用的制作路线和它的取舍，让用户确认。换管线、添加依赖或重做资源属于另外明确的工程范围。

## 制作与修改

- 从实际图的生成、初始化、更新与输出过程定位要改的层。记录当前的暴露控制、事件名称和范围。现有实例调整优先使用已验证的实例属性或局部变体。决定改共享图前先找其他引用。
- 新图把少数需要经常调整的设计量暴露给使用者，核实默认值和用途。考虑图形和材质兼容、视图边界与裁剪、粒子容量、生成及停止方式。用户明确要求接入时，沿项目已有的组件和事件调用方式。
- 图的编辑能力需要实际支持此类资产，Unity 自动化能改 GameObject 或组件时可以先查证能否编辑已暴露属性。图编辑不可用时，给可行的局部设置方案或最少的编辑路径，说明实际做到哪一步。验证采用当前项目允许的可见图、组件和播放证据。

更换工具时重新核定可见节奏、控制入口、共享资源和使用环境。确认条件及方案后再按新路线操作。 [Unity Visual Effect 组件](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/VisualEffectComponent.html)
