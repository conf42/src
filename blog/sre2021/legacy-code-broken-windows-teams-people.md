# Legacy code is code without tests, and the windows break in three places

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/legacy-code-broken-windows-teams-people

In short: Dmitry Vinnik (Facebook) at Conf42 Site Reliability Engineering 2021 on fixing legacy systems with approval tests, domain-driven design and less stress

A broken window nobody fixes invites the next one, and a legacy module nobody tests invites the next shortcut. At Conf42 Site Reliability Engineering 2021, Dmitry Vinnik, Developer Advocate on the Facebook open source team, applies broken windows theory to software in three layers: the code, the team that works on it, and the individual engineer, who breaks too if the first two stay broken.

## What makes code legacy, and should you fix it at all?

He takes Michael Feathers' definition. Dmitry Vinnik said at Conf42 Site Reliability Engineering 2021: "Legacy code, if you were to define it, is simply code without tests." That sets up the catch-22: legacy code is rarely testable without refactoring, and refactoring without tests risks changing behaviour, which is the one thing users care about. They don't care that you moved a button; they care that login still works.

So his first answer to whether to fix it is the contractor's: it depends. Weigh the cost of transition against the return, avoid the popularity contest of rewriting for every new framework, and always put doing nothing on the list of options. When you do touch it (a feature, a bug fix, an optimisation), that is the moment to change its legacy status. His rules: no Chia Pet pattern of bolting code onto the side just to make it testable, avoid glue such as non-thread-safe singletons, keep changes single-goal rather than massive pull requests, and accept better over best. Find the seams, the units of behaviour users actually touch, and grow your toolbox (SOLID, delegation, builders).

The everyday code smells are the cracks: duplication, giant classes that ignore object orientation, YAGNI violations (delete it, source control remembers), and comments that restate a getter and rot. He leans on The Pragmatic Programmer and Martin Fowler's Refactoring, plus habits like minimal responsibilities, private by default, encapsulated collections, design by contract and Java's Optional instead of null.

## How do you preserve behaviour while you change it?

With characterisation tests built on domain-driven design: know the domain (taxes, accounting), dogfood the product and use the same names in code as the domain experts use out loud. He swaps the classic unit/integration/end-to-end pyramid for a domain-driven one:

- **Domain-enforcing unit tests,** written as an auditor would and as if it were your last day, using invariant and approval testing. His QuickTheories example claims adding two positive integers yields a positive integer, and the framework falsifies it after two examples by finding the overflow. Schema validation with a JSON schema validator fits here too.
- **Component approval tests:** text-based, snapshot and visual tests. His demo uses open source BackstopJS to screenshot a small app at tablet and phone sizes and diff the changes, with Applitools as the option for scale. It is approval testing because a human approves the baseline.
- **End-to-end task tests** that describe user tasks (enter username, enter password) via the screenplay pattern rather than individual clicks via page objects, split by user dimension: Protractor for the web client, REST Assured for APIs.

## Why are the teams part of the problem?

Conway's law: lots of untested, unowned code usually mirrors silos. The team-level pitfalls are one-size-fits-all, dogmatism, and design stagnation (someone else wrote it, don't touch it). His remedies: ubiquitous language across engineers, tests and domain experts, bounded contexts (sales and support need different fields for the same customer), a context map kept current as documentation, and design with an expiry date, like a note to re-evaluate a function in a couple of years. On communication he prefers asynchronous pings over surprise calls, response time over reach time, faces over avatars, and the art of unsent letters before replying angrily.

## And the engineer?

The last third is about stress. Short-term stress has a purpose; long-term stress must go. He recommends a single place for notes, distraction-free phones kept at arm's length, noise control, library rules and office hours for the legacy expert. His arithmetic on overwork is blunt. Dmitry Vinnik said at Conf42 Site Reliability Engineering 2021: "You have 100% to spare." Give 150% today and you have 50% tomorrow.

## Who should watch

Engineers inheriting an untested system, and leads trying to stop a codebase from sliding. The testing section is the densest; the team and stress sections are broader advice that will land differently depending on where you are.

## Related Conf42 talks

- Gil Zilberfeld on [TDD with legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) at Conf42 Python 2022.
- JJ Asghar on [migrating a monolith to cloud native](https://www.conf42.com/Site_Reliability_Engineering_2021_JJ_Asghar_migrating_monolith_cloudnative_stumbling_blocks) at the same event.
- Sylvain Kalache on [burnout and on-call in SRE](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre).

[Watch Dmitry Vinnik's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Dmitry_Vinnik_broken_windows_legacy_systems__poor_quality_gaps)

[Watch the talk on YouTube](https://youtu.be/tCT-LSbF-uU).

## Watch the talk

[Fixing Broken Windows: Dealing with Legacy Systems, Poor Quality and Gaps](https://www.conf42.com/Site_Reliability_Engineering_2021_Dmitry_Vinnik_broken_windows_legacy_systems__poor_quality_gaps) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
