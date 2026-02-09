#!/usr/bin/env python3
"""
Batch file translation script
Supports translating multiple files while preserving directory structure
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List
import json

# Import translate function from translate.py
sys.path.insert(0, os.path.dirname(__file__))
from translate import translate_text, load_config


def find_files(path: str, extensions: List[str] = None) -> List[Path]:
    """Find all files matching the extensions"""
    path_obj = Path(path)

    if path_obj.is_file():
        return [path_obj]

    files = []
    if extensions:
        for ext in extensions:
            files.extend(path_obj.rglob(f"*{ext}"))
    else:
        files.extend(path_obj.rglob("*"))

    return [f for f in files if f.is_file()]


def batch_translate(
    input_path: str,
    output_dir: str,
    target_lang: str,
    source_lang: str = "auto",
    extensions: List[str] = None,
    preserve_format: bool = True,
    api_base: str = None,
    api_key: str = None,
    model: str = None,
    config_path: str = None
):
    """
    Batch translate files

    Args:
        input_path: Input file or directory
        output_dir: Output directory
        target_lang: Target language
        source_lang: Source language
        extensions: File extensions to process (e.g., ['.txt', '.md'])
        preserve_format: Whether to preserve formatting
        api_base: API endpoint URL
        api_key: API key
        model: Model name
        config_path: Path to config file
    """
    # Load config
    config = load_config(config_path)
    api_base = api_base or config.get('api_base')
    api_key = api_key or config.get('api_key')
    model = model or config.get('model')

    # Find files to translate
    files = find_files(input_path, extensions)

    if not files:
        print(f"No files found in {input_path}", file=sys.stderr)
        return

    print(f"Found {len(files)} file(s) to translate")

    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Translate each file
    input_base = Path(input_path)
    if input_base.is_file():
        input_base = input_base.parent

    for i, file_path in enumerate(files, 1):
        try:
            print(f"[{i}/{len(files)}] Translating {file_path.name}...", end=' ')

            # Read file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Translate
            translated = translate_text(
                text=content,
                target_lang=target_lang,
                source_lang=source_lang,
                api_base=api_base,
                api_key=api_key,
                model=model,
                preserve_format=preserve_format,
                config_path=config_path
            )

            # Determine output path (preserve directory structure)
            rel_path = file_path.relative_to(input_base)
            out_file = output_path / rel_path

            # Create output subdirectories if needed
            out_file.parent.mkdir(parents=True, exist_ok=True)

            # Write translated content
            with open(out_file, 'w', encoding='utf-8') as f:
                f.write(translated)

            print(f"✓ Saved to {out_file}")

        except Exception as e:
            print(f"✗ Error: {str(e)}", file=sys.stderr)
            continue


def main():
    """CLI entry point"""
    parser = argparse.ArgumentParser(description='Batch translate files using LLM API')
    parser.add_argument('input', help='Input file or directory')
    parser.add_argument('output', help='Output directory')
    parser.add_argument('-t', '--target', required=True, help='Target language')
    parser.add_argument('-s', '--source', default='auto', help='Source language (default: auto)')
    parser.add_argument('-e', '--extensions', nargs='+', help='File extensions to process (e.g., .txt .md)')
    parser.add_argument('--no-preserve-format', action='store_true', help='Do not preserve formatting')
    parser.add_argument('--api-base', help='API endpoint URL')
    parser.add_argument('--api-key', help='API key')
    parser.add_argument('--model', help='Model name')
    parser.add_argument('--config', help='Path to config file')

    args = parser.parse_args()

    try:
        batch_translate(
            input_path=args.input,
            output_dir=args.output,
            target_lang=args.target,
            source_lang=args.source,
            extensions=args.extensions,
            preserve_format=not args.no_preserve_format,
            api_base=args.api_base,
            api_key=args.api_key,
            model=args.model,
            config_path=args.config
        )
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
