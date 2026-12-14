# Fallout 1 中文本地化

[English](README.md) | 中文

本仓库是《辐射1》的中文本地化资源与维护工具集合，基于 [yurikaka/fallout1-ce-chs](https://github.com/yurikaka/fallout1-ce-chs) 的中文渲染引擎工作。

本仓库和 release 包不包含 `master.dat`、`critter.dat` 或其他商业游戏数据文件。你需要自行拥有原版《辐射1》。

## 下载

| 内容 | 下载 |
|------|------|
| Windows 中文运行包 v1.0.0，需自备原版游戏数据 | [fallout1-ce-chs-gbk.zip](https://github.com/freanocank/fallout1-ce-chs-localized/releases/download/v1.0.0/fallout1-ce-chs-gbk.zip) |

Windows 用户可以直接使用上方 release 包，并自行加入原版游戏数据。其他平台请参考 [安装说明](docs/INSTALL.md)。

## 快速开始

1. 下载并解压 `fallout1-ce-chs-gbk.zip`
2. 将原版游戏的 `master.dat` 和 `critter.dat` 复制到解压目录
3. 运行 `fallout-ce.exe`

压缩包内已经包含中文显示所需的引擎、字体配置和 GBK 汉化文本。

## 仓库结构

```text
localization/          汉化文本资源
localization_tools/    翻译与编码转换工具
scripts/               仓库健康检查和维护脚本
src/                   Fallout CE 引擎源码
os/                    Android、iOS、macOS、Windows 工程文件
third_party/           第三方依赖封装
docs/                  安装、构建、发布、版权和维护说明
```

## 文档

- [安装说明](docs/INSTALL.md)
- [汉化资源说明](docs/LOCALIZATION.md)
- [工具说明](docs/TOOLS.md)
- [构建说明](docs/BUILD.md)
- [发布说明](docs/RELEASE.md)
- [版权与来源说明](docs/LEGAL.md)

## 维护检查

```bash
pip install -r requirements.txt
python3 scripts/check_repo_health.py
```

该检查只覆盖仓库工程卫生、脚本语法和基础编码有效性，不比较 GBK/UTF-8 汉化文本差异。

## 汉化资源来源

GBK 汉化文本整理自网络公开流传资源。原始作者信息在流传过程中已经缺失，本项目不主张对原始译文拥有排他性权利。

如果你是相关翻译内容的原作者或权利人，欢迎通过项目主页当前开放的反馈渠道联系维护者，以便补充署名、修正来源说明、移除相关内容，或讨论更合适的授权和分发方式。

## License

- 引擎源码遵循 [Sustainable Use License](LICENSE.md)
- 《辐射1》及其商业游戏数据版权归 Interplay Productions / Bethesda Softworks 等权利方所有
- 本项目要求用户自行拥有原版游戏数据文件
