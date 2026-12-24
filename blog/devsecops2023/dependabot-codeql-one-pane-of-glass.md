# Dependabot and CodeQL, or how to tame security tool sprawl in GitHub

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/dependabot-codeql-one-pane-of-glass

In short: Travis Gosselin (SPS Commerce) at Conf42 DevSecOps 2023 on consolidating supply chain and code security in GitHub with Dependabot and Advanced Security

Developers write code for about 52 minutes a day, so every security tool that drags them into yet another dashboard eats into very little time. At Conf42 DevSecOps 2023, [Travis Gosselin](https://www.conf42.com/DevSecOps_2023_Travis_Gosselin_fortifying_codebase_github), Distinguished Software Engineer for Developer Experience at SPS Commerce, argues for pulling supply chain and code security into the place developers already live, GitHub, and spends most of the talk on the practical details of Dependabot and GitHub Advanced Security, pitfalls included.

## Why consolidate at all?

His framing comes from developer experience: "developers work in rainforests, not planned gardens." Tools sprouted over 20 years whenever someone had a need, and nobody curated the result. He cites the 52-minute figure from Software.com's code time report, a share of organisations consolidating security vendors for operational reasons that rose from 29% in 2020 to 75% in 2022, and Dynatrace's finding that 62% of organisations run four or more application security solutions. Meanwhile GitHub ships 60 to 70 feature releases a month, so knowing where to look is half the job.

## Dependabot: update constantly, and group the PRs

The case for Dependabot rests on one stat from Mend.io's 2021 report: over 90% of CVEs are not present in the most recent dependency versions. Gosselin's conclusion: "the single best security practice that you can do in terms of consuming external supply chain security is to just keep your packages up to date all the time." Mend's dentist analogy fits: go once every five years and it really hurts.

The pieces, in order:

- **Dependency graph**: free, gives you an SBOM per repo and across the org. He notes 83% of security teams lack an accurate real-time SBOM.
- **Alerts and security updates**: one click turns a CVE alert into a pull request, or dismiss it with a reason. His warning: switch on security updates for an organisation with 3,000 repos and each one may open a PR, which kicks off a build, which floods your CI queue.
- **Version updates**: configured in `.github/dependabot.yml`, covering Go, Maven, Gradle, npm, NuGet, pip, Docker, Terraform modules, git submodules and GitHub Actions, with private feeds via org-level secrets, schedules, PR limits and ignore rules (the AWS SDK, which seems to publish daily, gets weekly patch updates at most).

The feature that changed his mind is grouped pull requests. Ten separate PRs where updating one package breaks another means none of them pass checks without a human shuffling branches. Groups bundle test dependencies, interdependent core packages or all AWS SDK updates into one PR. If you wrote Dependabot off years ago as too noisy, he says, try it again. At SPS Commerce it also drives inner source: an `allow` filter on your own org's packages is how consuming apps actually pick up new library versions.

Pitfalls he lists: no built-in auto-merge, no way to wait until a release has aged a few days, and Renovate as the cross-platform alternative.

## Advanced Security: one interface, many scanners

GitHub Advanced Security is paid, licensed per active committer in the last 90 days. Secret scanning is the easy win: push protection blocked over 17,000 credentials in a year once it went generally available for public repos, it can check with providers whether a detected key is live, and custom patterns cover internal token formats. "Secret scanning is a no brainer," he said at Conf42 DevSecOps 2023.

Code scanning is the more interesting design. It is a framework and UI, not a scanner: CodeQL (formerly Semmle) is the first-class tool, but anything that emits SARIF can upload results, from 42Crunch on OpenAPI specs to IaC scanners, 67 integrations when he took the screenshot. The developer payoff is on pull requests: annotations only on the lines you changed, a configurable status check that fails the PR, and code quality queries such as unused variables alongside security ones, so reviewers see clean code. He walks through the CodeQL CLI flow (database create, analyze with a query suite, upload the SARIF) and a custom query that finds an empty if statement.

His caveats are fair: CodeQL runs remotely and takes three to five minutes, so it is no replacement for a linter in the IDE; setup can be costly if your build is unusual; custom queries take onboarding; and he wants YAML and JSON support. On cost, he says SPS Commerce found it significantly lower than comparable tools.

## Who should watch

Platform and developer experience engineers on GitHub deciding what to switch on and in what order. It is a practitioner's tour with config snippets and rollout warnings, not a product launch.

## Related Conf42 talks

- Peter De Tender on [Dependabot and CodeQL](https://www.conf42.com/DevSecOps_2025_Peter_De_Tender_github_dependabot_codeql) at Conf42 DevSecOps 2025.
- Chris Ayers on [CI/CD with GitHub Actions](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions) at Conf42 DevSecOps 2022.
- Dewan Ahmed on [keeping secrets out of repos with Gitleaks](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret).

[Watch the talk on YouTube](https://youtu.be/8ERlgs_P2TM).

## Watch the talk

[Fortifying Your Codebase with GitHub](https://www.conf42.com/DevSecOps_2023_Travis_Gosselin_fortifying_codebase_github) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
