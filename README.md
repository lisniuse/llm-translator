# LLM Translator Skill - 使用指南

## 简介

这个技能让 Claude 可以使用任何 LLM API（OpenAI、国内大模型等）来翻译文本和文件。

## 功能特性

✅ **支持任意 OpenAI 兼容的 API**
- OpenAI、Azure OpenAI
- 国内大模型：DeepSeek、智谱 GLM、月之暗面 Kimi、通义千问、文心一言
- 本地模型：Ollama、LM Studio、vLLM

✅ **多种配置方式**
- 配置文件
- 环境变量
- 命令行参数

✅ **多种翻译场景**
- 简单文本翻译
- 单文件翻译
- 批量文件翻译
- 保留格式翻译（Markdown、HTML 等）

## 快速开始

### 1. 安装技能

将 `llm-translator.skill` 文件加载到 Claude Code 中。

### 2. 配置 API

三种方式任选其一：

#### 方式 1：配置文件（推荐）

创建 `translator-config.json`：

```json
{
  "api_base": "https://api.openai.com/v1",
  "api_key": "your-api-key-here",
  "model": "gpt-3.5-turbo"
}
```

#### 方式 2：环境变量

```bash
export LLM_API_BASE="https://api.openai.com/v1"
export LLM_API_KEY="your-api-key"
export LLM_MODEL="gpt-3.5-turbo"
```

#### 方式 3：直接提供给 Claude

在使用时直接告诉 Claude 你的 API 配置。

### 3. 使用示例

#### 示例 1：翻译简单文本

```
User: 翻译 "Hello World" 到中文
Claude: [调用技能执行翻译]
```

#### 示例 2：翻译文件并保留格式

```
User: 把这个 README.md 翻译成日语，保留 Markdown 格式
Claude: [调用技能，使用 --preserve-format 选项]
```

#### 示例 3：批量翻译文档

```
User: 把 ./docs 文件夹里所有 .md 文件翻译成英语
Claude: [调用 batch_translate.py 脚本]
```

## 使用场景

### 场景 1：开发者文档国际化

翻译技术文档、README、API 文档等，同时保留代码块、链接等格式。

```bash
python scripts/batch_translate.py ./docs ./docs_en -t "English" -e .md --config config.json
```

### 场景 2：字幕翻译

批量翻译字幕文件。

```bash
python scripts/batch_translate.py ./subs ./subs_zh -t "简体中文" -e .srt .vtt --config config.json
```

### 场景 3：内容本地化

翻译网站内容、博客文章等。

```bash
python scripts/translate.py -f article.html -t "Spanish" -o article_es.html --preserve-format --config config.json
```

## 国内 API 配置示例

### DeepSeek

```json
{
  "api_base": "https://api.deepseek.com/v1",
  "api_key": "your-deepseek-key",
  "model": "deepseek-chat"
}
```

### 智谱 AI (ChatGLM)

```json
{
  "api_base": "https://open.bigmodel.cn/api/paas/v4",
  "api_key": "your-zhipu-key",
  "model": "glm-4"
}
```

### 月之暗面 (Kimi)

```json
{
  "api_base": "https://api.moonshot.cn/v1",
  "api_key": "your-moonshot-key",
  "model": "moonshot-v1-8k"
}
```

### 通义千问

```json
{
  "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
  "api_key": "your-dashscope-key",
  "model": "qwen-turbo"
}
```

## 语言支持

支持任何语言互译，包括但不限于：

- 中文（简体/繁体）
- 英语
- 日语
- 韩语
- 西班牙语
- 法语
- 德语
- 俄语
- 阿拉伯语
- 等等...

指定语言时可以使用：
- 英文名称："English", "Japanese", "Chinese"
- 本地名称："简体中文", "日本語", "Español"

## 命令行工具

### translate.py - 单文本/文件翻译

```bash
# 翻译文本
python scripts/translate.py "Hello" -t "中文" --config config.json

# 翻译文件
python scripts/translate.py -f input.txt -t "Japanese" -o output.txt --config config.json

# 保留格式翻译
python scripts/translate.py -f doc.md -t "French" -o doc_fr.md --preserve-format --config config.json
```

### batch_translate.py - 批量翻译

```bash
# 翻译目录下所有文件
python scripts/batch_translate.py ./input ./output -t "English" --config config.json

# 只翻译特定扩展名的文件
python scripts/batch_translate.py ./docs ./docs_zh -t "简体中文" -e .md .txt --config config.json
```

## 注意事项

1. **API 费用**：使用 LLM API 会产生费用，建议先小批量测试
2. **模型选择**：
   - 批量翻译：使用便宜快速的模型（如 gpt-3.5-turbo、deepseek-chat）
   - 高质量翻译：使用更强大的模型（如 gpt-4、claude-3-5-sonnet）
3. **速率限制**：注意 API 的速率限制，批量翻译时可能需要添加延迟
4. **文件编码**：确保文件使用 UTF-8 编码

## 故障排查

### 问题：API 连接失败

检查：
- API endpoint URL 是否正确
- 网络连接是否正常
- 防火墙/代理设置

### 问题：认证失败（401/403）

检查：
- API key 是否正确
- API key 是否有效/未过期
- 是否有足够的配额

### 问题：编码错误

确保：
- 输入文件使用 UTF-8 编码
- 在 Windows 上可能需要设置 `PYTHONIOENCODING=utf-8`

## 技能文件结构

```
llm-translator/
├── SKILL.md                          # 技能主文档
├── scripts/
│   ├── translate.py                  # 核心翻译脚本
│   └── batch_translate.py            # 批量翻译脚本
├── references/
│   ├── api_providers.md              # API 配置示例
│   └── language_codes.md             # 语言参考
└── assets/
    └── config.template.json          # 配置模板
```

## 更多帮助

查看技能内的参考文档：
- `references/api_providers.md` - 详细的 API 配置示例
- `references/language_codes.md` - 完整的语言列表

或运行命令查看帮助：
```bash
python scripts/translate.py --help
python scripts/batch_translate.py --help
```
