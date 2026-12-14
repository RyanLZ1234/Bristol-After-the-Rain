# 布里斯托 / 雨过长街

**College Green → Park Street → Wills Memorial Building**

[English](README.md) · [从源码重建](BUILD.md) · [地理数据](DATA.md) · [素材与许可](NOTICE.md)

![从 College Green 望向 Park Street](gallery/college-green.jpg)

从 College Green 的草坪出发，过桥后沿 Park Street 一路上坡。可以到 Masonic Hall 柱廊下看石材，也可以穿过 40A 的狭长过道，从院子里回望沿街的屋顶。图中的街区由 Blender 和 Python 生成，能在同一份工程里更换机位、修改几何和重新渲染。

## 先看哪一版

在仓库的 **Releases** 中找到 **v2-t39**。下载以下文件之一即可开始。

- **浏览器漫游**　解压 `Bristol-Walk-v2-t39.zip`，打开 `After-the-Rain.html`。桌面浏览器需启用硬件加速。鼠标拖动转头，W A S D 行走，G 切换飞行，Q 和 E 升降，C 选机位，M 开地图，R 看同版精细渲染。
- **Blender 工程**　用 Blender 5.3.1 打开 `v2-t39.blend`。贴图和字体已打包。时间轴 1–100 为独立机位，101–681 沿主街每米一个位置。退出相机视图后，在视图菜单选择导航、行走导航，即可自由转向。按 F12 渲染当前镜头。
- **本地重建**　下载仓库，解压后在根目录使用 `python rebuild.py`。首次构建完成后可运行 `python rebuild.py --reuse --views --walk` 生成预览和漫游。额外的漫游导出需要 Node.js。

| Masonic Hall 正门 | 铜绿屋面和后墙 |
| --- | --- |
| ![门廊](gallery/masonic-hall.jpg) | ![屋顶](gallery/masonic-roof.jpg) |
| **Wills 塔冠** | **40A 的通道** |
| ![塔冠](gallery/wills.jpg) | ![门廊和内院](gallery/folk-house.jpg) |

T39 全场储存约 514 万面，计入重复实例约 1,073 万面。主路线长约 580 米。此版按实拍调整绿地旁的出租车位、公交框和中心线，另有 [32–34 号机位的遮挡检查](CHECKS.md)。

这是持续制作中的城市外景。街道细节来自不同时期的资料，坡上标线、周边体块与后巷仍在迭代。人车为静态布景，建筑内部只做局部陈列。浏览器版采用简化网格与屏幕空间反射，桥下导航和室内碰撞未完整覆盖。

地理数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，适用 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。Contains Environment Agency information © Environment Agency copyright and/or database right 2022. [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)。纹理与天空来自 Poly Haven，适用 CC0。详情见[来源与使用说明](NOTICE.md)。
