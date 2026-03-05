# Examples: AI News → Notion Digest

## Example 1 – Weekly digest into Notion database

**User prompt**

> Give me a weekly summary of the latest AI and LLM news, and save it into my Notion database.

**Agent behavior**

1. Uses `WebSearch` to find AI/LLM news from roughly the last 7 days.
2. Synthesizes a markdown digest:
   - Executive summary (3–6 bullets).
   - Sections: Models & capabilities, Products & tools, Research & benchmarks, Policy & safety.
3. If `NOTION_DATABASE_ID` is configured:
   - Creates a Notion page in that database with:
     - Title: `AI Weekly Digest – <YYYY-MM-DD>`.
     - Date property set to current date.
     - Tags like `["LLM", "GenAI", "research"]`.
     - Body: the digest as a block of text.
4. Returns a message such as:

> Created Notion database entry titled "AI Weekly Digest – 2026-03-03" for date 2026-03-03.  
> Here is the digest content:
>
> ```markdown
> # AI Weekly Digest – 2026-03-03
> ...
> ```

If Notion integration is missing or fails, the agent instead returns:

> Notion integration is not configured (missing NOTION_API_KEY or NOTION_DATABASE_ID).  
> Here is your AI news digest in markdown for manual pasting:
> ```markdown
> # AI Weekly Digest – 2026-03-03
> ...
> ```

---

## Example 2 – One-off daily summary appended to a Notion page

**User prompt**

> Summarize today's AI and LLM news and append it to my Notion AI log page.

**Agent behavior**

1. Uses `WebSearch` for AI/LLM news limited to ~last 24 hours.
2. Generates a shorter daily digest (maybe 3–5 items).
3. If `NOTION_PAGE_ID` is set (and `NOTION_DATABASE_ID` is not):
   - Appends a new section under that page:
     - Heading: `## 2026-03-03 – AI News`
     - Body: bullet list of key items with links.
4. Returns:

> Appended an AI news digest dated 2026-03-03 to your configured Notion page.  
> Here is the content that was added:
> ```markdown
> ## 2026-03-03 – AI News
> - ...
> ```

---

## Example 3 – Text-only summary without Notion

**User prompt**

> What are the main LLM trends this month? I don't need Notion, just tell me.

**Agent behavior**

1. Uses `WebSearch` focusing on "LLM trends", "foundation model trends", "GenAI market" for the last ~30 days.
2. Builds a digest with sections such as:
   - Model scaling & new capabilities.
   - Inference / deployment trends.
   - Ecosystem tools and frameworks.
3. Skips Notion entirely (no write attempts).
4. Returns a concise but structured markdown answer in the chat.

