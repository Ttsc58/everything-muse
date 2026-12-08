# Muse for PDFs, Documents and Report Generation

Source: [How to use Muse with artifacts](https://www.meta.com/help/superintelligence/2074655449783957/) and [Get started](https://www.meta.com/en-gb/help/superintelligence/1331373868832401/).

## Supported inputs and outputs

| Type | Formats |
|---|---|
| Documents | PDF, DOCX, plain text, Markdown |
| Spreadsheets | XLSX, CSV |
| Images | PNG, JPEG, GIF, WebP |
| Code | Scripts and source in most languages |
| Web | Single-page interactive tools and visualizations you open in a browser |
| Also mentioned | Podcasts (Get started page) |

Muse can **read, summarize, create, edit and generate** these. Files land in your **Library** tab and your workspace. Muse remembers files from the conversation ("update my budget spreadsheet"). It does not share artifacts externally unless you turn on sharing or approve a request. You can delete files from the Library any time.

## Core moves

| Task | Prompt |
|---|---|
| Summarize | "Summarize this PDF in 10 bullets, then list decisions I need to make." |
| Q&A | "What does page 3 say about refunds?" |
| Extract | "Pull every date, amount and counterparty into a table." |
| Create | "Write a one-page itinerary for Japan as a PDF." |
| Edit | "Add a row for March." "Rewrite the intro, keep the numbers." |
| Combine | "Read these 3 reports, then write one comparison doc." |
| Dashboard | "Make a dashboard of my monthly expenses from this CSV." |

**Say the format.** "PDF, not Word". "Spreadsheet with a Totals row". "Single HTML page".

## Report recipes

**Weekly business report** (scheduled): connect analytics and accounting read-only. "Every Monday 8:00, build a one-page PDF: revenue vs last week, top 3 products, open invoices, 3 risks. Save to Library and message me the summary."

**Research report**: [prompts/research-brief.md](../prompts/research-brief.md). Require links, dates and a "not verified" list.

**Client report**: upload the data export, specify the template (sections, tone, length), ask Muse to flag any number it couldn't trace to the source, and review before sending. Sending is a sensitive write, so it asks you.

**Personal finance report**: [prompts/subscription-audit.md](../prompts/subscription-audit.md) and [prompts/report-generator.md](../prompts/report-generator.md).

## Quality checklist

- [ ] Source files uploaded or connected, not described from memory
- [ ] Output format and length stated
- [ ] Every figure traceable. Ask for a "sources and assumptions" section
- [ ] You spot-check 3 numbers against the source
- [ ] Sharing or emailing the file approved explicitly
- [ ] Sensitive data (health, finance, legal) kept to what the task needs

## For developers: PDFs and files through the API

Model API accepts PDFs natively on Responses (`input_file`) and Chat Completions (file content parts). Upload once with the Files API and reference by `file_id`. Use **structured output** for schema-valid JSON extraction. Example: [examples/model-api/pdf_extract.py](../examples/model-api/pdf_extract.py). Verify the exact parameter names against the [API reference](https://dev.meta.ai/docs/overview) before production, since I did not fetch that page (`UNVERIFIED`).
