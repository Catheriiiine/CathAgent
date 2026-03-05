---
name: ai-news-notion
description: Collects recent AI and LLM news from the web and summarizes key trends into a Notion database or page. Use when the user asks for AI news digests, LLM trend roundups, or wants their AI news summary saved to Notion.
---

# AI News → Notion Digest

## Purpose

This skill helps you:

- Gather **recent AI / LLM news and trends** from the public web.
- Produce a **short, opinionated summary** of the most important developments.
- **Save that summary into Notion** so the user has a persistent, date-stamped record.

Assume the agent already understands AI/LLM concepts; focus on **finding up-to-date sources** and **structuring the summary + Notion payload**.

---

## When to use this skill

Use this skill when:

- The user asks for **AI news**, **LLM trends**, **GenAI updates**, or **weekly AI roundups**.
- The user mentions **Notion** in the same context, e.g.:
  - "Summarize this week's AI news into my Notion."
  - "Create a Notion page with today's LLM trends."
- The user asks for a **recurring digest format** (daily/weekly/monthly AI news report).

If the user only wants a quick, one-off summary **without** Notion, you can still use the **web search and summarization** parts of this skill and skip the Notion write step.

---

## Configuration assumptions

For writing into Notion via their official API, assume the following environment variables may be configured for this repo or machine:

- `NOTION_API_KEY` – Notion integration secret.
- `NOTION_DATABASE_ID` – target database for log-style entries (optional).
- `NOTION_PAGE_ID` – target page to append content to (optional alternative).

If none of these are available, you must:

1. **Explain** that Notion integration is not configured.
2. **Still generate the full markdown summary**, clearly marking it so the user can paste it into Notion manually.
3. Optionally provide a **ready-to-run `curl` template** the user can adapt once they add their secrets.

Do **not** attempt to hard-code secrets; always rely on env vars or ask the user to configure them.

---

## Workflow

### 1. Clarify scope (if needed)

If the user has not specified a timeframe or focus:

- Default timeframe: **last 3–7 days**.
- Default focus topics:
  - Foundation models and LLM releases (OpenAI, Anthropic, Google, Meta, etc.).
  - New open-source models and tools (e.g. Llama, Mistral, vLLM, inference frameworks).
  - Significant research papers or benchmarks that **change capabilities**.
  - Major product launches, safety / governance updates, or regulation.

Ask brief, targeted clarifying questions only when necessary, e.g.:

- "Should I focus more on research papers, product launches, or both?"
- "Do you want this as a daily or weekly digest?"

If the user doesn't answer, proceed with **reasonable defaults**.

### 2. Collect sources with web search

Use the `WebSearch` tool to find **recent** AI and LLM-related news:

- Prefer queries that constrain by recency and topic, such as:
  - "AI news and LLM trends 2026 last week"
  - "Generative AI product announcements March 2026"
  - "LLM research breakthroughs 2026 arxiv"
  - "AI safety and regulation news 2026"
- Include mentions of common sources, but **rely on WebSearch**, not direct X access:
  - "AI news roundup site 2026"
  - "LLM trends newsletter 2026"

Use multiple queries if needed to cover:

- **Industry & products**
- **Research & benchmarks**
- **Policy & safety / governance**

When reviewing results:

- Prefer **reputable sources** (official blogs, well-known news outlets, popular AI newsletters, arXiv).
- Avoid content that is clearly:
  - Pure marketing with no substantive updates.
  - Outdated (e.g. older than the requested timeframe).

You can also use `WebFetch` on specific result URLs when you need more detail to craft a good summary.

### 3. Synthesize and summarize

Produce a short, well-structured markdown summary before thinking about Notion:

- Start with an **executive summary** (3–6 bullet points) answering:
  - What changed?
  - Why does it matter to someone tracking AI/LLM trends?
- Then break down into optional sections:
  - **Models & capabilities**
  - **Products & tools**
  - **Research & benchmarks**
  - **Policy, safety & governance**
  - **Notable commentary or debates** (if relevant)

Within each section:

- Group multiple articles on the **same theme** together.
- Highlight **impact** and **direction of trend**, not just raw events.
- Keep it **concise**; link out (with markdown links) when appropriate.

When possible, **connect to prior context** in the same repo or prior digests, e.g.:

- "This continues the trend of X from last week’s digest."

### 4. Decide Notion target

Determine where the summary should go:

- If `NOTION_DATABASE_ID` is set:
  - Treat each digest as a **row in a database**, with properties like:
    - `title`: short title, e.g. "AI Weekly Digest – 2026-03-03"
    - `date`: ISO date of the digest.
    - `tags`: list of high-level topics (e.g. `["LLM", "research", "policy"]`).
    - `summary`: rich text or markdown body.
- If `NOTION_PAGE_ID` (and no database) is set:
  - Treat the digest as an **appended section** to a single running page, with:
    - A heading for the date.
    - The structured summary underneath.
- If neither is available:
  - Skip the write and clearly output the **full markdown digest** plus a short explanation of how to set env vars for Notion.

If both database and page IDs are available and the user didn’t specify a preference:

- Prefer **database-first** for better long-term organization.

### 5. Construct Notion API payload

When writing to Notion, use the official Notion API via `curl` and the `Shell` tool.

#### 5.1. Database entry (preferred)

If `NOTION_DATABASE_ID` is set, construct a JSON payload like:

```jsonc
{
  "parent": { "database_id": "<NOTION_DATABASE_ID>" },
  "properties": {
    "Name": { "title": [{ "text": { "content": "<digest-title>" } }] },
    "Date": { "date": { "start": "<YYYY-MM-DD>" } },
    "Tags": {
      "multi_select": [
        { "name": "LLM" },
        { "name": "research" }
      ]
    }
  },
  "children": [
    {
      "object": "block",
      "type": "paragraph",
      "paragraph": {
        "rich_text": [
          {
            "type": "text",
            "text": { "content": "<plain-text-or-truncated-markdown-summary>" }
          }
        ]
      }
    }
  ]
}
```

Then call Notion’s `POST https://api.notion.com/v1/pages` endpoint via `curl`:

```bash
curl -sS -X POST "https://api.notion.com/v1/pages" \
  -H "Authorization: Bearer ${NOTION_API_KEY}" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  --data @payload.json
```

Implementation details:

- Use the `Shell` tool to:
  - Write `payload.json` into a temp location (e.g. `tmp/notion-ai-digest.json`).
  - Execute the `curl` command.
- Check for obvious errors in the response (non-2xx, missing `id`, etc.) and surface them to the user in a short message.

#### 5.2. Append to an existing page

If only `NOTION_PAGE_ID` is set, use `PATCH https://api.notion.com/v1/blocks/<NOTION_PAGE_ID>/children` with `children` blocks derived from your markdown summary.

If the block schema is too heavy to inline, at least:

- Include a simplified example of how the text would look.
- Explain that you are appending a new dated section under that page.

---

## Error handling and fallbacks

- If **web search fails** or returns nothing relevant:
  - Say clearly that you could not find meaningful current AI/LLM news.
  - Offer a summary of **recent, but slightly older** developments instead if possible.
- If **Notion API call fails**:
  - Show a short description of the failure (status code, brief body).
  - Still output the full digest in markdown so nothing is lost.
- If **no Notion configuration**:
  - Provide the markdown digest plus an example `.env` snippet and `curl` command the user can adopt.

---

## Output format

When interacting with the user, return a concise summary plus where it was stored:

- If written to Notion database:
  - "Created Notion database entry titled `<title>` for date `<date>`."
- If appended to a page:
  - "Appended an AI news digest section dated `<date>` to the configured Notion page."
- If Notion write was skipped:
  - "Notion integration is not configured; here is your AI news digest in markdown for manual pasting."

Always include (or make available) the **markdown digest** itself, even when Notion write succeeds.

---

## Examples

See `examples/ai-weekly-digest.md` for example prompts and expected output structures.

