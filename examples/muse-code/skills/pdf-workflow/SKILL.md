---
name: pdf-workflow
description: Generate, extract, merge, split, or fill PDF documents safely and verify the result. Use for document and report automation.
---

# PDF workflow

## Workflow

1. Classify the task: generate, extract, manipulate, fill forms, or OCR.
2. Inspect the source and the target platform or library already used by the project.
3. Preserve original fonts and layout; embed fonts in generated documents.
4. For extraction, treat PDF text as unstructured positioned content. Validate tables and reading order against the visual document.
5. For scanned PDFs, OCR first and retain the original page context.
6. Verify page counts, field values, totals, links, and visual layout.
7. Stream or page-window large PDFs instead of loading every page into memory.

## Pitfalls

- Do not assume extracted text preserves paragraphs or table structure.
- Do not hardcode page coordinates for reusable layouts.
- Do not overwrite source files until the generated file is verified.
- Do not process password-protected or confidential PDFs without appropriate authorization.
- Do not claim PDF accessibility or archival compliance without explicit checks.

Source: adapted under the MIT license from
[awesome-muse-skills `pdf-pro`](https://github.com/aicodedecode/awesome-muse-skills/tree/main/skills/pdf-pro).
