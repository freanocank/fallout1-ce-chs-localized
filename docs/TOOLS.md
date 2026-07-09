# 工具说明

## 环境

```bash
pip install -r requirements.txt
```

## 仓库健康检查

```bash
python3 scripts/check_repo_health.py
```

检查内容：

- 基础文件是否存在
- README、脚本和配置文件行尾是否稳定
- Python 脚本是否能编译
- `localization/UTF-8` 是否可用 UTF-8 解码
- `localization/GBK` 是否可用 GBK 解码
- 工具脚本是否使用了会静默丢字符的编码处理

该检查不比较 GBK/UTF-8 汉化文本差异。

## converter.py

`localization_tools/converter.py` 用于将 UTF-8 文本转换为 GBK 文本。

当前策略是严格转换：

- UTF-8 读取失败则停止
- GBK 编码失败则停止
- 不使用 `ignore` 或 `replace` 静默丢弃字符

## translator.py

`localization_tools/translator.py` 是 AI 辅助翻译脚本。

运行前需要提供 API key：

```bash
export OPENAI_API_KEY="..."
python3 localization_tools/translator.py --source ENGLISH
```

运行产物会被 `.gitignore` 忽略：

- `translator_config.json`
- `unified_translation_progress.pkl`
- `fallout_translator.log`

不要把 API key 写入仓库文件。
