# A starjacked PyPI package, live, and the payloads Semgrep never saw

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/starjacked-python-packages-semgrep-misses

In short: Leonid Akinin (EPAM Systems) at Conf42 DevSecOps 2023 on Python supply chain TTPs, demoed live, from starjacking to an ngrok-tunnelled RAT

A brand-new Python package can show almost 5,000 GitHub stars a minute after you publish it, and PyPI will happily display them. Leonid Akinin, Security Architect at EPAM Systems, did exactly that on Test PyPI at Conf42 DevSecOps 2023, then spent the rest of the talk walking a set of intentionally malicious packages through the tactics, techniques and procedures (TTPs) attackers use against Python developers. The takeaway: static analysis catches the lazy payloads, and the rest is down to where you install from and what runs underneath.

[The talk](https://www.conf42.com/DevSecOps_2023_Leonid_Akinin_trusty_package_ttps_oss_python) is a heavy live demo in a Kali Linux VM plus a Windows 10 sandbox, with a disclaimer up front that the code can be weaponised. His reason for teaching attacks at a defence conference is simple. Leonid Akinin said at Conf42 DevSecOps 2023: "I always consider that to learn how to defend, you need to learn how to attack."

## Why is Python supply chain security still a problem?

He opens with 2023 alone: a well-known machine learning package compromised through a dependency in January, PyPI temporarily suspending new users and projects in May after a flood of malicious packages, six malicious packages aimed at Windows users in July, and the ongoing VMConnect campaign. Citing Sonatype's figures, he puts the average year-over-year growth of supply chain attacks between 2019 and 2022 at 742%.

The TTP framing comes from MITRE: tactics are the why (initial access, perimeter bypass, data exfiltration, ransomware), techniques the how (malicious uploads, typosquatting, starjacking, code injected through stolen developer credentials). The talk focuses on techniques.

## How does starjacking work?

The package metadata lets you point at any GitHub repository. Leonid bumps the version of a small CLI package that reports your public IP, builds it, uploads it with twine to Test PyPI (production PyPI is watched by security vendors, and he would rather keep his account), and the fresh project shows nearly 5,000 stars, nearly 2,000 forks and a respectable list of issues and PRs. The URL in `setup.py` points at the example project from the Python packaging docs. Same package, borrowed reputation, under five minutes.

Typosquatting gets a defensive tip worth stealing: big vendors such as Microsoft now register stub packages under likely typo names, and he recommends public projects do the same.

## What gets past static analysis?

Six obfuscation methods ship the same tiny infostealer (OS, version, host IP, username, sent as JSON to a listener): reversed base64, a list of Unicode code points, the two combined, an encrypted payload whose key comes from a Pastebin dropper, precompiled bytecode, and an embedded Go binary.

Semgrep flags the `exec` calls and the Go source he left in the repo for reference. It does not flag the bytecode or the compiled binary, because it reads syntax and does not decompile. Two of six walk straight through.

## Where does the payload run?

Three entry points: `__init__.py` on import, a custom install step in `setup.py`, and droppers that fetch the real payload from Discord, Pastebin or Telegram bots. All three fire in the demo, once on build, once on install, once on import. On Windows, the same CLI launches a bundled dropper that pulls a reverse shell. Microsoft Defender catches it through behaviour; with real-time protection off, the shell lands. Semgrep, run on the same package, sees the `exec` in `setup.py` and the utils module but misses the call to the bundled executable.

The finale is a package that claims to search package managers. It searches, and quietly installs its own dependencies, starts a Flask server from precompiled bytecode with endpoints for OS info, process list, username and a screen grabber, then exposes it through an ngrok tunnel so NAT and firewalls stop mattering. A separate package posing as a collection of database connectors harvests SSH keys and base64-obfuscated environment variable names such as AWS access keys on import. Leonid Akinin said at Conf42 DevSecOps 2023: "Ngrok is super useful, but you have to be careful."

## What actually protects you?

He splits defences into pre-supply and post-supply. Before install: individual development sandboxes (no big shared dev servers), checking that the package name matches the repository and was not published five minutes ago, manual review (grep `setup.py` for base64, odd Unicode lists, precompiled files), pinned versions, package quarantine, private PyPI proxies instead of direct downloads, SCA in pre-commits (JFrog Xray CLI, Safety, Semgrep), and AV/EDR. After install: least privilege on build agents (no root Jenkins nodes), traffic monitoring, and Semgrep plus SCA plus SBOMs in CI/CD, where a changed hash for the same version is a red flag.

His best real example: two private PyPI mirrors, an interim one where new packages are scanned and a production one developers are forced to use. It added a delay on first download and caught about a dozen real malicious packages that developers had typosquatted.

## Who should watch

Python developers who `pip install` from a README, platform teams running build agents, and AppSec people who want to see why one scanner is not a strategy.

## Related Conf42 talks

- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks), the JavaScript side of the same problem.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment).
- Ukanah Dean on [Python security best practices](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities).

[Watch the talk on YouTube](https://youtu.be/2QhVf5JAXfM).

## Watch the talk

[Your trusty Python package: TTPs of attacks on OSS in Python](https://www.conf42.com/DevSecOps_2023_Leonid_Akinin_trusty_package_ttps_oss_python) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
