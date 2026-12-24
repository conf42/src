# Nobody changed your code, and your LLM app still broke

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/llm-behavioral-regression-testing

In short: Anwar Khan (John Deere) at Conf42 Chaos Engineering 2026 on catching silent LLM behaviour changes with golden cases, eight-run gates and a nightly judge.

Chaos engineering normally means breaking your own system on purpose. At Conf42 Chaos Engineering 2026, Anwar Khan, Senior Staff Software Engineer at John Deere, turned it around for LLM apps: the model behind your app is a dependency you don't own, its provider runs the experiment on you without warning, and the fix is a test that runs every critical case eight times and fails the build on a single miss.

## Monday says no, Thursday says yes

Anwar's example is a refund assistant. On Monday it correctly tells a customer that a sale item can only be returned within fourteen days. On Thursday it confidently says thirty. Nothing was deployed, every test passed, and finance is unhappy. His rule: "Test the behavior, not just the code."

Why does it happen? Your code is only one of the things that decide the answer. A model alias can move to a newer snapshot, someone edits the prompt template on a Friday, retrieval gets new chunks or a new embedding model, another team changes a tool schema, and the provider changes things you never see. A unit test checks code, and none of those five live there.

## Why is one green run worthless?

If the bot gets the sale item wrong three times out of ten, a single run passes 70% of the time. Run it eight times and require all eight to pass, and you miss the bug only about six percent of the time (0.7 to the power of eight). Anwar's line is that it worked once is the new work on my machine. He also reminds us that "temperature zero is just a mode, not a guarantee", and he points out that even the model builders get caught: an April 2025 GPT-4o update that made the model too agreeable passed offline evals and an A/B test and stayed live for three days, and an August 2025 routing bug hit 16% of Claude Sonnet 4 requests without the evals noticing.

## The four-step method

1. **A golden suite**, built from real support tickets, plus the hard kinds: a question where the answer must be no, one the bot shouldn't answer, an action it must not take (a 2,400 refund without approval), and the same question reworded. He'd rather have twenty good cases than two hundred easy ones. They live as YAML next to the prompt in Git, so the support team can read and extend them.
2. **Layered grading, cheap first.** Must-include, must-not-include and forbidden-tool checks run on every pull request with no model calls. An LLM judge with a one-sentence rubric runs nightly, pinned to a dated snapshot from a different model family. A human reviews failures and judge/check disagreements weekly. String similarity is a trap: in his example the wrong answer scored 0.78 and the correct one reworded scored 0.25.
3. **Diff the two versions case by case**, eight runs each. In his simulated regression the average went from 100% to 88%, which sounds fine until you see the sale-item case missed three of eight runs and the big refund once. He sorts changes into confidently wrong, acts instead of asking, refuses what it used to answer, and the harmless fourth kind: shorter but still right.
4. **A gate.** A few lines of pytest: every critical case runs eight times and all eight must pass. In his demo the same broken candidate passed all four tests with one run each and failed three with eight.

For RAG he adds the "faithfulness trap": retrieval returns the thirty-day rule, the model faithfully repeats it, faithfulness scores high, and the missing sale-item rule only shows up in context recall, so alert on that per question, not on an average.

## Rhythms, game days and cost

The gate runs on every pull request that touches prompts, golden cases, retrieval, tools or the model lock file. The full suite and judge run nightly, so you know on Wednesday morning when the provider changed something on Tuesday night. Real production failures become new golden cases weekly. He also suggests game days for the model: run the suite on the next snapshot before the alias moves, force the gateway onto the fallback model on a calm day, and rebuild retrieval with new chunks and diff every answer. Pin snapshots, judges and eval library versions, and keep your evals as code, since provider calendars retire models and APIs.

On cost: the PR gate is only critical cases times eight, so thirty-two calls in his example. On flakiness: "if the test is flaky, the bot is flaky", and your users get that randomness one chat at a time.

## Who should watch

Anyone shipping an LLM feature with a provider-hosted model and a test strategy of trying five questions by hand. It's practical and Python-flavoured (pytest, DeepEval-style tests, RAGAS, a GitHub Actions file). Anwar's homework fits in an afternoon: write 20 golden cases from real tickets, run the critical ones eight times, and make one miss fail the build.

Related talks from the same event: [Your AI Agent Passed Every Eval. What Happens When a Tool Call Times Out?](https://www.conf42.com/Chaos_Engineering_2026_Moeez_Khan_agent_eval_tool) by Moeez Khan (AWS), [A Timeout Is Not a Failed Action](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg (Intuit), and [Your Monitors Approved Every Bad Fix](https://www.conf42.com/Chaos_Engineering_2026_Akshay_Sharma_agents_pipelines_monitors) by Akshay Sharma (Salesforce).

[Watch Anwar Khan's talk](https://www.conf42.com/Chaos_Engineering_2026_Anwar_Khan_llm_regression_testing) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/Rqq4cgt9OKw).

## Watch the talk

[Behavioral Regression Testing for LLM Systems: Chaos Engineering for a Dependency You Do Not Control](https://www.conf42.com/Chaos_Engineering_2026_Anwar_Khan_llm_regression_testing) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
