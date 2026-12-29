# 移植指南针方位算法时，源端先换设备轴再加常量偏角的两步照原样落实，不因平放时数值相同而合并

## 何时使用

界面与平台能力实现阶段，移植由重力/磁场读数、姿态四元数或旋转矩阵计算指南针朝向、方位角的代码时

## 适用情境

源端把二次映射过的屏幕旋转值或重映射后的坐标轴交给方位计算，同时给结果加常量偏角（如旋转值整体再转 90°、offset=-90），目标侧要自写这段三维姿态换算；设备平放时两步看似互相抵消。

## 例外与边界

- 源端不换设备轴、只对方位结果加偏角（如磁偏角修正），或只换轴不加偏角：照源端那一步即可

## 原因

换轴是设备坐标系里的换向，常量偏角是绕竖直轴的加减；两者只在部分姿态下数值相同：换的是屏幕平面内的两根设备轴时，屏幕朝上且这两轴至少一根保持水平（平放、只前后抬起或只左右侧倾且未过竖直）才相同，两轴同时倾斜或屏幕翻到朝下时不同。合并后所取的设备轴变了，手机抬起接近竖直时该轴的水平投影缩到零并翻向反面，朝向乱跳、反向。

## 做法

1. 先按源端换过的设备轴取水平方位，再加源端的偏角。例如源端取的是屏幕右侧轴的水平方位再减 90°时，不改写成直接取屏幕上边缘轴的方位。
2. 应用侧传给传感器库的旋转映射、offset、模式开关逐项实现并保留各自含义，库实现读不到时它们就是行为依据，不以“结果相同”删掉某一项。
3. 要化简两种写法时，代入非平放姿态验算：抬起 45°、竖直、越过竖直、侧倾、抬起与侧倾同时各一组读数，期望值按源端公式算（只单轴抬起或侧倾且未到竖直的组里两种写法读数相同，区分靠竖直、越过竖直和同时倾斜的组）；只用平放姿态的单测发现不了取错轴。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕安卓 SensorManager.getRotationMatrix 给出的 3×3 矩阵按行存放，三行依次是世界系的东、北、上在设备坐标里的分量，所以设备 X、Y、Z 轴在世界系（东、北、上）里的方向分别是三列：(R[0],R[3],R[6])、(R[1],R[4],R[7])、(R[2],R[5],R[8])；重力向量模小于标称值的 1/10，或地磁与重力叉积过小（接近自由落体、磁极附近）时返回 false、不改输出。
- 〔原因 / 做法第 1 步〕安卓 SensorManager.getOrientation 对 3×3 矩阵的结果：方位角 values[0]=atan2(R[1], R[4])，即设备 +Y 轴（自然方向下屏幕上边缘）水平投影相对磁北的角度，北 0、东 π/2，范围 -π..π；values[1]=asin(-R[7])，范围 -π/2..π/2；values[2]=atan2(-R[6], R[8])，范围 -π..π；单位都是弧度。
- 〔原因 / 做法第 3 步〕取设备 +X 轴水平方位角减 90° 与直接取 +Y 轴水平方位角：只在屏幕朝上且 X、Y 至少一根水平时相等（平放，或只绕其中一轴倾斜而未过竖直）；两轴同时倾斜时不等（抬起 30° 再绕自身纵轴侧倾 30° 约差 16°，各 45° 约差 35°）；单轴越过竖直、屏幕朝下时差 180°；某轴竖直时它的水平投影为零、方位角无意义。
- 〔做法第 1、2 步〕安卓 SensorManager.remapCoordinateSystem(inR, X, Y, outR) 的 X、Y 参数指明原设备 X、Y 轴落到新坐标系的哪根轴；常量 AXIS_X=1、AXIS_Y=2、AXIS_Z=3，负方向加 0x80。屏幕为 ROTATION_90 时当指南针用的文档写法是传 (AXIS_Y, AXIS_MINUS_X)，之后 getOrientation 的方位角取的是原设备 +X 轴（自然方向下屏幕右边缘）。
- 〔适用情境 / 做法第 2 步〕安卓 Display.getRotation() 的 ROTATION_0/90/180/270 是屏幕上绘制内容相对设备自然方向转过的角度，与机身物理转动方向相反（机身逆时针转 90° 时返回 ROTATION_90）；传感器坐标轴按屏幕自然方向定义，屏幕方向变化时不交换。
- 〔适用情境 / 做法第 2 步〕鸿蒙 display.getDefaultDisplaySync().rotation（import { display } from '@kit.ArkUI'）取 0/1/2/3，文档称屏幕顺时针旋转 0°/90°/180°/270°，0 为标准显示方向；文档和声明没写这个顺时针对应机身往哪边转。直板机上角度 90 对应 display.Orientation 的 LANDSCAPE，对应的窗口方向却是 LANDSCAPE_INVERTED；三折叠全展开态等设备上角度与方向的对应另有不同。
- 〔适用情境 / 做法第 2 步〕鸿蒙方向类传感器坐标系基于屏幕自然方向：手机竖直面对用户时 X 沿短边向右、Y 沿长边向上、Z 垂直屏幕指向用户；读数始终相对自然方向，当前屏幕方向变化时不交换，不同设备的自然方向可能不同。
- 〔做法第 1 步〕鸿蒙原始读数订阅（import { sensor } from '@kit.SensorServiceKit'，API 9）：sensor.on(sensor.SensorId.GRAVITY, (d: sensor.GravityResponse) => {}, { interval: 纳秒 }) 的 d.x/y/z 单位 m/s²；sensor.on(sensor.SensorId.MAGNETIC_FIELD, (d: sensor.MagneticFieldResponse) => {}) 的 d.x/y/z 单位 μT；interval 不传时 200000000ns；用 sensor.off 退订。重力、磁场、方向、旋转矢量传感器不在需申请权限的表里（加速度类要 ohos.permission.ACCELEROMETER）。接口文档没写重力读数的正负号约定。
- 〔做法第 1 步〕鸿蒙 sensor.getRotationMatrix(gravity: Array<number>, geomagnetic: Array<number>): Promise<sensor.RotationMatrixResponse>，结果含长度 9 的 rotation 与 inclination；另一个重载 sensor.getRotationMatrix(rotationVector: Array<number>): Promise<Array<number>> 给 3×3 矩阵；两者 API 9 起，只有 callback 与 Promise 两种异步形式。文档没写这 9 个元素的行列含义。
- 〔原因 / 做法第 1 步〕鸿蒙 sensor.getOrientation(rotationMatrix: Array<number>): Promise<Array<number>>（另有 callback 重载，API 9）异步返回绕 z、x、y 轴的旋转角，文档写单位是度；安卓 getOrientation 返回弧度。
- 〔做法第 2 步〕鸿蒙换轴接口 sensor.transformRotationMatrix(inRotationVector: Array<number>, coordinates: sensor.CoordinatesOptions): Promise<Array<number>>（API 9 起，替代已废弃的 transformCoordinateSystem）；CoordinatesOptions 是 { x: number; y: number }，声明只说是新坐标系中与原 X、Y 轴重合的轴，声明和文档没列取值常量，也没写负方向怎么编码（示例为 { x: 1, y: 3 }）。
- 〔做法第 2 步〕鸿蒙融合方向传感器 sensor.on(sensor.SensorId.ORIENTATION, …) 给 alpha（绕 Z，方位角，[0,360] 度）、beta（绕 X，[-180,180] 度）、gamma（绕 Y，[-90,90] 度），beta、gamma 的范围与安卓 getOrientation 的俯仰 ±90°、横滚 ±180° 不同；订阅参数里没有换轴项，文档没写 alpha 的正方向和参照的设备轴。传感器概述表写单位 rad，接口参考写度。
