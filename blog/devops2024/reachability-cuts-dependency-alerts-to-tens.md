# Of 932 vulnerable dependencies, only 12 were reachable

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/reachability-cuts-dependency-alerts-to-tens

In short: Kyle Kelly (Semgrep) at Conf42 DevOps 2024 on triaging open source vulnerabilities with reachability, semver easy wins, and ignoring most transitive CVEs

Your dependency scanner says 2,500 vulnerabilities. Kyle Kelly, Security Researcher at Semgrep and founder of the CramHacks supply chain security newsletter, argues at Conf42 DevOps 2024 that almost all of them are noise: code-scanning reachability cuts hundreds of version-matched alerts down to the tens your code can actually hit, and semantic versioning turns much of what is left into an upgrade button.

He works on Semgrep's supply chain product and says so, so the reachability section is partly a product explanation. The research numbers and the remediation advice stand on their own.

## How big is the open source pile?

Over 90% of organisations use open source, GitHub recorded 52 million new open source projects in 2022, and 70-90% of an application's stack is said to be open source. He adds a caveat to that last figure: counting code that actually executes, the share is far smaller, since for any imported dependency you are likely using about 10% of its functionality.

Vulnerabilities: just over 28,000 CVEs in 2023, though many are for commercial products, and the GitHub Security Advisory database is the more useful source for open source. Coverage is uneven by ecosystem: his slide counts 4,445 advisories for Maven and 3,277 for npm, against 33 for Swift, 24 for Erlang/Elixir and 8 for Dart and Flutter. If you live in the small ones, an SCA tool has little to tell you. In his experience, anything below high severity can usually wait while highs and criticals exist. EPSS and CISA's KEV catalogue help less than you would hope, because both lean towards commercial products.

## What does reachability actually mean?

The word means different things in different tools. CycloneDX's cdxgen calls a dependency reachable if your code uses it at all; others call a vulnerability reachable if it hits a direct dependency or a public-facing app. Semgrep's version scans your code for the specific vulnerable usage described in the advisory, using Semgrep rules researchers write per vulnerability.

The funnel on his slide: thousands of new vulnerabilities, hundreds that match your dependency versions, tens that result in actual vulnerable usage. The evidence:

- An NC State study comparing SCA tools found only 2.1% of roughly 2,500 alerts were reachable through static analysis.
- Semgrep's internal study of 1,100 open source projects found 932 vulnerable packages by version, and only 12 were reachable.

Results vary by language: JavaScript and Python benefit most because of their modularity, C# less so. Why static over dynamic analysis? Build reproducibility is often a nightmare, static analysis does not need your code to run, and it scales to thousands of projects without per-project tuning.

He has a favourite category of wasted effort too: "it's a regular expression denial of service vulnerability, and it's on an internal application." His verdict on that kind of finding, as he said at Conf42 DevOps 2024: "Don't spend valuable security engineering time fixing these ridiculous vulnerabilities."

## Fixes exist, people just don't take them

Sonatype's 2023 report found 96% of known vulnerable downloads had a fixed version available. Log4j is the sharpest example: over 300 million vulnerable downloads since December 2021, and roughly 25% of downloads in the last seven days he checked were still vulnerable versions.

So the easy wins:

- **Use semver.** Of 200 vulnerabilities, maybe 100 are patch upgrades (hit the button) and 50 minor (look a little closer). Read the changelog for majors. Semver is not enforced: a Maven Central study found roughly 20% of non-major releases were breaking, so 80% were safe.
- **Keep the manifest honest.** Exact versions, `~` for patches, `^` for minor and patch, `*` for anything. Give broad ranges to well-maintained packages you use lightly, and tight ones to load-bearing ones. A large-scale npm study found over 87% of dependencies were set to receive updates automatically, but they only arrive if you regenerate the lock file.

## The spicy take: ignore transitive vulnerabilities

GitHub's 2020 Octoverse report put the average JavaScript project with ten direct dependencies at 683 transitive ones, and more than 90% of vulnerable dependencies are transitive. His position: usually ignore them. You cannot realistically patch five levels down, static reachability does not follow the one function you imported, and respectable packages issue their own advisory when a transitive vulnerability affects them, which turns it into a direct one. If one direct dependency drags in a mass of transitive vulnerabilities, that tells you something about its maintenance.

His three takeaways: reachability can reduce false positives by up to 98%, build reproducibility and semver solve many headaches, and transitive vulnerabilities can usually be ignored.

## Who should watch

AppSec engineers drowning in Dependabot alerts and developers asked to fix them, especially in JavaScript and Python. Those running strict compliance regimes may find the transitive take too spicy, which is a good reason to watch and argue.

## Related Conf42 talks

- Henrik Plate on [open source vulnerability management at the source](https://www.conf42.com/DevSecOps_2022_Henrik_Plate_opensource_vulnerability_management_source) at Conf42 DevSecOps 2022.
- Anthony Laiuppa on [vulnerability management for developers](https://www.conf42.com/DevSecOps_2024_Anthony_Laiuppa_vulnerability_management_developers) at Conf42 DevSecOps 2024.
- Melissa McKay on [security in every stage of the software supply chain](https://www.conf42.com/DevOps_2024_Melissa_McKay_addressing_security_concerns), at the same event.

[Watch Kyle Kelly's talk](https://www.conf42.com/DevOps_2024_Kyle_Kelly_minefield_opensource_software)

[Watch the talk on YouTube](https://youtu.be/02AQKHY9smY).

## Watch the talk

[Mapping the Minefield of Open Source Software Risks](https://www.conf42.com/DevOps_2024_Kyle_Kelly_minefield_opensource_software) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
