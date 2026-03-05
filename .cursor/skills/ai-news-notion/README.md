## AI News → Notion Digest Skill

**Purpose**: Help the agent gather recent AI and LLM news from the internet and save structured digests into Notion.

### What this skill does

- Uses web search to find **current AI / LLM / GenAI news and trends**.
- Produces a concise, structured **markdown digest** (executive summary + sections).
- Writes the digest into **Notion**, either:
  - as a **row in a Notion database** (if `NOTION_DATABASE_ID` is configured), or
  - as an **appended section to a single Notion page** (if `NOTION_PAGE_ID` is configured).
- Always returns the digest to the user in markdown, even if Notion write fails.

### When the agent should apply this skill

The agent should use this skill when the user:

- Asks for **AI news**, **LLM trends**, **GenAI updates**, or a **weekly AI digest**.
- Mentions **Notion** in the same request (e.g. "Save this in my Notion workspace").
- Requests a **recurring summary** like "every Monday, summarize last week's AI news into Notion."

### Setup for Notion integration

To enable writing digests directly into Notion, configure the following environment variables in this project or your environment:

- `NOTION_API_KEY` – Notion integration secret token.
- `NOTION_DATABASE_ID` – (optional, recommended) Notion database ID for log-style digests.
- `NOTION_PAGE_ID` – (optional) Notion page ID for appending digests as sections.

You can obtain these from the Notion integrations UI and database/page settings.

If these are not set, the agent will still generate the digest and clearly tell you to paste it manually into Notion.

### How the agent writes to Notion

The agent:

1. Constructs a JSON payload matching the Notion API schema for pages.
2. Uses the `Shell` tool with `curl` to call:
   - `POST https://api.notion.com/v1/pages` for database entries, or
   - `PATCH https://api.notion.com/v1/blocks/<NOTION_PAGE_ID>/children` for appending to a page.
3. Checks for errors, and reports a short status back to you.

The specifics of the payload structure are documented in `SKILL.md`.

### Files

- `SKILL.md` – main instructions for the agent.
- `README.md` – human-readable overview (this file).
- `examples/ai-weekly-digest.md` – example prompts and outputs.

