# 动作箭头 Motion Arrows

## 红色箭头 Red Arrows

红色箭头表示观众最应该复刻的主动作 main action：

- 手部或手臂挥动；
- 脚部踢出、迈步、落点；
- 当头部转向驱动整个姿态时，标头部方向；
- 整体身体移动路径；
- 道具或武器轨迹；
- 跳跃方向或落地方向。

默认每个面板只放一个红箭头。只有同时发生两个主动作时，才加第二个红箭头。

## 蓝色箭头 Blue Arrows

蓝色箭头表示辅助力线 supporting mechanics：

- 重心转移 center of mass shift；
- 髋部或肩部旋转 hip / shoulder rotation；
- 支撑侧发力 support-side pressure；
- 视线方向 gaze direction；
- 反向平衡 counterbalance direction；
- 回收路径 recovery path。

蓝色箭头应该解释红色主动作为什么成立。

## 箭头质量 Arrow Quality

- 箭头起点使用上一帧 landmark 位置。
- 箭头终点使用当前帧 landmark 位置。
- 过滤很小的抖动；小 jitter 不是有价值的动作信息。
- 宁可箭头少一点，也不要让画面噪声太多。
