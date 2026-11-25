# Printable Cheat Sheet

One-page quick reference for coding with free AI. Print this and keep it by your computer.

## Free editors (pick one)

- **VS Code** — code.visualstudio.com — most popular, great extensions
- **VSCodium** — vscodium.com — VS Code without tracking
- **Zed** — zed.dev — fast, modern, open source
- **Neovim** — neovim.io — keyboard-driven, terminal-based

## Free AI coding assistants

- **Continue** — free extension for VS Code/VSCodium; connects to many models
- **Aider** — aider.chat — free terminal-based assistant that edits files
- **Cline / Roo Code** — free VS Code extensions that can act on your behalf
- **Ollama** — ollama.com — run AI models fully on your own computer (private)

## Copy-and-paste prompts

First program:
> Write a simple Python program that asks for my name and prints a greeting. Explain each line. I am a beginner.

Explain code:
> Explain this code line by line in plain English:

> [paste code]

Fix an error:
> This code gives this error: [paste error]. Here is my code: [paste code]. Explain and fix.

Simplify:
> Rewrite this to be shorter and easier to read without changing what it does:

> [paste code]

## Stay in control

- [ ] Read AI-generated code before running it
- [ ] Work in a separate project folder
- [ ] Commit in Git before big AI changes (`git add . && git commit -m "before changes"`)
- [ ] Undo bad changes (`git checkout -- .`)
- [ ] Never paste passwords, API keys, or personal data
- [ ] Test the program after every AI change

## First five minutes

1. Make a folder: `my-first-ai-code`
2. Open it in VS Code (or another free editor)
3. Create `greet.py`
4. Ask your assistant: "Write a Python program that asks for my name and prints a greeting. Explain how to run it."
5. Save, then run: `python greet.py`

## Where to go next

- Free editors → docs/free-editors.md
- AI coding assistants → docs/ai-assistants.md
- Prompts → docs/prompts.md
- Staying in control → docs/staying-in-control.md

---

*Produced by Asdale Dynamics, LLC — beginner-friendly AI education, books, and guides.*
*Copyright (c) 2026 Asdale Dynamics, LLC. Free to share and print.*
