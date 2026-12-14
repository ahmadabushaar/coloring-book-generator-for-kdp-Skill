# Coloring Book Generator For KDP

Print-ready adult coloring pages (A4, 300 DPI) and coloring books, including Amazon KDP publishing.

![license](https://img.shields.io/badge/license-MIT-green) ![language](https://img.shields.io/badge/language-EN%20%7C%20AR-orange) ![format](https://img.shields.io/badge/format-Agent%20Skill%20(SKILL.md)-blue) ![secrets](https://img.shields.io/badge/secrets-gitleaks%20scanned-brightgreen)

## What this is

An **Agent Skill**: a `SKILL.md` file with instructions, plus helper files (`references/`, `scripts/`, `assets/`). It follows the open [Agent Skills](https://agentskills.io) format, so it works with any AI agent or LLM, not one vendor. The agent loads it only when your request matches. The skill's instructions are written in English and Arabic; the agent answers in your language.

## Features

- Makes printable adult coloring pages: A4, 300 DPI, pure black line art, no text, no shading.
- Cleans every image and fits it to A4 with bundled scripts, then checks each page.
- Assembles pages into a full book PDF.
- Helps publish on Amazon KDP: cover, spine, listing text and price.

## Example prompts

Just ask in plain language, in any language. For example:

> Make a coloring page of a cat in a garden

> Create a 30-page mandala coloring book

> Write my KDP listing and pick a price for this book

## What you get

Print-ready pages, a book PDF, and KDP publishing material.

> **Setup note:** Image generation uses a connector of your choice; adjust step 2 to the image tool you use.

## Install

**Any coding agent** (Claude Code, OpenAI Codex, Gemini CLI, Cursor, GitHub Copilot, Windsurf and more), one command:

```bash
npx skills add ahmadabushaar/coloring-book-generator-for-kdp-Skill
```

**Manually:** clone this repo into your agent's skills folder, for example:

```bash
git clone https://github.com/ahmadabushaar/coloring-book-generator-for-kdp-Skill.git ~/.claude/skills/coloring-page-studio   # Claude Code
git clone https://github.com/ahmadabushaar/coloring-book-generator-for-kdp-Skill.git .agents/skills/coloring-page-studio     # Codex and other agents (project folder)
```

**Claude.ai / Claude Desktop:** download this repo as ZIP and upload it under *Settings → Capabilities → Skills*.

**Any chat LLM** (ChatGPT, Gemini, Mistral, local models): paste `SKILL.md` into the system prompt or custom instructions, and attach the files from `references/` when the instructions point to them.

## Before you run it

This skill includes scripts in `scripts/`. Read them before use, like any code you download. See [SECURITY.md](SECURITY.md).

## License

MIT.

<div dir="rtl">

## بالعربي

بتعمل صفحات وكتب تلوين جاهزة للطباعة (A4، 300 DPI)، وبتساعدك تنشرها وتبيعها على Amazon KDP.

هاي سكل (Agent Skill) بتشتغل مع أي وكيل ذكاء اصطناعي أو أي LLM، مو بس Claude. ركّبها بأمر واحد: `npx skills add ahmadabushaar/coloring-book-generator-for-kdp-Skill`، أو انسخ محتوى `SKILL.md` كتعليمات للموديل اللي بتستعملو.

</div>

---

Made by [@ahmadabushaar](https://github.com/ahmadabushaar). More skills: see my profile.
