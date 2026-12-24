# Write emergency evacuation instructions is not a prompt, it is a wish

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/vague-prompt-vs-concert-hall-evacuation

In short: Aditi Godbole (SAP) at Conf42 Prompt Engineering 2024 on structuring prompts as context, task, format, examples and constraints, then testing them

Ask a model to write emergency evacuation instructions and you get a poster for no building in particular. Aditi Godbole, who works in data science, AI and ML at SAP, used her Conf42 Prompt Engineering 2024 talk to show the fix: a five-part prompt structure, a before-and-after rewrite for a 1,000-seat concert venue, and a checklist for validating prompts once they work.

This is a compact, well-organised introduction, around twenty minutes. If your team writes prompts by trial, error and vibes, it is a good shared vocabulary to hand them.

## Why bother engineering a prompt at all?

She gives four reasons: more accurate and relevant answers, less time and compute spent, lower cost on commercial AI services, and less risk from bias and hallucination. Her framing of the discipline is the line worth keeping. Aditi Godbole said at Conf42 Prompt Engineering 2024: "Think of it as learning to speak the language that bridges human intent and AI capability."

The challenges are the familiar five: ambiguity, bias steered by wording and training data, context dependency (a small change in phrasing changes the answer), token and character limits, and inconsistency across similar queries.

## Context, task, format, examples, constraints

Before writing anything, she asks five questions: what is the purpose and who is the audience, what context does the model need, what are the constraints and the model's limits, what format should the answer take, and what safety considerations apply.

The structure that follows is the core of the talk. Start with relevant context, state the task, specify the format, add examples when they help, and finish with constraints. Her best practices are short: clear and direct instructions, iterative refinement, testing for bias and sensitivity, and context that narrows the scope.

## The online store rewrite

The first worked example starts with a store owner asking how to improve customer satisfaction. She points out what is missing: which areas matter, how many suggestions, quick tips or deep strategies, and what size of store. The improved prompt, from her slides:

> Provide 5 actionable strategies to improve customer satisfaction for a small online retail business. Focus on areas such as customer service, website usability, and post-purchase follow-up. Keep recommendations concise and achievable for a small team.

Every phrase does a job. Small retail business tells the model the team has limited resources; five concise strategies sets the shape of the answer; the three focus areas stop it wandering into pricing or branding.

## Same model, much better evacuation plan

The second example is the memorable one. The vague version produces generic text that ignores emergency types, languages and accessibility. The improved prompt specifies a 1,000-seat concert venue with three floors and six exits, fire, medical and security scenarios, instructions for disabled patrons, staff roles, a digital display format with at most three bullet points per section, universal emergency symbols, multiple language indicators, assembly points and an authoritative but calm tone.

The result has separate instructions per emergency type, assembly points, mobility assistance and a staff breakdown. The lesson is not that long prompts win; it is that the prompt should carry the facts the model cannot guess.

## When the prompt works, test it anyway

The second half covers technique and verification. The advanced toolbox: chain of thought for multi-step reasoning, role assignment, few-shot examples, system instructions, if-then conditional prompts, and temperature to trade creativity for factual answers.

Her pitfalls cut both ways. Overcomplication dilutes the main point as surely as vagueness does, and assuming the model has background knowledge you never provided is the classic trap. Ignored constraints, from character limits to ethical boundaries, round out the list.

Then validation: an accuracy check, a task completion check, relevance, a bias review, consistency testing (repeat the prompt and see whether quality holds), and testing with real users. That last step is where most internal prompt libraries never go, and it is the one that tells you whether the prompt works for the people using it.

## Who should watch

People new to prompt engineering, and leads who want a structure their team can agree on. Experienced practitioners will know the techniques but may still borrow the validation checklist.

## Related Conf42 talks

- Dan Cleary on [prompt engineering, simplified](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified) at the same event.
- Charlie Reynolds on [the science and art of prompt engineering](https://www.conf42.com/Prompt_Engineering_2024_Charlie_Reynolds_promptengineering_science_art).
- Tomas Fernandez on [testing LLM applications](https://www.conf42.com/Prompt_Engineering_2024_Tomas_Fernandez_llm_testing_applications).

[Watch Aditi Godbole's talk](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices)

[Watch the talk on YouTube](https://youtu.be/EspiJdWdB8M).

## Watch the talk

[Prompt Engineering: Challenges, Considerations, and Best Practices](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
