# Malicious packages have authors, so hunt them like attackers

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/malicious-packages-are-attackers-not-bugs

In short: Tzachi Zornstain (Checkmarx) at Conf42 Python 2022 on why malicious open-source packages need threat hunting, not patch management

Removing a malicious package from a registry fixes one package; the person who published it moves on to the next. At Conf42 Python 2022, Tzachi Zornstain, who leads software supply chain research at Checkmarx, argued that the open-source ecosystem treats malicious packages like vulnerabilities to patch, when they are the work of attackers who can be tracked and hunted.

He comes from malware research at McAfee, Symantec and Palo Alto Networks, and the talk reads like it: attacker habits, indicators of compromise, and a call for the data researchers need to do the job.

## How do attackers get code into your build?

He walks through two attack patterns, both of which he says show up weekly rather than in theory.

**Dependency confusion.** A project mixes internal packages with public ones, and by default nothing marks which is which. An attacker guesses the name of an internal package, registers it on npm or PyPI with a very high version number, and an artifact server told to take the latest version pulls the attacker's copy. In his words this is often not a bug but a feature. The case he describes had odd version numbers, names that pointed at the targeted organisation, and code that stole the developer's SSH keys and sent them to a server the attacker controlled. Checkmarx released an open-source tool, Dustilock, to flag configurations that expose internal package names.

**Account takeover.** The compromise of the popular npm package ua-parser-js added a password stealer and a crypto miner, and drew an advisory from CISA. Two weeks later the same actor hit coa and rc, this time with a bug that made the attack fail while still breaking build servers worldwide.

## What gave the hijacked releases away?

The attacker took over the npm account but not the GitHub one. Normally a maintainer tags a release on GitHub and pushes it to npm, so the two line up; during the attack three new versions appeared on npm with no matching code on GitHub. Three versions, he notes, so that whatever update policy you use, you pick one up.

That gap became ChainAlert, a free early-warning service from Checkmarx for the open-source community. It watches new releases and, when one has no corresponding code or activity on GitHub, opens an issue for the maintainer and for projects that depend on the package. It does not call the release malicious; it asks whether it was expected.

## Why are these attacks so slow to detect?

Two reasons. The ecosystem is reactive: it waits for someone to report a package, which stretches the time to detection. And it leans on static signatures, which attackers bypass easily.

His alternative is hunting. Starting from a package already listed in the Backstabber's Knife Collection, a research dataset of removed malicious packages, his team pulled its metadata (account, description, repository, homepage, owner) and its indicators of compromise (URLs, domains, IPs, cryptocurrency addresses), built a fingerprint, and searched other registries. They found related packages still live years after the first was removed, and had them taken down from PyPI, npm and RubyGems.

"Those are attackers. And we need to change our mindset about how do we approach attackers and how do we track them, how do we hunt them down," Tzachi Zornstain said at Conf42 Python 2022.

## The ask

The talk ends as a call to action: the major registries should keep a central repository of removed malicious packages with their full metadata, so researchers can hunt the people behind them. The abstract also promises a StarJacking demo and a broader look-ahead; the recording sticks to the attacks, ChainAlert and the hunting case.

## Who should watch

Security engineers and platform teams who own a package mirror or an artifact server, and anyone who thinks their software composition analysis already covers malware. It is a short talk and a useful reframe.

## Related Conf42 talks

- Gajendra Deshpande on [security considerations in Python packaging](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging), the same event.
- Thomas Chauchefoin and Paul Gerste on [somebody in my package manager](https://www.conf42.com/DevSecOps_2022_Thomas_Chauchefoin_Paul_Gerste_somebody_in_my_package_manager).
- Leonid Akinin on [package TTPs in open-source Python](https://www.conf42.com/DevSecOps_2023_Leonid_Akinin_trusty_package_ttps_oss_python).

[Watch Tzachi Zornstain's talk](https://www.conf42.com/Python_2022_Tzachi_Zornstain_attackers_code_packages)

[Watch the talk on YouTube](https://youtu.be/RAQOkvEx8eg).

## Watch the talk

[Why attackers in Code packages are getting a Pass](https://www.conf42.com/Python_2022_Tzachi_Zornstain_attackers_code_packages) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
