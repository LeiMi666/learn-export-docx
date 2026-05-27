# export-docx

Export project overview to Word (.docx) with beginner-friendly explanations of the project architecture, tech stack, and the syntax, functions, and patterns found in the actual source code.

A [Claude Code](https://claude.ai/code) skill — works as a custom slash command inside Claude Code.

## Features

- **Automatic tech stack detection** — identifies language, framework, and package manager from config files
- **Directory structure mapping** — labels what each directory does in plain language
- **Beginner-friendly code annotations** — explains syntax patterns, functions, classes, gotchas, and design patterns found in *your* code
- **Bilingual (Chinese + English) output** — matches the project's primary language, defaults to bilingual annotations
- **Token-efficient generation** — uses sub-agents and file references to keep LLM context usage low

## Requirements

- Claude Code (for running the skill)
- Python 3.9+
- python-docx

## Installation

1. Copy this directory to `~/.claude/skills/export-docx/`:

```bash
cp -r export-docx ~/.claude/skills/export-docx/
```

2. Install the Python dependency:

```bash
pip3 install python-docx
```

3. Start Claude Code in any project directory and type:

```
/export-docx
```

Or say any of: "导出学习文档", "export to docx", "生成项目文档".

## How It Works

1. **Discovery** — scans config files to detect the tech stack, maps the directory structure, identifies entry points
2. **Analysis** — reads source files, identifies syntax patterns, explains key functions/classes, flags gotchas, collects domain terms
3. **Generation** — builds a JSON manifest and feeds it to `scripts/generate_docx.py`, which produces a formatted .docx file

## Project Structure

```
export-docx/
├── SKILL.md              # Skill definition (workflow, principles, token optimization)
├── scripts/
│   └── generate_docx.py  # DOCX generation script
├── references/
│   ├── syntax-patterns.md    # Pre-written syntax explanation templates
│   └── concept-glossary.md   # Chinese-English programming term definitions
└── assets/
    ├── sample-manifest.json  # Example manifest showing the JSON structure
    └── sample-output.docx    # Example generated output document
```

## Customization

- **Annotation language** — edit the principles section in SKILL.md to change language preferences
- **Syntax patterns** — add or modify entries in `references/syntax-patterns.md` to support additional languages
- **Term definitions** — extend `references/concept-glossary.md` with domain-specific terms

## License

MIT
