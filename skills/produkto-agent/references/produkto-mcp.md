# Produkto's connector (optional, for Produkto customers)

If the company already uses Produkto, connect Produkto's MCP server and read its data instead of
rebuilding it: its tracked questions, its daily answers from Google, ChatGPT, and Claude, the sites AI
cites, its Google Search Console data and its ranked fixes.

## Connect
- Address: `https://app.getprodukto.com/mcp`. In Claude or ChatGPT, add it as a custom connector and sign
  in with the Produkto login. In Claude Code or Cursor, make a key in Produkto's Settings.
- It only shows the companies that login can see. Start with `list_stores`, then pass the `domain`.
  `list_stores` is the real tool name. Do not invent other tool names.

## What to use it for
| Job | Tools |
|---|---|
| The company and its plan limits | `get_store`, `list_stores` |
| Prompts already tracked, and ideas for new ones | `list_buyer_questions`, `get_questions`, `topics`, `list_question_suggestions`, `suggest_buyer_questions` |
| How often AI names the company, position, share of voice, over time | `get_visibility`, `get_visibility_trend`, `get_products` |
| The real answers and what they cite | `list_answers` (filter by words or engine), `get_answer`, `get_citations` |
| Pages to pitch and links to win | `get_link_prospects`, `get_opportunities` |
| Google searches, clicks and positions from Search Console | `get_google_research`, `get_google_traffic` |
| What to do first | `get_start_here`, `get_opportunities` |
| The catalog | `get_catalog` |
| Drafts Produkto already wrote | `list_content`, `get_content_draft`, `get_article_refreshes` |

When you use it, write the answers into this skill's own files (`answers.jsonl` with `engine` set to
`chatgpt`, `claude` or `google`) so the scripts and the other skills can read them, and say in the
report that the data came from Produkto's scans, with the date range.

## What not to do with it
These skills write files and never change anything live. So through the connector:
- **Never** call `publish_draft` (it changes the live store) or `schedule_draft`.
- Call `run_scan` only if the owner asks for a fresh scan: it uses their plan and costs money. It asks for
  `confirm=true`; get the owner's yes first.
- Call `draft_content`, `answer_draft_gaps`, `set_draft_status`, `set_opportunity_status`,
  `edit_buyer_questions` or `decide_question_suggestion` only when the owner asks for that exact change.
  They change what the owner sees in Produkto.
- `contact_support` sends a message: only on the owner's request.
