# Every new line of code is as risky as it was in 2016

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/every-line-as-risky-as-2016

In short: Jon Peck (GitHub) at Conf42 DevSecOps 2022 on developer-first security, with dependency, secret and CodeQL scanning before code reaches main

Years of AppSec spending have not made new code any safer. Jon Peck, Senior Manager of Enterprise Advocacy at GitHub, opened his Conf42 DevSecOps 2022 talk with that trend: vulnerabilities still grow linearly with lines of code. "In other words, every line of code written today still has the same risk of introducing a vulnerability as it did in 2016. More code, more problems." His answer is developer-first security: catch flaws on the branch, inside the tool developers already use, before anything merges to main.

To set expectations: this is GitHub making the case for GitHub Advanced Security. The framing is broadly useful, though, and the three checks he describes map onto whatever stack you run.

## Why bolt-on security makes things worse

His numbers on the state of AppSec: 85% of applications still contain a security issue, more than 80% of code bases are open source, 44% of developers are not trained to code securely, and 93% of DevSecOps implementations are not optimised. Flaws in applications are consistently the number one attack vector for breaches, and most of the code in any project comes from people outside your company whose security standards you don't control.

The scenario he describes is painfully familiar. You finish a two-week sprint, ship, and start on the next features. Then security arrives with a huge review and a pile of findings, and the next sprint is gone, spent untangling code you wrote two weeks ago. Faced with the choice of shipping with possible vulnerabilities or stopping the presses, about half of companies ship. It is a logical business decision, and an expensive one: fixing a flaw costs 10 times more once it reaches QA and 100 times more in production, and an exploited production bug can sink a company.

## Three checks before merge

Developer-first security, in his framing, needs two things: visibility across a very large number of projects to learn which nudges developers act on, and being the tool they already live in rather than another one they learn to ignore. The checks run on the feature branch:

**Dependency scanning.** Every change to a dependency manifest is scanned, whether it's a risky Node module or an insecure PHP version in a Dockerfile, and the fix arrives as a pull request. Dependency vulnerabilities get fixed 4.5 times faster this way. The detail worth stealing is the compatibility score: GitHub looks at how many unit tests keep passing when other projects take the same security update, so a developer can see how likely the bump is to just work before clicking merge.

**Secret scanning.** Every push is scanned for tokens and blocked if one is found, until it is removed or allow-listed; history gets scanned too. We have all pasted a token in, meaning to remove it before committing, and forgotten. The problem with secret scanning is false positives: flag every random-looking GUID or hash seed and developers turn the scanner off. Instead of guessing from randomness, GitHub works with dozens of secret providers on precise patterns for each of their token types, and you can add custom patterns.

**Code scanning with CodeQL.** CodeQL analyses what the code means, not just its text. It can answer questions such as whether input from an API or form travels down some execution path into a database query without sanitisation. Over 2,000 queries ship with it, covering the OWASP Top 10 and beyond, and they run on every pull request, blocking it when needed. His slides credit it with a 72% fix rate on potential vulnerabilities.

## The Mars rover story

His centrepiece: after NASA's Curiosity rover launched in 2011, a manual code review found a bug that could have stopped the parachutes from deploying, on a project with a total estimated cost of $2.5 billion. The fix went up as an over-the-air update in flight, and the tooling now in CodeQL found 30 variants of the same flaw that the manual review had missed. It is the strongest argument in the talk for variant analysis: once you find a bug, query for its siblings.

## Who should watch

Security leads making the case for shifting checks into the pull request, and teams already on GitHub weighing Advanced Security. It is a short product-led talk; for hands-on CodeQL, pair it with the demo below.

## Related Conf42 talks

- Joylynn Kirui on [defensive programming and CodeQL in the IDE](https://www.conf42.com/DevSecOps_2022_Joylynn_Kirui_defensive_programming) at the same event.
- Dwayne McDaniel on [keeping secrets out of commits with git hooks](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks).
- Henrik Plate on [open source vulnerability management](https://www.conf42.com/DevSecOps_2022_Henrik_Plate_opensource_vulnerability_management_source).

[Watch Jon Peck's talk](https://www.conf42.com/DevSecOps_2022_Jon_Peck_securing_software_factory)

[Watch the talk on YouTube](https://youtu.be/daTFoCCoqho).

## Watch the talk

[Securing the Software Factory](https://www.conf42.com/DevSecOps_2022_Jon_Peck_securing_software_factory) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
