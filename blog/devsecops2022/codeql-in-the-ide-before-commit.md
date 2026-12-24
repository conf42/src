# Developers often know they're shipping the vulnerability

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/codeql-in-the-ide-before-commit

In short: Joylynn Kirui (Microsoft) at Conf42 DevSecOps 2022 on defensive programming, ten secure coding standards and running CodeQL in the IDE

There are roughly 570 developers for every security researcher, so nobody is going to review your code for you. Joylynn Kirui, Senior Cloud Security Advocate at Microsoft, made that the starting point of her Conf42 DevSecOps 2022 talk on defensive programming: secure coding standards every developer follows, plus a static analysis tool running in the IDE so the bug never reaches a commit. The demo uses CodeQL in Visual Studio Code to find a cross-site scripting flaw.

It is a compact, introductory talk: a stats-heavy case for shifting left, a checklist, and one short demo.

## Why shift left at all?

The numbers on her slides make the case. From Threat Stack (2018): 52% of companies sacrifice cybersecurity for speed, 57% of ops teams push back on security best practices, and 44% of developers are not trained to code securely. 80-90% of the code in new applications comes from open source, so unchecked dependencies are a major source of vulnerabilities. There are about 40 million professional developers and about 70,000 security researchers.

Then the cost curve, citing NIST and the Ponemon Institute: a defect costs $80 to fix in development, $240 at build, $960 in test, $7,600 at deploy, and millions after a breach. Fixing a security defect in production costs 60 times more than in development, enterprises that extend security into development see 80% fewer security incidents, and 62% of enterprises have not integrated security into the development phase.

Her most uncomfortable observation came from experience rather than a survey. Developers usually push vulnerable code knowingly: "In most cases, they already know that there's a vulnerabilities in their code."

## What does defensive programming look like before commit?

She splits the lifecycle into pre-commit (threat modelling, IDE security plugins, pre-commit hooks, secure coding standards, peer review), commit (static analysis, security unit tests, dependency management, credential scanning), deploy (infrastructure as code checks, dynamic scanning, cloud configuration checks, security acceptance tests) and operate (monitoring, threat intelligence, blameless postmortems).

Threat modelling comes first: scope which endpoints are public and which threats each exposed API faces, then design defences. Her secure coding standards, roughly ten of them:

- Validate input: "Make sure that you never trust what a user is inputting." Check lengths and character sets.
- Manage authentication and passwords properly, never transmit passwords in the clear, keep secrets in a vault such as Azure Key Vault.
- Sanitise data before passing it to other systems, with allow lists, deny lists or escaping.
- Least privilege, and deny access by default (zero trust).
- A secure architecture everyone follows, such as the OWASP secure architecture practices.
- Defence in depth across application, data, APIs and containers.
- Strong encryption, protected databases and signed code.
- Code quality standards and peer review before commit.

## The CodeQL demo

CodeQL treats code as data. You install the CodeQL extension in VS Code, download the CodeQL CLI and put it on your path, then build a database for the project with `codeql database create`, giving it a name and the language (Java in the demo). Add that database in the extension, clone the community query repository, and right-click a query to run it. She ran the cross-site scripting query for CWE-79, and after a few minutes it pointed at the lines where a user-provided value reached the output.

The point she stresses is that you are not limited to the community queries. If you spot a mistake you made once, you can write a query to find every other place you made it. The same engine runs in GitHub Advanced Security, alongside secret scanning and Dependabot dependency scanning.

## Tools are not enough on their own

She closes on people: a checklist alone does not work. Run regular security training (she has run a monthly developer all-hands on security best practices), and grow security champions inside development teams who meet more often and push their peers to take security seriously.

## Who should watch

Developers new to secure coding and teams choosing a first SAST tool. If you already run CodeQL in CI, the IDE workflow is the bit worth a look.

## Related Conf42 talks

- Gabriel Manor-Liechtman on [custom static analysis queries with KICS](https://www.conf42.com/DevSecOps_2022_Gabriel_ManorLiechtman_security_custom_queries) at the same event.
- Dwayne McDaniel on [stopping secrets at commit with git hooks](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks).
- Tanya Janca on [DAST in CI/CD](https://www.conf42.com/DevSecOps_2022_Tanya_Janca_dast_cicd).

[Watch Joylynn Kirui's talk](https://www.conf42.com/DevSecOps_2022_Joylynn_Kirui_defensive_programming)

[Watch the talk on YouTube](https://youtu.be/0eiRkXjmCog).

## Watch the talk

[The Art of Defensive Programming](https://www.conf42.com/DevSecOps_2022_Joylynn_Kirui_defensive_programming) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
