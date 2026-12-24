# Ten review comments will hurt even a ten-year veteran

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/code-review-without-emotional-damage

In short: German Urikh at Conf42 SRE 2024 on code review that catches bugs without wrecking morale, from comment tone to arguments

Code review is the one place where engineers grade each other in public, and most teams never discuss how to do it well. In a lightning talk at Conf42 SRE 2024, German Urikh, a Senior Software Engineer, argues that a review has two jobs, catching bugs and keeping the author productive, and that the second fails far more often than the first.

It is short and practical: no tooling pitch, just habits you can adopt on your next merge request.

## Why bother reviewing at all?

Urikh starts with the sceptic's question: reviewers could be writing features instead. His answer comes in three parts. More eyes on code means more chances to catch bugs, privacy and security issues before they turn into production downtime, regulator problems or lost customer trust. Review spreads best practices and code style across a project, and juniors learn approaches they did not know. And review stops unintended workflows: one developer should not be able to push to production and verify their own change, so review doubles as a security layer.

## Deep review or syntax pass: say which one you did

For a thorough review he checks out the author's branch locally, so the editor flags syntax errors and he can jump between files to keep the context. When it matters he books a calendar slot and puts on headphones.

The opposite mode is legitimate too. With several merge requests a day, a pass over syntax and obvious bugs may be all you have time for. The rule is to tell the author you skipped the business logic, so nobody mistakes your approval for a deep review.

## Adapt the comment to the person

His favourite tip. For a junior colleague, someone new to the project or a more sensitive person, he writes a polite request with the full reason: why the code was needed once and why it is not needed now. For a senior colleague who already has the context, a bare two-word note that it is not needed is enough, and they will ask if they want more. Same change, two comments, both correct for their reader.

## Too many comments trip the ego, even a seasoned one

Urikh has more than ten years of experience and still reacts badly to a wall of feedback. Receiving ten or more comments, he admits, "my first reaction is to, I don't know, to try to protect myself". His fix: keep only the most significant comments and move the rest offline.

He also asks reviewers to say when they like something. A one-line thank-you costs nothing. As German Urikh said at Conf42 SRE 2024, "happy developer means, after all, more productive developer, right?"

## Stop the comment ping-pong

A review thread is a public space, so a disagreement there feels like a public attack. Two rounds of replies in, the goal is no longer the code: "it eventually becomes a battle of egos, like whose comment is going to be the last?" Move it to Slack or a call, then leave a note on the thread, saying it was discussed offline, so later readers know a decision was made and whom to ask.

## Who should watch

Tech leads and senior engineers who review a lot, and anyone who has ever opened a merge request to find thirty comments. It is a lightning talk, so expect five minutes of habits, not a review framework.

## Related Conf42 talks

- Israel Heringer on [efficient code reviews in a large codebase](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase) at Conf42 DevOps 2024.
- Victor Rentea on [code review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review) at Conf42 Enterprise Software 2021.

[Watch German Urikh's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_German_Urikh_code_review_tips)

[Watch the talk on YouTube](https://youtu.be/wpgmR6j4cjI).

## Watch the talk

[Code Review: Best Practices, Tips or How To Not Drive Your Colleagues Into Depression With Your Comments](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_German_Urikh_code_review_tips) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
