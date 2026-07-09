# 发布说明

Release 包面向已拥有原版《辐射1》的用户。

## Windows 中文运行包

当前 release 包名：

```text
fallout1-ce-chs-gbk.zip
```

应包含：

- `fallout-ce.exe`
- 中文字体和 `fonts/chs/font.ini`
- 已部署的 GBK 汉化文本，目标路径为 `DATA/TEXT/ENGLISH/`
- 基础配置文件

不应包含：

- `master.dat`
- `critter.dat`
- 其他商业游戏数据文件
- API key、私有配置或个人信息

## 发布前检查

```bash
python3 scripts/check_repo_health.py
git status
```

如需推送或创建 release，还应先运行 secret 扫描，确认没有凭证、私有配置或商业游戏资源被提交。

## 文案建议

Release 描述中应明确：

- 用户必须拥有原版游戏
- 本包不包含商业游戏数据
- GBK 汉化资源来自网络公开流传资源，原作者信息缺失
- 原作者或权利人可联系维护者补充署名、修正来源或移除内容
