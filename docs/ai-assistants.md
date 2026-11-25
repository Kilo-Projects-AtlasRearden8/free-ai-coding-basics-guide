# Free AI Coding Assistants

An AI coding assistant works inside your editor and helps you write code. It can generate programs, explain how code works, find bugs, and suggest fixes. Every assistant in this chapter has a strong free option, and several run entirely on your own computer.

## 1. Continue (free, works in VS Code and VSCodium)

Continue is a free, open-source AI coding extension. It lets you connect to free AI models, including models that run locally on your computer.

**Get it:** Install the Continue extension from the VS Code/VSCodium extensions marketplace.

**Best for:** Beginners who want to stay inside one editor and try different AI models, including local ones.

## 2. Aider (free, works in your terminal)

Aider is a free, open-source AI coding assistant that works in the command line. It edits files directly in your project folder and works with Git.

**Get it:** aider.chat

**Best for:** People comfortable with the terminal who want an AI that edits multiple files at once.

## 3. Cline / Roo Code (free, works in VS Code)

Cline (and its fork Roo Code) are free AI coding extensions for VS Code. They can read your files, write code, run commands, and help debug.

**Get it:** Install from the VS Code extensions marketplace.

**Best for:** Beginners who want an assistant that can act on your behalf, with your approval at each step.

## 4. Ollama + a local model (free, runs on your computer)

Ollama lets you run AI models entirely on your own computer. Nothing is sent to a cloud service. You pair Ollama with Continue or another assistant.

**Get it:** ollama.com

**Example (step by step):**
1. Install Ollama from ollama.com.
2. Open your terminal and run:
   ```
   ollama run codellama
   ```
   This downloads a free coding model (about 4 GB) and starts it.
3. Connect Continue (or another assistant) to your local Ollama model.
4. Ask the assistant to write code. Everything runs on your computer.

**Best for:** Privacy-focused users who want AI help without sending code to the internet.

## Free vs paid

All of the tools above have a free tier or are completely free. Some also offer paid plans with bigger models or higher limits. You do not need to pay anything to follow this guide.

## Connecting an assistant (example with Continue)

1. Open VS Code or VSCodium.
2. Open the Extensions view (the square icon on the left sidebar).
3. Search for "Continue" and install it.
4. Open the Continue panel and choose a free model (for example, a local Ollama model or a free cloud model listed in Continue).
5. Open a code file and type your question in the Continue chat panel.

You are now ready to write your first AI-assisted program. See the Prompts chapter for what to ask.

---

*Produced by Asdale Dynamics, LLC — beginner-friendly AI education, books, and guides. Copyright (c) 2026 Asdale Dynamics, LLC.*
