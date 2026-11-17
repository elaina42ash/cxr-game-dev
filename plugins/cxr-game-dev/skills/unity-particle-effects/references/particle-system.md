# Unity 内置 Particle System

## 以项目的粒子组件为依据

定位现有 Particle System 和 Renderer 的实际组件、Prefab 子层级、播放入口和绑定的材质。用相近效果判断设计可复用部分。常规新效果可用 Inspector 模块实现和调整，适合采用这条路线时写明理由并把选择交给用户。组件名称和脚本能力以项目版本为准。 [Unity 组件说明](https://docs.unity.com/en-us/engine/6000.0/manual/visual-effects/particle-systems/part-sys-usage)

| 表现目标 | 查看或调整的模块 |
| --- | --- |
| 一瞬冒出几颗光点 | Emission 的 Burst 与 Main 的初始寿命、大小、速度 |
| 方向明显且范围受控 | Shape、初始速度、运动模块和 Simulation Space |
| 逐渐变薄、变小、淡出 | Color over Lifetime、Size over Lifetime 与材质透明度 |
| 一圈软光、烟尘或纹理动画 | Renderer、贴图、混合方式和适用的 Texture Sheet Animation |
| 路径一闪而过或留短尾 | Trails 或单独的衰减层，查看尾部材质和关闭后的持续时间 |

用真实时长及实际尺寸解释推荐。一个不循环的扬尘示例可先做紧凑 Burst，贴地向两侧扩散，再随寿命快速淡出。从预期相机方向检查密度和高度，确认角色动作清晰可见。颜色、数量、持续时间与大小按方案和项目已有尺度设置。

## 播放与复用

短事件效果确定何时播放一次和何时清理。持续效果明确主动停止、停止发射与已有粒子退场的关系。有关联子发射器时，确认父节点的播放、停止、回收如何覆盖所有需要的子层。若项目使用对象池，在当前请求范围内对照已有重置约定、父级空间及下一次播放的初始状态。

核对目标相机和材质对位置、排序、混合、透明及比例的影响。高密度或大面积透明叠加时把视觉收益与关注的运行成本说清楚，实际性能结果需要对应测量。UI 场景按 [UI 粒子](ui-particles.md) 查 Canvas 接入。
