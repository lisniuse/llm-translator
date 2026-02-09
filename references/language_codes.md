# Language Reference

Common languages that can be used with the translation skill. You can use either the full language name or the native name.

## Major Languages

| English Name | Native Name | Notes |
|--------------|-------------|-------|
| English | English | |
| Chinese (Simplified) | 简体中文 | Default for "Chinese" |
| Chinese (Traditional) | 繁體中文 | |
| Japanese | 日本語 | |
| Korean | 한국어 | |
| Spanish | Español | |
| French | Français | |
| German | Deutsch | |
| Russian | Русский | |
| Arabic | العربية | |
| Portuguese | Português | |
| Italian | Italiano | |
| Dutch | Nederlands | |
| Polish | Polski | |
| Turkish | Türkçe | |
| Swedish | Svenska | |
| Danish | Dansk | |
| Norwegian | Norsk | |
| Finnish | Suomi | |

## Asian Languages

| English Name | Native Name |
|--------------|-------------|
| Hindi | हिन्दी |
| Bengali | বাংলা |
| Urdu | اردو |
| Thai | ไทย |
| Vietnamese | Tiếng Việt |
| Indonesian | Bahasa Indonesia |
| Malay | Bahasa Melayu |
| Tagalog | Tagalog |

## Usage Examples

You can specify languages in multiple ways:

- Full English name: "English", "Japanese", "Chinese (Simplified)"
- Native name: "日本語", "简体中文", "Español"
- Short descriptive: "Chinese", "Spanish"

The LLM will understand natural language specifications, so you don't need exact codes.

## Special Cases

- **Chinese**: If you just say "Chinese" without specifying Simplified or Traditional, the model will default to Simplified Chinese (简体中文).
- **Portuguese**: If not specified, defaults to Brazilian Portuguese. Use "European Portuguese" for Portugal variant.
- **Spanish**: Defaults to neutral Spanish. Specify "Latin American Spanish" or "European Spanish" for regional variants.
- **English**: Defaults to American English. Use "British English" for UK variant.

## Auto-detection

Use "auto" as the source language to let the LLM automatically detect the source language. This works well in most cases.
