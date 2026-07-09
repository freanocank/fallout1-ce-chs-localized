# 构建说明

本仓库保留 Fallout CE 引擎源码和各平台工程文件。源码目录来自上游 fork，结构上尽量保持接近上游，方便后续同步修复。

## 目录

```text
src/           引擎源码
os/            平台工程文件
cmake/         CMake toolchain
third_party/   第三方依赖封装
```

## 本地构建

项目使用 CMake。不同平台依赖不同，建议优先参考现有 GitHub Actions：

- `.github/workflows/ci-build.yml`
- `.github/workflows/release.yml`

Linux 示例：

```bash
cmake -B build -D CMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build -j
```

Windows、macOS、iOS、Android 构建参数请参考对应 workflow。

## 上游同步

由于本仓库是 fork，建议避免移动 `src/`、`os/`、`third_party/` 等上游目录。大规模目录重排会增加后续合并上游修复的成本。
