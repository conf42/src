# The best code is no code, and other rules for a calm codebase

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/best-code-is-no-code-sustainable-development

In short: Denis Ermakov of Techflow at Conf42 DevOps 2025 treats coding as communication and argues for less code, fewer libraries and a definition of done in CI.

A copyright year in a footer can grow into a bug you wrote yourself. At Conf42 DevOps 2025, [Denis Ermakov](https://www.conf42.com/DevOps_2025_Denis_Ermakov_coding_sustainable_development), Lead Software Engineer at Techflow, built a whole talk on one premise: coding is communication, communication causes problems, so the most sustainable code is the code you never write. Then he live-coded the proof.

It's a funny, opinionated talk with demos rather than slides full of principles. Engineers who have argued about the testing pyramid will enjoy it most.

## Coding is a relentless choice between bad and worse

Ermakov's framing is that every day is thousands of small trade-offs: microservices or monolith, server or client rendering, time or space complexity. If code is just words translating business requirements for a machine, then all the usual failures of communication apply. Hence his first corollary: the best code is no code.

The footer demo makes it concrete. Hard-code the year. A newbie engineer worries about New Year, so the year becomes dynamic. Then someone wants a start year, which produces "2025–2025" and needs a fix. Finally you notice there was no problem to begin with. Nobody loses anything if the footer says less.

The GitHub Actions demo goes further. A simple lint-build-deploy workflow posts to Telegram. Then it gains a revert on failure. Then, since the previous commit might also be broken, a loop that reverts and rebuilds until it finds a healthy commit. His advice on betting against a possibly infinite loop in CI: he's played that game and lost. Just fix the commit.

## The best library is no library

Second corollary. His example formats a duration in milliseconds into days, hours, minutes or seconds. The tempting move is to pull in Moment.js because dates are awkward. His rewrite uses plain division with well-named variables, the same number of lines, and drops roughly 145 KB of dependency. The lesson isn't to ban libraries. Good naming often solves what a library was imported for.

## If you need words, code them

Third and fourth corollaries: style agreements belong in linters and formatters committed to the repo, not in a Confluence page about tab widths. And foster a team dictionary in the README, starting with what "done" means. His sample definition of done for a user story lists unit, integration and end-to-end test coverage targets, generated documentation (he uses TypeDoc with Copilot-written comments), a video link for the product owner, and the product owner's approval. Then wire those checks into GitHub Actions so done is something CI verifies.

He also takes a swing at the testing pyramid, suggesting one end-to-end test is worth more than a mountain of unit tests and mocks. Expect disagreement in the comments.

## Short feedback loops and boring routines

The last section is about people. Replace a once-a-day review by the smartest person in the room with daily pair or mob sessions. Pick a system of principles (Agile, Scrum, Kanban, anything) and follow it entirely, not selectively. Build small routines and stick to them. His homework: remove one library from your app today, drop one backlog item next sprint, and automate your definition of done.

## Who should watch

Developers and tech leads drowning in incidental complexity, and anyone who needs ammunition for deleting code in review.

## Related Conf42 talks

- [Karan Balkar on clean code](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code) at Conf42 JavaScript 2021
- [Giulio Vian on whether technical debt is the right metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update) at Conf42 DevSecOps 2022
- [Natalie Lunbeck on running end-to-end tests before merge](https://www.conf42.com/DevOps_2024_Natalie_Lunbeck_e2e_test_merge) at Conf42 DevOps 2024

[Watch Denis Ermakov's talk](https://www.conf42.com/DevOps_2025_Denis_Ermakov_coding_sustainable_development)

[Watch the talk on YouTube](https://youtu.be/-p6PHr7ZUxU).

## Watch the talk

[Practical Coding Principles for Sustainable Development](https://www.conf42.com/DevOps_2025_Denis_Ermakov_coding_sustainable_development) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
