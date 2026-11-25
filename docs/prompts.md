# Prompts That Help

A prompt is what you type to ask an AI assistant for help. Good prompts get you better code. This chapter gives you copy-and-paste prompts for common beginner tasks.

## How to write a good prompt

- **Be specific.** Say what you want the program to do, not just what language to use.
- **Say what you know.** Mention your operating system, editor, and experience level ("I am a beginner on Windows").
- **Ask for an explanation.** Say "explain each line" if you want to learn as you go.
- **Ask for one thing at a time.** Small requests give smaller, easier-to-review answers.

## Copy-and-paste prompts

### Write a first program

> Write a simple Python program that asks for my name and prints a greeting. Explain each line. Assume I am a complete beginner running this on Windows.

### Turn a plain-language idea into code

> I want a program that reads a list of expenses from a file and prints the total. Write it in Python, show me how to create the input file, and explain how to run it.

### Fix an error message

> I ran this Python code and got this error:
>
> [paste your error message here]
>
> Here is my code:
>
> [paste your code here]
>
> Explain what went wrong and give me a corrected version.

### Explain code you do not understand

> Explain this code line by line in plain English. Tell me what each part does and whether there is anything I should be careful about:

> [paste the code here]

### Make code smaller or simpler

> This program works, but it is long. Rewrite it to be shorter and easier to read, without changing what it does:

> [paste the code here]

### Add comments to code

> Add clear comments to every function and important line in this code:

> [paste the code here]

### Write a test for your code

> Write a short Python test that checks this function works correctly. Show me how to run the test:

> [paste your code here]

## Prompting tips for beginners

| Instead of... | Try... |
|---|---|
| "Write code" | "Write a Python program that does X. Explain each line." |
| "Fix this" | "This gives error Y. Here is my code. Explain the error and fix it." |
| "Make it better" | "Rewrite this to be shorter and easier to read without changing what it does." |

## Stay safe with prompts

- Do not paste passwords, API keys, or personal information into an AI assistant.
- If you are using a cloud-based assistant, assume anything you type could be seen by the service provider.
- If you want full privacy, use a local model with Ollama (see the AI assistants chapter).

## Your first prompt (try it now)

Open your editor, create a file named `greet.py`, and ask your assistant:

> Write a Python program in a file called greet.py that asks the user for their name and prints "Hello, [name]!" Explain how to save and run the file.

Copy the assistant's answer into `greet.py`, save it, and run it:

```
python greet.py
```

If you do not have Python installed, download it from python.org (free) or ask your assistant "how do I install Python on [Windows/Mac/Linux]?"

---

*Produced by Asdale Dynamics, LLC — beginner-friendly AI education, books, and guides. Copyright (c) 2026 Asdale Dynamics, LLC.*
