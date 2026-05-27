---
name: export-docx
description: Export project overview to Word (.docx) with beginner-friendly explanations of the project architecture, tech stack, and the syntax, functions, and patterns found in the actual source code.
---

# Export Project Overview with Beginner Annotations

Analyze the project's source code and generate a structured Word (.docx) document that covers: project architecture, tech stack, directory structure, and beginner-friendly explanations of the syntax, functions, and patterns actually used in the codebase.

## Trigger

When the user says any of:
- "导出学习文档" / "导出Word文档" / "项目导出为word"
- "export docs" / "export to docx" / "generate docx"
- "生成项目文档" / "convert project docs to word"
- Or explicitly invokes this skill by name

## Workflow

### Phase 1: Project Discovery

Scan the project to understand what it is and how it's built:

1. **Detect tech stack** — read config files to identify language, framework, package manager, and key dependencies:
   - `package.json` → Node.js/JavaScript/TypeScript ecosystem
   - `pyproject.toml` / `requirements.txt` / `Pipfile` → Python ecosystem
   - `go.mod` → Go ecosystem
   - `Cargo.toml` → Rust ecosystem
   - `Gemfile` → Ruby ecosystem
   - `composer.json` → PHP ecosystem
   - `build.gradle*` / `pom.xml` → Java/Kotlin ecosystem
   - `.csproj` / `.sln` → .NET ecosystem
   - `CMakeLists.txt` / `Makefile` → C/C++ ecosystem
2. **Map directory structure** — identify the top-level layout and label what each directory does (e.g., `src/` → source code, `tests/` → test suite, `db/` → database migrations).
3. **Identify entry points** — find main files (e.g., `index.js`, `app.py`, `main.go`, `src/main.rs`), route definitions, and key configuration.
4. **Classify the project type** — is it a web server, CLI tool, library, mobile app, data pipeline, etc.?

### Phase 2: Code Analysis

For each major source directory or module, read the key source files and produce annotations.

**Reading strategy (token-efficient):**
- Use `find` + `grep` first to locate the files worth reading — skip files under ~30 lines, empty component shells, and pure config glue.
- Read source files in batches of 5-8 using parallel `Read` calls.
- For projects with >15 source files, spawn 2-3 Explore agents to summarize different directories in parallel, then synthesize their findings.
- Do NOT read the `references/` files into context unless you are stuck on explaining a specific pattern. The glossary and syntax templates are reference material, not required reading.

**What to annotate:**

1. **Identify syntax patterns** — for each language-specific syntax element found in the code, generate a "Beginner's Note" callout. Focus on patterns a beginner would not recognize. Only consult `references/syntax-patterns.md` if you need a template for an unfamiliar pattern.

2. **Explain key functions and classes** — for the most important functions, classes, or methods in each file, produce a breakdown in table format:
   - Name
   - What it does (one line)
   - Parameters (name + type + meaning)
   - Return value (type + meaning)

3. **Flag gotchas** — if the code uses patterns that commonly trip up beginners (e.g., mutable default arguments in Python, closure over loop variables in JavaScript, `this` binding issues), add a warning callout.

4. **Highlight design patterns** — if the code uses recognizable design patterns (singleton, factory, observer, middleware chain, dependency injection, repository, etc.), note them with a plain-language explanation of why that pattern was chosen here.

5. **Collect technical terms** — scan both code and any existing comments/docstrings for domain jargon. Produce inline definitions for each term. The `references/concept-glossary.md` has pre-written definitions for common terms — check it only if you need a definition you don't already know.

### Phase 3: Generate DOCX

Build a JSON manifest and feed it to the generation script:

```bash
python3 scripts/generate_docx.py --input <json_manifest> --output <output_path>.docx \
    --project-dir <project_root>
```

The `--project-dir` flag tells the script where to resolve relative paths for `file_ref` blocks.

The manifest follows this structure:

```json
{
  "title": "Project Name — Code Overview",
  "subtitle": "Generated with beginner-friendly annotations — YYYY/MM/DD",
  "sections": [
    {
      "heading": "1. Project Overview",
      "level": 1,
      "content": [
        {"type": "paragraph", "text": "This is a ... built with ..."},
        {"type": "table", "cols": 2, "rows": [["Category", "Details"], ["Language", "Python 3.12"]]}
      ]
    },
    {
      "heading": "src/ — Application Core",
      "level": 1,
      "content": [
        {"type": "paragraph", "text": "This directory contains the main application logic..."},
        {"type": "file_ref", "file_path": "src/app.py", "start_line": 1, "end_line": 30, "language": "python", "beginner_note": {...}},
        {"type": "term_def", "term": "middleware", "definition": "中间件：在请求和响应之间运行的函数"}
      ]
    }
  ]
}
```

Supported content item types:
- `paragraph` — prose text
- `code_block` — inline code with optional `beginner_note`. Prefer `file_ref` when the code already exists on disk; use `code_block` only for short inline snippets (< 15 lines).
- `file_ref` — reference a source file by path and line range. The script reads the file at generation time, keeping code out of the LLM context. Fields: `file_path` (relative to project-dir or absolute), `start_line`, `end_line` (optional, defaults to EOF), `language`, and optional `beginner_note`.
- `term_def` — inline term definition callout (term + definition)
- `table` — generic table (cols + rows)

If `python-docx` is not installed, install it first:
```bash
pip3 install python-docx
```

### Phase 4: Review

1. Tell the user the output path and file size.
2. List how many source files were analyzed, how many code blocks were annotated, and how many terms were explained.
3. Offer to re-generate with adjustments (e.g., focus on specific directories, change annotation language, add or skip certain categories).

## Principles for Beginner Annotations

- **Prefer analogy over jargon.** Explain a closure as "a function that remembers the variables from where it was born" rather than "a lexically scoped binding."
- **Chinese-first if the project is Chinese.** Match the project's primary language. If mixed, default to bilingual (Chinese explanation + English term in parentheses).
- **Don't over-explain.** Skip truly trivial syntax (`print()`, `console.log()`, variable assignment) unless it's in a surprising context.
- **Be specific.** "This `reduce()` call sums all the prices in the array" is better than "`reduce` is a higher-order function that accumulates values."
- **Tables for functions, prose for concepts.** Function breakdowns go in tables. Conceptual explanations go in paragraph callouts.
- **Focus on what's actually used.** Don't explain syntax patterns that don't appear in the project. Every annotation should tie back to real code in the codebase.

## Token Optimization Guidelines

These are execution rules for the LLM, not user-facing documentation.

### Manifest building

- **Always prefer `file_ref` over `code_block` for code from source files.** The only time `code_block` is appropriate is for short (< 15 lines) inline snippets that don't exist as standalone files, or pseudo-code illustrating a concept.
- **Don't repeat code in the manifest that was already read.** The `file_ref` type exists specifically to avoid duplicating source code in the LLM context. Specify `file_path` + `start_line` + `end_line` and the script will read the file at generation time.
- **Use relative paths in `file_ref`.** Pass `--project-dir` to the script so it can resolve them.

### File reading

- **Skip files that won't add value:** `< 30 lines`, pure config glue (unless it's the only config), empty component shells, package-lock.json, node_modules.
- **Batch parallel reads:** Send 5-8 `Read` calls in one message rather than reading files one at a time.
- **For projects with >15 meaningful files:** Spawn 2-3 Explore agents to summarize different directories in parallel. Each agent returns a summary (key functions, patterns, gotchas) for its assigned directory. The main agent synthesizes these summaries into the manifest — it does not re-read the files.
- **Don't read reference files unless stuck.** `references/syntax-patterns.md` and `references/concept-glossary.md` are resources for when you genuinely don't know how to explain something. They are not required pre-reading.

### Manifest size

- **Write the manifest as a single `Write` call** after all analysis is done. Don't build it incrementally with multiple edits.
- **Keep code blocks short.** If a function is 80 lines, reference only the 20 most important lines via `file_ref`'s `start_line`/`end_line`.
- **Merge adjacent paragraphs** into one item when they form a single thought.
- **Limit term_def to genuinely domain-specific or non-obvious terms.** Don't define "API" or "HTTP" unless the document is for absolute beginners.
