# A pregnancy app whose data lives in your own node, built by an agent

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/goose-builds-pregnancy-app-on-dwn

In short: Rizel Scarlett (TBD, Block) at Conf42 Prompt Engineering 2024 on using the Goose agent to build a pregnancy app on decentralized web nodes

Download a fertility app and, before anything else has happened, every feed you own starts selling you baby products. Rizel Scarlett, Staff Developer Advocate at TBD (Block), recorded her Conf42 Prompt Engineering 2024 talk at 35 weeks pregnant, and used it to build the alternative live: a pregnancy app whose data sits in a user-owned decentralized web node, written mostly by the Goose developer agent.

It is a short, cheerful demo talk, about 20 minutes, with a real point about privacy and a practical one about giving an agent context it cannot have learned.

## Who should own pregnancy data?

Her opening is personal. She decided to start a family, downloaded an app, and TikTok, Instagram Reels, Facebook, Target and YouTube all switched to motherhood ads. She notes how cruel that is for someone who has had a miscarriage and keeps being reminded by every app. Her answer to the question of who should own the data is simple: you.

Rizel Scarlett said at Conf42 Prompt Engineering 2024: "they don't really care that much for my privacy. this is nice to track, but it's also sharing my data with a ton of different, platforms."

## What is a decentralized web node?

Decentralized web nodes (DWNs) are open source personal data stores. Her mental model is an encrypted Dropbox the user owns. Access is controlled through protocols, JSON objects that declare who can create, read, write or query each type of record. In a chat example anyone can create a message but only the author and recipient can read it. For a pregnancy app that means the user decides whether a provider, a partner, parents or only herself can see each record.

## Goose is an agent, not a model

The building tool is Goose, Block's open source developer agent, running in the terminal and also in VS Code and IntelliJ. She is careful with definitions. Goose is not an LLM: you bring your own, whether that is GPT-4o, Claude Sonnet or Gemini. Goose sends your goal to the model, gets a plan back, shows you the plan, and executes it through shell commands.

She calls it semi-autonomous, and likes that. It pauses to check in before some commands, and that matters because models hallucinate. When a command fails, Goose asks the model for an updated plan (forgot to pin the React Testing Library version, say), tells you when something runs too long, and hands back commands that need your password. Her distinction between agents and automation is crisp: automation responds to a known situation with a predetermined recipe; an agent is given a goal and decides the actions.

## How do you prompt an agent about tech it has never seen?

The first demo is a warm-up: a collaborative real-time drawing app in Next.js. Goose plans canvas setup and a WebSocket backend and creates the files; she then shows a pre-made version, cooking-show style.

The interesting part is the second demo. DWNs are new, so neither the model nor Goose knows much about them. Her fix is a `.goosehints` file, into which she pasted the relevant parts of the DWN documentation, so the agent has the context in every session. Then she writes her own plan in a `plan.yaml`: a kickoff message (build a Next.js pregnancy due date calculator), and tasks such as creating the directory, installing Next, React and the Web5 API, and building a form for the first day of the last cycle. She starts the session with that plan and Goose works through it.

The result is plain but works. Enter April 4, 2024, and the app reports 30 weeks with a due date of Wednesday, January 8, 2025, and prints the record it wrote to the DWN, encoded data and record ID included, which is the proof that mattered. A more detailed version, styled with Vercel's v0, lets you sign in as self, provider or partner and track cycle dates and flow.

Her slides add the configuration side for those who want to try it: Goose profiles in `~/.config/goose/profiles.yaml` with a provider, a heavier processor model, a lighter accelerator model and a moderator setting, plus toolkits for files and shell, screenshots and GitHub.

## Who should watch

Developers curious about agentic coding tools who want to see the plan and hints workflow rather than a single chat prompt, and anyone building health or other sensitive apps who wants a different data ownership model. Expect a demo, not a security review of DWNs.

## Related Conf42 talks

- Rizel Scarlett on [JSON web tokens and mobile security](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security) at Conf42 JavaScript 2024.
- Batandwa Mgutsi on [AI orchestration and super agents](https://www.conf42.com/Prompt_Engineering_2024_Batandwa_Mgutsi_ai_orchestration_superagents) at the same event.
- Piotr Zaniewski on [GPTScript automation](https://www.conf42.com/Prompt_Engineering_2024_Piotr_Zaniewski_gptscript_automation_fabric) at the same event.

[Watch Rizel Scarlett's talk](https://www.conf42.com/Prompt_Engineering_2024_Rizel_Scarlett_pregnancy_ai_privacy)

[Watch the talk on YouTube](https://youtu.be/UTvxLEIWEpM).

## Watch the talk

[How I Prompted AI to Build a Pregnancy App I Could Trust](https://www.conf42.com/Prompt_Engineering_2024_Rizel_Scarlett_pregnancy_ai_privacy) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
