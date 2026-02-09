#!/usr/bin/env python3
"""
Core translation script using LLM API
Supports any OpenAI-compatible API endpoint
"""

import json
import sys
import os
from typing import Optional
import requests


def load_config(config_path: Optional[str] = None) -> dict:
    """Load API configuration from file or environment"""
    config = {}

    # Try loading from config file
    if config_path and os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)

    # Override with environment variables if present
    if os.getenv('LLM_API_BASE'):
        config['api_base'] = os.getenv('LLM_API_BASE')
    if os.getenv('LLM_API_KEY'):
        config['api_key'] = os.getenv('LLM_API_KEY')
    if os.getenv('LLM_MODEL'):
        config['model'] = os.getenv('LLM_MODEL')

    return config


def translate_text(
    text: str,
    target_lang: str,
    source_lang: str = "auto",
    api_base: str = None,
    api_key: str = None,
    model: str = "gpt-3.5-turbo",
    preserve_format: bool = False,
    config_path: Optional[str] = None
) -> str:
    """
    Translate text using LLM API

    Args:
        text: Text to translate
        target_lang: Target language (e.g., 'English', 'Chinese', '日本語')
        source_lang: Source language (default: 'auto' for auto-detection)
        api_base: API endpoint URL
        api_key: API key
        model: Model name
        preserve_format: Whether to preserve formatting (Markdown, HTML, etc.)
        config_path: Path to config file

    Returns:
        Translated text
    """
    # Load config
    config = load_config(config_path)

    # Use provided values or fallback to config
    api_base = api_base or config.get('api_base')
    api_key = api_key or config.get('api_key')
    model = model or config.get('model', 'gpt-3.5-turbo')

    if not api_base or not api_key:
        raise ValueError("API base URL and API key are required. Provide via arguments or config file.")

    # Construct prompt
    if preserve_format:
        system_prompt = f"You are a professional translator. Translate the following text to {target_lang}. IMPORTANT: Preserve all formatting, including Markdown syntax, HTML tags, code blocks, line breaks, and special characters. Only translate the actual text content, not the markup."
    else:
        system_prompt = f"You are a professional translator. Translate the following text to {target_lang}. Provide only the translation without any explanations or additional text."

    if source_lang != "auto":
        system_prompt += f" The source language is {source_lang}."

    # Make API request
    url = f"{api_base.rstrip('/')}/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ],
        "temperature": 0.3
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        result = response.json()

        translated = result['choices'][0]['message']['content'].strip()
        return translated

    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {str(e)}")
    except (KeyError, IndexError) as e:
        raise Exception(f"Unexpected API response format: {str(e)}")


def main():
    """CLI entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Translate text using LLM API')
    parser.add_argument('text', nargs='?', help='Text to translate (or use --file)')
    parser.add_argument('-t', '--target', required=True, help='Target language')
    parser.add_argument('-s', '--source', default='auto', help='Source language (default: auto)')
    parser.add_argument('--api-base', help='API endpoint URL')
    parser.add_argument('--api-key', help='API key')
    parser.add_argument('--model', help='Model name')
    parser.add_argument('--config', help='Path to config file')
    parser.add_argument('--preserve-format', action='store_true', help='Preserve formatting')
    parser.add_argument('-f', '--file', help='Input file to translate')
    parser.add_argument('-o', '--output', help='Output file (default: stdout)')

    args = parser.parse_args()

    # Get text to translate
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        # Read from stdin
        text = sys.stdin.read()

    if not text.strip():
        print("Error: No text to translate", file=sys.stderr)
        sys.exit(1)

    try:
        translated = translate_text(
            text=text,
            target_lang=args.target,
            source_lang=args.source,
            api_base=args.api_base,
            api_key=args.api_key,
            model=args.model,
            preserve_format=args.preserve_format,
            config_path=args.config
        )

        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(translated)
            print(f"Translation saved to {args.output}", file=sys.stderr)
        else:
            print(translated)

    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
