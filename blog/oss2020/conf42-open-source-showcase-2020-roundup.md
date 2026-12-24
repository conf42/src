# Conf42 Open Source Showcase 2020: small projects, sharp opinions

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/conf42-open-source-showcase-2020-roundup

In short: Conf42 Open Source Showcase 2020 roundup - FastAPI, CryptPad, XWiki and ActivityPub, Webiny, chezmoi, and two talks on cloud misconfiguration

Conf42 Open Source Showcase 2020 ran online on June 25, 2020, with seven talks. The brief was simple: maintainers show their project, explain the problem it exists to solve, and demo it. What came out was a day of opinionated tools, each one built by people who got annoyed enough at something to write software about it: API boilerplate, servers that can read your documents, dotfiles that drift, and cloud accounts that are wide open without anyone noticing.

Every talk is on the [Conf42 Open Source Showcase 2020 event page](https://www.conf42.com/oss2020) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrAzkZgOeIskfRNhPGwln9pM).

## Let the types do the work

[Sebastián Ramírez](https://www.conf42.com/Open_Source_Showcase_2020_Sebastin_Ramrez_cryptpad_collaboration_suite), the creator of FastAPI, showed what you get when standard Python type hints carry the whole API contract. Declare a parameter as a boolean and FastAPI reads it from the query string, converts it, validates it and documents it in the OpenAPI interface that comes with every app, and your editor autocompletes it on top. His running theme was that you write less code and get more of the boring parts for free. He also had sensible advice on restraint: required query parameters are possible, but keep them rare, and use the dependency injection system for authentication and database sessions only where it actually makes sense.

[Sven Al Hamad](https://www.conf42.com/Open_Source_Showcase_2020_Sven_Al_Hamad_fastapi_webframework) of Webiny made the case for a framework on the serverless side. Webiny is written entirely in JavaScript, with React on the front end, and ships ready-made apps, an admin UI built from reusable components and a deploy story. He leaned on an O'Reilly survey of organisations that hadn't adopted serverless: the top obstacle was educating current staff, which is the gap a framework with opinions tries to close.

## Privacy by architecture, federation by protocol

Two talks came from XWiki SAS. [Ludovic Dubost](https://www.conf42.com/Open_Source_Showcase_2020_Ludovic_Dubost_cloud_security_hacker), its CEO, presented CryptPad, an end-to-end encrypted collaboration suite. The trick is that real-time collaborative editing happens entirely in the browser, and the server only stores encrypted data. Usernames and passwords never leave your computer; a key derived from them opens your encrypted drive, and the documents, titles and tags are encrypted too. The flip side is spelled out honestly: lose your password and the people hosting the CryptPad instance can't recover your data.

[Clément Aubin](https://www.conf42.com/Open_Source_Showcase_2020_Clment_Aubin_webiny_serverless_full_stack) connected XWiki, a structured wiki with around 700 community extensions, to ActivityPub, the federated social protocol that became a W3C recommendation in early 2018. The integration, funded by the NLnet foundation, lets a wiki follow and notify other federated platforms, so knowledge management stops being an island.

## Your dotfiles, everywhere, minus the secrets

[Tom Payne](https://www.conf42.com/Open_Source_Showcase_2020_Tom_Payne_chezmoi_dotfiles_manager) had ten minutes to justify yet another dotfile manager and did it with a live demo on a freshly installed Mac mini. chezmoi keeps your configuration in a git repo, templates the differences between machines, runs on Linux, macOS and Windows, and pulls secrets from password managers such as LastPass, 1Password or the keychain instead of committing them. His favourite property is the boring one: "your home secrets don't get checked out on your work machine and your work secrets don't get checked out on your home machine," Tom Payne said at Conf42 Open Source Showcase 2020.

## The cloud breach you already have

[Josh Stella](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_activitypup_xwiki), CTO and co-founder of Fugue, gave two talks, and both started from the same uncomfortable place: misconfiguration, not zero-days, is the main way into cloud accounts. In the first he broke into one of his own cloud accounts and pulled data out of it, to show that attackers now scan for misconfigured resources automatically rather than picking a target first. Network monitors on your endpoints won't see it. Quoting a survey where 84% of respondents worried a breach had already happened without their knowledge, he was blunt: "You should be in that 84%, you should believe that this has happened to you, because it quite possibly has," Josh Stella said at Conf42 Open Source Showcase 2020.

His [second talk](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_cloud_security__open_policy_agent_opa) was the remedy: Open Policy Agent as policy as code. He cited Gartner's view that nearly all successful attacks on cloud services come from customer misconfiguration, mismanagement and mistakes, then walked through getting started with OPA so that misconfigured resources are caught before deployment rather than found by someone else afterwards. Infrastructure that mutates every day needs checks that run every day too.

## Sponsors and what came next

Thanks to gold sponsor [Lightstep](https://lightstep.com) and silver sponsor [MayaData](https://mayadata.io).

Two months later Conf42 moved on to [Conf42 Site Reliability Engineering 2020](https://www.conf42.com/sre2020), where several of the same worries, chaos, security and who owns what in production, got a full day of their own.
