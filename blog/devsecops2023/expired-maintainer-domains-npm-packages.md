# Expired maintainer domains left 2,843 npm packages exposed

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/expired-maintainer-domains-npm-packages

In short: Danish Tariq and Hassan Khan Yusufzai at Conf42 DevSecOps 2023 on npm account takeover via expired email domains, and RubyGems dependency confusion

Security researchers Danish Tariq and Hassan Khan Yusufzai presented at Conf42 DevSecOps 2023 a registry-wide study of one quiet npm weakness: maintainer accounts tied to email addresses on domains that have expired. Across more than 2.1 million packages they found 2,843 packages whose maintainers were exposed that way, with over 250,000 dependent repositories behind them.

The talk is a research report with defensive tooling, not a product pitch, and they open with a clear disclaimer that it is for awareness only. Tariq covers the supply chain background, Yusufzai the numbers.

## Why is the maintainer's email part of your supply chain?

Tariq's framing is a cake: the chef made it, but if the butter or the pistachios go bad, the customer still gets sick. Software is the same, built from dependencies of dependencies. He shows Express's own dependency web to make the point that you trust far more than you install directly. He lists the main attack families: vulnerable dependencies (Log4Shell), typosquatting, repojacking, dependency confusion, and the focus here, account takeover.

An npm package is only as safe as its maintainers' accounts, and each account recovers through an email address. When that address sits on a custom domain that lapses, whoever registers the domain next can receive the account's recovery email. Tariq points to a real case reported by The Register, where a package with 36,000 dependent projects was exposed this way. The defensive version is simple: list every package you use, look up its maintainers' email domains, and check them against WHOIS expiry. Doing it by hand doesn't scale, so they published a small scanner (npm-account-hijacking-scanner on GitHub) that takes a package or a list and can run from a cron job or pipeline.

## How big is the problem across npm?

Yusufzai's numbers, from a snapshot taken in late 2022:

- 2,118,539 packages collected, close to the whole registry.
- 6,789,211 maintainer email entries, 603,887 unique.
- 132,632 unique domains, of which 675 had expired.
- Those domains matched 845 unique email addresses.
- 2,843 packages confirmed exposed.

The headline number looks small next to 2.1 million, which is why they turn to impact. Those 2,843 packages had 93,007 dependent packages, 257,687 dependent repositories, 50,390 contributors and 413,839 forks. The concentration is the scary part: maintainers average more than 11 packages each, and some single addresses maintain thousands. "So just imagine the impact here, how much of impact one expired domain can have on NPM packages," Yusufzai said at Conf42 DevSecOps 2023.

They also flag the gap their scan didn't cover: maintainer emails that appear in public breach dumps, where a reused password does the same job as an expired domain.

## And RubyGems?

A second study looked at dependency confusion in Ruby. Out of 160,953 gems, they scanned 1,700 openly disclosed dependencies scraped from GitHub, Bitbucket and GitLab, and found 285 vulnerable or claimable, about 16%. They released GemScanner, which reads a Gemfile.lock and flags any gem behind its latest version, not just ones with a published CVE.

## What should you do about it?

- **MFA everywhere.** npm and RubyGems started requiring MFA for top packages and have been extending it.
- **Treat updates as untrusted input.** Watch security bulletins, validate checksums, review code, and evaluate third parties' security posture.
- **Scan the dependency tree.** GitHub security alerts and Dependabot, GitLab scanning, npm audit and retire.js for Node, bundler-audit for Ruby, OWASP Dependency-Check for Java and .NET.
- **Keep an SBOM.** Their open source pick is CycloneDX with Dependency-Track, which gives you the inventory you need to answer "are we affected?" fast.

## Who should watch

AppSec and platform teams who own dependency policy, and open source maintainers still using a vanity-domain email for their registry account. Renew it, or move it.

Related Conf42 talks:

- Leonid Akinin on [trusting open source Python packages](https://www.conf42.com/DevSecOps_2023_Leonid_Akinin_trusty_package_ttps_oss_python) at the same event.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment).
- Simon Gurney on [subdomain hijacking](https://www.conf42.com/DevOps_2023_Simon_Gurney_subdomain_hijacking_vulnerable), the same expired-name problem one layer up.

[Watch Danish Tariq and Hassan Khan Yusufzai's talk](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks)

[Watch the talk on YouTube](https://youtu.be/hzzA9HoTbBo).

## Watch the talk

[Supply Chain Attacks: Focused on NPM attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
