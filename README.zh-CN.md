# ORIEL 42 · 可独立调节的包耳式耳机

[English](README.md) · [英文题面](TASK.md) · [评测答案](reference/SOLUTION.md) · [来源与授权](ORIGIN.md)

![耳罩叶片、中心铭牌与另一侧内衬](preview/03-iris.png)

这是一件可编辑的 Blender 产品静物。它可以用来检验答题者是否能在左右不对称的条件下调整佩戴姿态，同时保留滑轨、两轴转动和耳罩联动。产品为虚构设计。尺寸只用于几何练习，不代表真实人体适配、声学性能或制造公差。

## 试一次就能看懂

1. 完整解压。用 Blender 4.5 LTS 打开 **Oriel.blend**。保存和复验版本为 Windows ARM64 上的 Blender 4.5.18。保持自动执行脚本关闭。工程无外部贴图、字体、插件、联网或缓存依赖。
2. 默认相机展示整副耳机，F12 查看 Cycles 渲染。实体视图只提供编辑用近似颜色。其余相机在第 10 个集合里。
3. 在大纲视图中选中 **00  |  Fit controls**。到物体属性的自定义属性页，把 **L rail** 从 4 调到 5。左侧双轨、支架和耳罩将一起下降 2 毫米，固定导槽保持不动，右侧轴心仍在 Z = −8 毫米。将 L rail 恢复到 4。
4. 调整 **L toe** 观察整副左支架的水平转向，再调整 **L cant** 观察耳罩在支架内倾斜。右侧的三个属性可以单独调节。默认两侧的 rail、toe、cant 依次为 4、5、6。按佩戴者视角区分左右，左侧对应世界坐标 +X，正前方为 −Y。

## 模型结构

- 00 至 01 是六项控制、头梁、内垫和曲线缝线。每侧各有一个长度档位、一个水平转角、一个倾角。六个驱动均使用 Blender 原生简单表达式。
- 02 至 03 是带通孔的导槽、滑轨、刻度、转动座、弧形支架及轴销。04 至 05 是软耳垫、内网、发声单元示意、背板和釉色外壳。
- 06 至 07 是可编辑的 84 片弯叶格栅、铭牌文字、带 38 条防滑筋的接口和通气口细节。08 至 10 是无缝背景、灯光及五个相机。
- 保留倒角、加权法线、细分、阵列和原生父子关系。没有骨架、关键帧动画、模拟、几何节点或烘焙缓存。文本编辑器内仅有使用说明。

## 给评测方

只发放原件副本和 [TASK.md](TASK.md)。评测方保留 verify、reference 以及原件。目标是把左右各三个基准点调到题面给定的世界坐标。总计 18 个坐标分量，每个绝对误差均不得超过 0.07 毫米。答题者只能改六个整数属性，另存为 Fitted.blend。

在解压根目录运行以下命令。系统找不到 blender 时，替换成已安装程序的完整路径。验收脚本使用 Blender 内置 Python，另一个枚举工具只需 Python 3.11 标准库。

    blender --background --factory-startup --disable-autoexec Oriel.blend --python-exit-code 2 --python verify/inspect_fit.py -- source
    python -B verify/search_pose.py
    blender --background --factory-startup --disable-autoexec Fitted.blend --python-exit-code 2 --python verify/inspect_fit.py -- answer

第一条命令应退出 0，只出现一次 ORIEL PASS，且 check 为 source、sweep 为 14。第二条命令输出 UNIQUE，每侧检查 3,213 组整数。按[评测答案](reference/SOLUTION.md)另存后再运行第三条，要求退出 0，check 为 answer。将原件直接当作答卷应失败。改用 measure 可读当前几何位置。检查器会在内存中复位，且不会写回文件。检查外部答卷请使用独立离线环境和可信脚本，另看材质与外观是否保留。

[整机主视图](preview/01-portrait.png) · [另一侧悬挂](preview/02-suspension.png) · [格栅近景](preview/03-iris.png) · [滑轨与转座](preview/04-guide.png) · [耳垫与内网](preview/05-liner.png)

五张预览均由同一工程直接渲染，尺寸为 1600 × 1280。主图采样上限 16，其余为 12，开启降噪。工程保留 1920 × 1536、80 次采样上限的重渲染配置。文件完整性可用 [SHA256SUMS](SHA256SUMS) 核对。
