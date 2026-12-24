# A do-it-yourself agent built from Fabric, GPTScript and fzf

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/gptscript-fabric-agents-from-the-terminal

In short: Piotr Zaniewski (Loft Labs) at Conf42 Prompt Engineering 2024 on turning prompts into terminal automation with Fabric patterns, GPTScript tools and vipe.

If your favourite IDE is a terminal and your hobby is tweaking dotfiles, this one is for you. At Conf42 Prompt Engineering 2024, Piotr Zaniewski, Head of Engineering Enablement at Loft Labs, showed how he turned prompts into command-line automation: Daniel Miessler's open-source Fabric as a library of reusable prompts, GPTScript for agent-style scripts with real tools, and a handful of Unix classics gluing them into a quasi-agentic workflow without a Python agent framework in sight.

## Why the command line?

His argument is simple: CLI workflows are the easiest to automate, so wiring LLMs into them is the best bang for the buck. Text in, text out, pipes everywhere.

Before automation, he shows three ways to write prompts faster: Anthropic's prompt generator in the Claude console, Fabric's improve-prompt pattern (echo a one-line idea, pipe it into Fabric), and plain text expansion. He keeps prompt snippets in AutoKey on Linux and types an abbreviation to drop, say, his conversation-summary prompt into any text box.

## What does Fabric add?

Fabric calls prompts patterns. Each pattern is a folder with a system.md Markdown file; you can write your own (his scripter pattern writes bash scripts for him) and share them in a Git repo. Patterns are modular: the output of one can be piped into the next.

Stock Fabric makes you choose the chain up front, though, and picking a pattern is not interactive. So he wrapped it:

- **fzf** to fuzzy-pick a pattern, with the pattern's prompt shown in the preview.
- **vipe** from moreutils, which opens an editor in the middle of a pipe so you can edit text before it flows on.
- **Neovim** as that editor, for multi-line input and for pulling in the output of shell commands.
- **Fabric sessions**, so a multi-step exchange keeps its chat history.

The demo is a nice loop. He picks the scripter pattern and asks for a system-info script; the model asks what details he wants; he answers in the Neovim buffer; then he pipes the script to a tester pattern that runs ShellCheck and suggests fixes; then back to scripter with the feedback. The final script runs on his Pop!_OS machine and prints the host details. The model behind it was GPT-4.

## Where does GPTScript fit?

GPTScript comes from Acorn, the team behind earlier cloud-native tools including Rancher. Where Fabric is all about prompts, GPTScript is about scripting agentic workflows: a file with a small header (name, description, tools, chat mode) and a natural-language body, plus tools that can be local CLIs, APIs or inline scripts.

His weather assistant is a few lines: a prompt to interpret the weather and suggest clothes and activities, and an inline bash tool that curls wttr.in. Python scripts and Go binaries work as tools too.

The fun part is combining them. Treat Fabric as a repository of prompts that GPTScript can use as a tool, and GPTScript picks the right pattern from your request. Asked to summarise something briefly, it suggested summarize, a five-sentence summary or summarize_micro, then piped the request into Fabric itself.

## Best practices from a heavy user

- Clear, concise prompts, with sections separated by Markdown headers or XML tags.
- More, smaller prompts strung together beat one huge prompt.
- Document the process, not just the prompts, or you forget why a prompt exists.
- Keep scripts simple, handle errors (non-deterministic output is now part of your pipeline), and keep these fast-moving tools updated; skipping updates bit him a few times.

His warning about AI-generated code is the most quotable bit. "Resist the temptation to let AI completely generate everything for you," Piotr Zaniewski said at Conf42 Prompt Engineering 2024. He tells the story of handing a change to an LLM, falling down a rabbit hole, and realising the fix he actually wanted was three lines he could have written himself.

## Who should watch

Terminal-first engineers, SREs and platform folks who want LLMs in their pipes rather than in a browser tab. It is a hands-on demo talk; the scripts from the demos are public on his GitHub.

## Related Conf42 talks

- Batandwa Mgutsi of BBD on [orchestrating super agents](https://www.conf42.com/Prompt_Engineering_2024_Batandwa_Mgutsi_ai_orchestration_superagents).
- Tim Spann of Zilliz on [codeless generative AI pipelines and prompt automation](https://www.conf42.com/Prompt_Engineering_2024_Tim_Spann_codeless_ai_automation).
- Dan Cleary of PromptHub compares [prompt generators and meta prompting](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified).

[Watch Piotr Zaniewski's talk](https://www.conf42.com/Prompt_Engineering_2024_Piotr_Zaniewski_gptscript_automation_fabric)

[Watch the talk on YouTube](https://youtu.be/_52VVf9ZBMA).

## Watch the talk

[From Prompts to Automation: GPTScript and Fabric](https://www.conf42.com/Prompt_Engineering_2024_Piotr_Zaniewski_gptscript_automation_fabric) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
