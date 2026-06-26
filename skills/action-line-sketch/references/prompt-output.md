# 提示词输出 Prompt Output

把 action sheet 用于 AI image / video prompting 时，描述顺序建议如下：

1. 主体和一致性锁定 subject / continuity lock。
2. 帧顺序或动作节点 frame order / action beats。
3. 红色箭头代表的主动作 red-arrow primary motion。
4. 蓝色箭头代表的重心或辅助发力 blue-arrow support mechanics。
5. 机位和构图 camera angle / framing。
6. 负面约束 negative constraints。

## 英文紧凑提示词 Compact Prompt Pattern

```text
Use the action sheet as the motion reference. Preserve the pose order panel by panel. Follow the red arrows as the primary limb/body motion and the blue arrows as weight shift/support direction. Keep character identity, camera angle, and clothing consistent. Avoid extra limbs, broken joints, random camera movement, and skipped action beats.
```

## 中文提示词 Chinese Prompt Pattern

```text
以动作拆解图为运动参考，逐格保持姿态顺序；红色箭头代表主动作方向，蓝色箭头代表重心和辅助发力方向。保持人物身份、服装、机位一致，不要跳过动作节点，不要出现多余肢体、关节错位或随机镜头运动。
```
