# API Provider Configuration Examples

This document provides configuration examples for common LLM API providers.

## OpenAI

```json
{
  "api_base": "https://api.openai.com/v1",
  "api_key": "sk-...",
  "model": "gpt-4"
}
```

## Azure OpenAI

```json
{
  "api_base": "https://your-resource.openai.azure.com/openai/deployments/your-deployment",
  "api_key": "your-azure-key",
  "model": "gpt-4"
}
```

Note: For Azure, the URL format includes the deployment name.

## Anthropic Claude (via OpenAI-compatible proxy)

If using a proxy that converts Anthropic API to OpenAI format:

```json
{
  "api_base": "https://your-proxy.com/v1",
  "api_key": "sk-ant-...",
  "model": "claude-3-5-sonnet-20241022"
}
```

## Chinese LLM Providers

### DeepSeek

```json
{
  "api_base": "https://api.deepseek.com/v1",
  "api_key": "your-deepseek-key",
  "model": "deepseek-chat"
}
```

### Zhipu AI (ChatGLM)

```json
{
  "api_base": "https://open.bigmodel.cn/api/paas/v4",
  "api_key": "your-zhipu-key",
  "model": "glm-4"
}
```

### Moonshot AI (Kimi)

```json
{
  "api_base": "https://api.moonshot.cn/v1",
  "api_key": "your-moonshot-key",
  "model": "moonshot-v1-8k"
}

```

### Alibaba Cloud (Qwen)

```json
{
  "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
  "api_key": "your-dashscope-key",
  "model": "qwen-turbo"
}
```

### Baidu Wenxin

Via OpenAI-compatible endpoint:

```json
{
  "api_base": "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat",
  "api_key": "your-baidu-access-token",
  "model": "ernie-bot"
}
```

## Local/Self-hosted Models

### Ollama

```json
{
  "api_base": "http://localhost:11434/v1",
  "api_key": "ollama",
  "model": "llama2"
}
```

### LM Studio

```json
{
  "api_base": "http://localhost:1234/v1",
  "api_key": "lm-studio",
  "model": "local-model"
}
```

### vLLM

```json
{
  "api_base": "http://localhost:8000/v1",
  "api_key": "token-abc123",
  "model": "your-model-name"
}
```

## Environment Variables

Alternatively, set these environment variables instead of using a config file:

```bash
export LLM_API_BASE="https://api.openai.com/v1"
export LLM_API_KEY="your-api-key"
export LLM_MODEL="gpt-3.5-turbo"
```

Windows PowerShell:

```powershell
$env:LLM_API_BASE = "https://api.openai.com/v1"
$env:LLM_API_KEY = "your-api-key"
$env:LLM_MODEL = "gpt-3.5-turbo"
```

Windows CMD:

```cmd
set LLM_API_BASE=https://api.openai.com/v1
set LLM_API_KEY=your-api-key
set LLM_MODEL=gpt-3.5-turbo
```
