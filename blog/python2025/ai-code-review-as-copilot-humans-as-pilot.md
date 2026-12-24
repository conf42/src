# AI code review works as the co-pilot, with a human still flying

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ai-code-review-as-copilot-humans-as-pilot

In short: Shubham Singh at Conf42 Python 2025 on how AI code review combines static and dynamic analysis, rules and LLMs, and why it still needs human context.

Everyone who has opened a pull request knows the ritual: submit, cross your fingers, hope the reviewer is in a good mood. At Conf42 Python 2025, [Shubham Singh](https://www.conf42.com/Python_2025_Shubham_Singh_ai_code_review), a freelance developer who has sat on both sides of open source review, explained how AI review tools work under the hood, what they are good at, and why his rule is that AI is the co-pilot and the human is the pilot.

It is an overview for developers starting to use AI reviewers, not a tool benchmark, and it is refreshingly frank about false positives.

## Review is detective work, and detectives get tired

Singh's framing of the problem comes from experience as both contributor and maintainer. Traditional review means scanning hundreds of lines for hidden bugs, bad logic and security issues. It is slow, human reviewers get tired, and tired reviewers give inconsistent feedback. Waiting for that feedback also stalls development: you submit, wait, fix, wait again.

AI review promises instant first-pass feedback that goes beyond syntax, judging whether code will run efficiently in the context of the legacy code around it, so humans spend their attention on the parts that matter.

## Four engines behind one comment

The most useful section breaks an AI reviewer into four components:

- **Static analysis**: checking code without running it, for style errors, security flaws and performance issues. The aim is to catch problems before they become disasters.
- **Dynamic analysis**: running the code to catch memory leaks, performance bottlenecks and security exploits that only show up at runtime.
- **Rule-based systems**: the organisation's or maintainers' coding guidelines, enforced consistently, like a strict teacher for your pull requests.
- **LLMs and NLP**: the layer that reads code the way a human would, recognises patterns, suggests improvements and sometimes rewrites code. His shorthand is a senior engineer who is available around the clock and never gets tired.

The point of separating them is that each fails differently, which matters when you decide how much to trust a given comment.

## Where it goes wrong

Singh is specific about the limits. AI lacks human judgement on design and creativity. His own example: he wrote a SQL query purely for testing and the AI reviewer flagged it as a security flaw, because it had no idea the code would never reach production. That is the classic false positive, and false negatives exist too. The fix he recommends is context: tell the tool what the code is for, through prompts or files, because it doesn't understand business logic on its own.

He also points out that AI is trained on code people have already written, so its suggestions can be monotonous, while humans can come up with solutions that are more maintainable and more creative. Humans should validate AI suggestions, and re-check anything the tool flagged unnecessarily.

## Co-pilot, pilot, and a short tool list

The division of labour he proposes: AI handles scalable first-pass review, common bugs and refactoring suggestions; humans own business logic, history (why this code was written this way and has stayed so long) and company policy. Tools he mentions as favourites include GitHub Copilot and CodeRabbit, a GitHub plugin that reviews code before it merges, and he suggests integrating them into existing development workflows rather than treating them as a separate step.

## Who should watch

Developers and maintainers about to add an AI reviewer to their repositories, and team leads writing the policy for how those comments should be treated. People already tuning review bots across many repos will want something deeper.

## Related Conf42 talks

- [From Prompts to Review Harnesses: Scaling AI Code Reviews Across 70+ Software Projects](https://www.conf42.com/AI_Agents_2026_Guido_Scheffler_code_review_harness) by Guido Scheffler of CGI at Conf42 AI Agents 2026, the same question at fleet scale.
- [AI-Driven Code Review and Quality Assurance](https://www.conf42.com/Incident_Management_2024_Prakash_Raj_Ojha_33_code_review_automation) by Prakash Raj Ojha of BNY at Conf42 Incident Management 2024.
- [The Perfect Code Review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review) by Victor Rentea at Conf42 Enterprise Software 2021, for the human half of the job.

[Watch Shubham Singh's talk](https://www.conf42.com/Python_2025_Shubham_Singh_ai_code_review) or the [YouTube recording](https://youtu.be/q3J_RNmMMBo).

## Watch the talk

[Not Just Syntax: How AI is Changing Code Review](https://www.conf42.com/Python_2025_Shubham_Singh_ai_code_review) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
