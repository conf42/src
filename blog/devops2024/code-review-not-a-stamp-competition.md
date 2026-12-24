# Code review is not a stamp competition

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/code-review-not-a-stamp-competition

In short: Israel Heringer (Meta) at Conf42 DevOps 2024 on efficient code reviews that fit the team, code and goals, automate the trivia and skip the gatekeeper

Send a ten-line pull request and get ten comments; send 500 lines and get "looks good to me". At Conf42 DevOps 2024, Israel Heringer, Software Engineer at Meta, used that familiar joke to open [a talk on efficient code reviews](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase), and his answer is less about reviewer heroics and more about shaping the process around the team, the code and what you want reviews to achieve.

It's a short, process-level talk with no tooling pitch. Think of it as the checklist you wish someone had handed the team before the first review war.

## What is a code review for, and what isn't it?

He starts with the reasons everyone lists (finding bugs earlier, code quality, security, sharing knowledge, mentoring newer engineers, compliance) and then the ones nobody admits to. A code review is not for blaming or shaming someone's code, not a stage for showing off your engineering skills, and not about executing the code. It's reading, analysing and commenting so the change gets better.

There are three common approaches: pair programming, over-the-shoulder reviews and tool-assisted reviews (the pull request). Most of his advice targets the last, though nearly all of it transfers.

## Look inward before writing any rules

Before setting up a process, he asks three sets of questions.

- **The team**: seniority, familiarity with the code, whether people work alone or together, communication style, time zones.
- **The code**: coding standards, testability, the riskiest paths (his example is a bank's core banking feature that can't break in any way), legacy versus new.
- **The goals**: catching bugs, improving quality or test coverage, onboarding newcomers.

Goals shift over time, and he's fine with the review focus moving with them. What doesn't change, in his view, is that the practice is here to stay, not a temporary fix.

## Efficient is not the same as fast

"We are not trying to be fast. We are trying to be efficient," Israel Heringer said at Conf42 DevOps 2024. That means actually reading the code instead of skimming it, and treating reviews as something other than a stamp competition; the reviewer who did 200 reviews this month has proved nothing about whether the team got better.

Comments should be clear and actionable. "This doesn't look good" with no alternative or pointer to a practice doesn't improve the code, it just creates friction. Focus on what matters for the context: functionality first, then design and complexity (is it over-engineered?), tests and evidence, then style, consistency and naming. Be explicit when nitpicking: prefix with `nit` so the author knows it's optional and the back-and-forth stays short.

And automate whatever can be automated. Auto-formatters, linters and CI warnings exist for almost every language. He recalls a project years ago where pull requests went back for tabs instead of spaces, which is not a good use of a human.

## The author has homework too

Code review is a team effort, not a solo duty for the reviewer. Write code for the people who will read it, since code is read more often than written. Split big changes into smaller, meaningful ones, because a large change is slower to review and harder to iterate on. Attach the test runs or other evidence. And reviewers: drop the bossy tone. "Have you considered..." lands better than "you should have".

## How do you introduce reviews without killing autonomy?

The closing section is the most practical. Avoid the gatekeeper, the one person who, intentionally or not, has to approve everything; it's bad for them and for the team. Map the exceptions before you need them: if every change needs an approval, what does the on-call engineer do at night with nobody around to approve the fix? Reviews should be part of shipping, not a high-friction checkpoint.

Encourage open discussion with no finger-pointing, review the pain points, iterate, and recognise people who give good reviews. If the team can't absorb it all at once, start small: selected projects, only the critical code paths, randomly sampled reviews, or even non-blocking reviews where a change may land after a few days without one.

## Who should watch

Tech leads setting up or repairing a review process, and anyone whose team argues more about reviews than about the code. Senior engineers won't hear much new, but the context questions and the unblocking ideas are a good template for a team retro.

## Related Conf42 talks

- Victor Rentea on [code review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review) at Conf42 Enterprise Software 2021.
- German Urikh's [code review tips](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_German_Urikh_code_review_tips) at Conf42 SRE 2024.
- Prakash Raj Ojha on [code review automation](https://www.conf42.com/Incident_Management_2024_Prakash_Raj_Ojha_33_code_review_automation) at Conf42 Incident Management 2024.

[Watch the talk on YouTube](https://youtu.be/pKMhlmddYXY).

## Watch the talk

[Mastering Efficient Code Reviews: A Path to Superior Codebase](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
