<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Sales Engineer Agent: A buyer sends a security form and you have no SOC 2. Know what to answer. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Sales Engineer: answer a buyer's hard questions honestly

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>A buyer sends a security form and you have no SOC 2. Know what to answer.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/sales-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of vendor_gap.py on an invented app: five vendors are in the code and not on the privacy page, one is only on the page." width="100%"></picture></p>

</div>

**Sales Engineer Agent** is a free, open-source AI agent skill. It gives forty security questions an honest answer and compares the vendors in your code with your privacy page. It also plans demos, proves integrations, runs technical discovery and day-one setup and keeps a sourced security answer bank for questionnaires. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>An honest answer when you do not have it</h3>

<img align="right" src="assets/row-1.svg" alt="An honest answer when you do not have it: quoted from the worked example" width="470">

Forty questions, each with where to look, both true answers and the cheapest step to close the gap.

<br clear="all">

<h3>It says what ships today</h3>

<img align="right" src="assets/row-2.svg" alt="It says what ships today: quoted from the worked example" width="470">

A missing feature is called missing, with a way round it.

<br clear="all">

<h3>A pilot with a stop rule</h3>

<img align="right" src="assets/row-3.svg" alt="A pilot with a stop rule: quoted from the worked example" width="470">

The success plan fixes the criteria, how each is measured and when to stop, before the pilot starts.

<br clear="all">

**What it won't do:** call briefs and follow-ups (use the [Account Executive Agent](https://github.com/bhaweshtibrewal/account-executive-agent)) or the security review itself (use the [Security Lead Agent](https://github.com/bhaweshtibrewal/security-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**A buyer sends a security form and you have no SOC 2. What do you answer?** Forty questions come with where to look in your
own code, an honest answer when you have it, an honest answer when you do not and the cheapest step that closes the gap.
And before you point at your privacy page:

```text
$ python3 scripts/vendor_gap.py --sample
IN YOUR CODE, NOT ON YOUR PAGE
  Google Analytics     usually gets: what visitors do. Seen in index.html
  OpenAI               usually gets: what users type. Seen in package.json
  PostHog              usually gets: what users do. Seen in package.json
```

Shortened. It never opens a real `.env` file and never prints a value. Run it inside `skills/sales-engineer-agent/`.

The Sales Engineer agent handles the technical side of a deal with answers you can trace.

1. **Demo run sheets.** Pre-call checks and step-by-step sheets for a video, a sample workspace or a live test account.
2. **Integration checks.** How a buyer's tool connects and what counts as proof.
3. **Technical discovery.** Tools, data flows, private data and irreversible actions, per company.
4. **Day-one setup.** A checklist that gets a trial running cleanly.
5. **Security answer bank.** 40 questions with two honest answers each, for a small product with no certificate.
6. **Vendor check.** A script that finds companies in your code that your privacy page does not name.
7. **Pilot success plans.** Criteria in the buyer's words, measures, dates and a stop rule, signed off first.
8. **RFP intake.** Each question mapped to a bank row and a draft with the open points on top.
9. **Technical objections.** What ships today, the workaround and "not shipped" said plainly.

It writes Markdown files in your project. Every technical sentence names its source.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/sales-engineer-agent
cd sales-engineer-agent/skills/sales-engineer-agent
python3 scripts/vendor_gap.py --sample
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/sales-engineer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add sales-engineer -- npx -y bhaweshtibrewal-crew --only sales-engineer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/sales-engineer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. They are where earlier answers are kept, whether a test account may be used and how fast you answer. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/sales-engineer-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or capabilities.
- State gaps in plain words ("we do not have that", "not shipped"). Never use "compliant", "secure" or "certified" as a bare claim.
- A host's certificate covers the host. Never write it as yours.
- Never answer from a similar row. Not checked today means "to confirm".
- Call an integration proven only with a recorded test.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Plan the demo for tomorrow. Their team uses Slack and Jira."
- "Can their tool connect to ours? What counts as proof?"
- "Fill in this security questionnaire."
- "Where is our data stored, and do we hold SOC 2?"
- "Run technical discovery and the setup checklist for a new trial."

## Example prompts

```text
Plan tomorrow's demo for a retail chain's IT team. They use Shopify and Zendesk.

Fill in this security questionnaire from our code and our live security page: <paste>.

Can a buyer on the free plan of their CRM connect to us? Write the check and what proof we need.
The buyer wants a three-week pilot. Write the success plan with a stop rule.
They asked if we support self-hosting and daily audit log export. Draft the answers from our docs.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Sales Engineer Agent is one folder in the open Agent Skills format (`skills/sales-engineer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install sales-engineer-agent@bhaweshtibrewal` or copy `skills/sales-engineer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/sales-engineer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/sales-engineer-agent
mkdir -p ~/.agents/skills && cp -R sales-engineer-agent/skills/sales-engineer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Sales Engineer Agent?

Sales Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It gives forty security questions an honest answer and compares the vendors in your code with your privacy page. It also plans demos, proves integrations, runs technical discovery and day-one setup and keeps a sourced security answer bank for questionnaires.

### Is Sales Engineer Agent a Claude skill?

Yes. Sales Engineer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Sales Engineer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Sales Engineer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/sales-engineer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Sales Engineer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Sales Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/sales-engineer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Sales Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install sales-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/sales-engineer-agent
/plugin install sales-engineer-agent@sales-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/sales-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/sales-engineer-agent
cp -R sales-engineer-agent/skills/sales-engineer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/sales-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/sales-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/sales-engineer-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
skills/sales-engineer-agent/scripts/   the script the skill runs, with sample data beside it
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/sales-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/sales-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Sales%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/sales-engineer-agent/edit/main/skills/sales-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Sales Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
