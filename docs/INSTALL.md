# 安装说明

## Windows

下载 v1.0.0 的 Windows 中文运行包。发布页上的 `Source code` 是源码压缩包，不能直接启动游戏。

[fallout1-ce-chs-gbk.zip](https://github.com/freanocank/fallout1-ce-chs-localized/releases/download/v1.0.0/fallout1-ce-chs-gbk.zip)

步骤：

1. 解压 `fallout1-ce-chs-gbk.zip`
2. 从你拥有的原版《辐射1》中复制 `master.dat` 和 `critter.dat` 到解压目录
3. 运行 `fallout-ce.exe`

压缩包已经包含：

- 编译好的 Fallout CE 中文引擎
- 中文字体与 `fonts/chs/font.ini`
- 已部署的 GBK 汉化文本
- 基础配置文件

## macOS / Linux / Android / iOS

其他平台需要自行准备对应平台的中文引擎和游戏资源：

1. 从 [yurikaka/fallout1-ce-chs releases](https://github.com/yurikaka/fallout1-ce-chs/releases) 下载对应平台引擎
2. 按 [alexbatalov/fallout1-ce](https://github.com/alexbatalov/fallout1-ce) 的原版说明准备游戏资源
3. 从本仓库 release 包中提取 `DATA/TEXT/ENGLISH/` 和 `fonts/chs/`
4. 覆盖到对应平台的游戏目录
5. 确认 `fonts/chs/font.ini` 中 `encoding=GBK`

## 配置

主配置文件为 `fallout.cfg`。不同发行版本的文件名大小写可能不同，你可以修改：

- `master_dat`
- `critter_dat`
- `master_patches`
- `critter_patches`

音乐目录也可能不同，常见路径为：

- `data/sound/music/`
- `sound/music/`

窗口大小和全屏模式由 `f1_res.ini` 控制：

```ini
[MAIN]
SCR_WIDTH=1280
SCR_HEIGHT=720
WINDOWED=1
```

UTF-8 文本也可用于对照或编辑，但游戏运行推荐使用 GBK 文本。
