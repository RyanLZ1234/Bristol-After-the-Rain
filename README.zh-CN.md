# 布里斯托 / 雨过长街

**College Green → Park Street → Wills 纪念楼 → Clifton Triangle 与布里斯托大学**

[English](README.md) · [T41q2 发布页](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/tag/v2-t41q2) · [离线构建](BUILD.md) · [场景检查](CHECKS.md) · [地理数据](DATA.md) · [署名与使用说明](NOTICE.md)

![从 Great George Street 路口沿 Park Street 向上看](gallery/park-street.jpg)

从 College Green 出发，沿雨后的 Park Street 走过铁桥，坡顶是 Wills 纪念楼。再往西可以走到 Queen’s Road 上的 Browns，转上 University Road 则能走到地理楼和旧讲堂。这里的街景、屋顶和远处山坡都在同一个可编辑的 Blender 场景里。

### 打开工程

**[下载 Blender 工程 · 1.31 GB](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/download/v2-t41q2/v2-t41q2.blend)** · [SHA-256 校验文件](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/download/v2-t41q2/SHA256SUMS.txt) · [对应源码](https://github.com/RyanLZ1234/Bristol-After-the-Rain/tree/v2-t41q2)

用 Blender 5.3.1 打开 `v2-t41q2.blend`。贴图、天空和字体已内嵌。初始视口采用实体着色，按 **Z → Rendered** 查看湿路面和石材，按 **F12** 从当前机位渲染。

- 按数字键盘 **0** 切换相机视角。第 **1–100** 帧是独立机位。第 **2** 帧看大教堂，第 **3** 帧看市政厅，第 **8** 帧看 Park Street，第 **11** 帧看 Wills。
- 第 **101–681** 帧是约 580 米的原有连续路线。自由行走前先退出相机视角，选择 **View → Navigation → Walk Navigation**。用 **W A S D** 移动，鼠标环视，**Q / E** 升降，滚轮调速。
- [旧版浏览器漫游](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/tag/v2-t39)保留了 T39 的主街。要看这次扩建的大学区，请打开 T41q2 的 Blender 工程。

| College Green | Wills 纪念楼 |
| --- | --- |
| ![雨后的车道和街角](gallery/college-green.jpg) | ![从路面仰望钟塔和大厅](gallery/wills.jpg) |

<details>
<summary>展开查看 Park Street 的 Masonic Hall、街区屋顶和 40A 通道</summary>

| 弧形门廊 | 铜绿屋顶与采光窗 |
| --- | --- |
| ![街角的 Masonic Hall](gallery/masonic-hall.jpg) | ![从桥上方看 Masonic Hall 屋顶](gallery/masonic-roof.jpg) |
| **俯看街道** | **Folk House 通道** |
| ![主街两侧的屋顶](gallery/roofs.jpg) | ![通往 Folk House 的有顶通道](gallery/folk-house.jpg) |

</details>

### 大学区与 Queen’s Road

从 University Road 看过去，地理楼和旧讲堂之间有一座门洞。沿街能看到不同的砖石砌法，从上方可以看清旧讲堂采光顶与相邻屋面的关系。往北继续上坡，就到 Royal Fort 入口。

| 地理楼与门洞 | 旧讲堂 |
| --- | --- |
| ![沿 University Road 上坡](gallery/university-road.jpg) | ![旧讲堂的山墙和尖拱](gallery/lecture-theatre.jpg) |
| **采光顶和相邻屋面** | **Royal Fort 入口** |
| ![旧讲堂屋顶俯视](gallery/university-roofs.jpg) | ![林荫和门房](gallery/royal-fort.jpg) |

![Queen’s Road 上的 Browns 台阶和拱廊](gallery/browns.jpg)

Browns 的前身是旧市博物馆与图书馆。这一版重点处理了坡道旁的露台、抬高的门廊、石柱柱头和相交的四坡屋面。从台阶走入拱廊，再回望路口，可以检查石材、栏杆和入口的前后关系。

| 门廊下方 | 从屋顶回看转角 |
| --- | --- |
| ![柱头与招牌](gallery/browns-porch.jpg) | ![相交屋面和街角露台](gallery/browns-roof.jpg) |

### 还原范围与局限

工程以 OpenStreetMap 的建筑与街道轮廓、英国环境署 LiDAR 高程为基础，用 Python 生成 Blender 场景。街道上增加了逐块铺装、边缘破损、石材风化、路缘和路面标线。主场景有 **19,950 个对象**，每份网格只计一次共 **35,807,686 面**。[检查记录](CHECKS.md)说明了验证范围，[构建说明](BUILD.md)提供了本地复现方法。

当前以室外为主。部分建筑背面、屋顶细节和外围街区仍有推定，室内只做了局部陈列。人物与车辆静止，店招和街道设施综合了不同时期的资料。

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Contains Environment Agency information © Environment Agency copyright and/or database right 2022, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Textures and sky by [Poly Haven](https://polyhaven.com/) under CC0. [Credits and reuse](NOTICE.md).
