# Changelog

All notable changes to Sales Engineer are listed here. Versions follow semantic versioning.

## v0.5.4

- `vendor_gap.py` now reads the vendors in `go.mod`. Before, it found none of them and said there was no gap.
- An ordinary word on your privacy page no longer counts as a vendor. "We can resend the email" hid a missing Resend. The same held for Segment, Render, Clerk and eight more names. For these names the page must say Resend, RESEND or resend.com.
- A vendor that stands only in a hidden comment of the page is now reported as missing.
- The first name in an `.env.example` saved with a byte order mark is no longer skipped.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Sales Engineer: answer a buyer's hard questions honestly". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: the crew's hub refused v0.5.0, because the sample app held a file whose name starts with a dot. It is `env.example` in the skill now and the script puts the dot back in a temporary copy.
- New: `vendor_gap.py --sample` reads the invented app and its privacy page. Your own project is read as before, `.env.example` included.

## v0.5.0

- New: `references/security-answer-bank.md` is filled. 40 questions, each with where to look, an honest answer when you have it,
  an honest answer when you do not and the cheapest step that closes the gap. Sources read on 31 December 2026.
- New: `scripts/vendor_gap.py` compares the vendors in your code with your privacy page. It never opens a real `.env` file and
  never prints a value. Tests included.
- Changed: a founder with no security team is the default. Gaps no longer go to roles a small company does not have.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `sales-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
