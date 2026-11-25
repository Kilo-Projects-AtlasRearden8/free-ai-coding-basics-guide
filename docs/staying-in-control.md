# Staying in Control

AI coding assistants are helpful, but they are not perfect. They can write code that looks right but has bugs, security issues, or behavior you did not ask for. This chapter shows how to stay in control of your code.

## 1. Read the code before you run it

Never run code from an AI assistant without reading it first. Ask yourself:

- What does this program do, step by step?
- Does it read or write files I do not want it to touch?
- Does it connect to the internet?
- Do I understand every line?

If something is unclear, paste the code back to the assistant and ask: "Explain this line by line."

## 2. Test in a safe folder

Keep your experiments in a dedicated folder (like `my-first-ai-code`) away from important documents. AI-generated code should be treated as a draft until you have tested it yourself.

## 3. Use version control (Git)

Git saves snapshots of your work so you can undo mistakes. It is free and built into most editors.

**Quick start:**
1. In your editor, open the terminal.
2. Run these commands inside your project folder:
   ```
   git init
   git add .
   git commit -m "start my project"
   ```
3. Before asking the AI to make big changes, commit again:
   ```
   git add .
   git commit -m "before AI changes"
   ```
4. If the AI breaks something, undo it:
   ```
   git checkout -- .
   ```

Git is covered more fully in the Asdale Dynamics GitHub guide. For now, just know that committing before big AI changes gives you an undo button.

## 4. Review every AI change

When an assistant suggests changes:

- Look at what it added, changed, and deleted.
- Run the program to confirm it still works.
- If you do not like a change, reject it or undo it with Git.

You are the editor. The AI is the assistant.

## 5. Keep backups

Copy your project folder to a USB drive or another location once in a while. Git is great for tracking changes, but a separate copy protects you against computer failure.

## 6. Know the limits

- AI can hallucinate (invent functions or libraries that do not exist). If a program does not run, check that the tools it uses are real.
- AI does not know your computer or your files unless you show them.
- AI is not a substitute for learning. Read the explanations it gives you.

## Quick safety checklist

Before you run AI-generated code:

- [ ] I read the code and understand what it does
- [ ] It does not touch files or folders I want to protect
- [ ] I committed my work in Git first (so I can undo)
- [ ] I tested it and it does what I expect
- [ ] I did not paste passwords, API keys, or personal data into the assistant

---

*Produced by Asdale Dynamics, LLC — beginner-friendly AI education, books, and guides. Copyright (c) 2026 Asdale Dynamics, LLC.*
