# Start DevSecOps by scanning your binaries, not your source code

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/devsecops-quick-wins-scan-binaries-first

In short: Sven Ruppert (JFrog) at Conf42 DevSecOps 2021 on SAST-first quick wins after SolarWinds, and why build info beats a bare SBOM

If you are starting security from zero, the quickest win is scanning the binaries you already depend on for known vulnerabilities. That is the answer Sven Ruppert, Developer Advocate at JFrog, gave at Conf42 DevSecOps 2021 to the question he says he gets at every conference: where are the low-hanging fruits? He also argued that build info, the full record of how a binary was made, is a better weapon than the SBOM the US executive order on cybersecurity asks for.

The talk was recorded on the second day of a hiking trip in the German woods, which makes it the only supply chain security talk where the speaker packs up his tent at the end.

## What did SolarWinds change?

His starting point is the SolarWinds attack. SolarWinds, with roughly 300,000 customers, sells network management software that runs with administrative rights. The attackers did not look for a hole in that product; they broke into the company's CI environment and made it inject compromised code into every build. The signed, legitimate-looking update then went out through automatic updates, and around 15,000 to 20,000 customers installed it. The malware stayed quiet for two weeks, then started pulling other binaries, so every infection looked different and cleaning up often meant rebuilding the infrastructure from scratch.

The new lesson: you have to protect yourself against consuming compromised components and against distributing them. "Did you ever check if your compiler is not compromised?" Sven Ruppert asked at Conf42 DevSecOps 2021. The same goes for CI agents, their firewalls and their own known vulnerabilities.

## Which of SAST, DAST, IAST and RASP comes first?

He walks through the four families:

- **SAST** scans every component statically, from the first line of code, across your libraries, operating system, compiler, tooling and CI. It misses runtime context, but it is fast and robust. One caveat: source code scanning still leans on pattern matching and machine learning, and "it's too early to just trust the scan of your source code." Binary scanning, by contrast, works on known fingerprints.
- **DAST** attacks a running system from outside using common vulnerability patterns. It needs something close to production, takes a long time, cannot see inside, and is slow to pick up new attack vectors.
- **IAST** combines both into something like a security debugger, but needs skilled people to drive the interactive part.
- **RASP** is an agent in production that monitors data flows and can shut the system down during an attack. Good as an add-on, a bad place to start, and dangerous if teams start believing it will catch everything.

His order: SAST first, then DAST, then IAST if you have the people, then RASP. Two reasons. Known vulnerabilities vastly outnumber unknown ones, so fight those first, using a vulnerability database merged from several sources, since any single one is a subset. And across the whole stack (application, OS, Kubernetes, virtualisation), he estimates that 99% of what you run is binaries, not code you wrote. Scan what you ship, in the IDE as soon as a dependency is added.

## Why build info instead of a bare SBOM?

The executive order requires an SBOM for software the US government creates, operates or uses: every component with version, origin and fingerprint. Because so many companies sell into that chain directly or indirectly, he expects it to reach almost everyone, including European vendors like his employer's customers.

His point is that an SBOM is a subset of build info, which also records the timestamps, operating system and patch level, agent name, compiler and library versions used to produce a binary. That context is what you need for a postmortem on a compromised build. And because build info is immutable, you can keep correlating it with fresh vulnerability data. "So you don't need to scan production, you just need to hold build info," Sven Ruppert said at Conf42 DevSecOps 2021.

To make that work you need one place that stores every binary across tech layers (Docker images, Maven dependencies, Debian packages) so you can follow the full impact graph: this JAR is in this web archive, in this Docker layer, in this image, in this Helm chart, running in production. Build info can be generated with free tools, which he suggests open source maintainers start doing now.

## Who should watch

Teams that have no security tooling yet and need a defensible first step, and anyone who needs a plain-language walkthrough of SolarWinds and the executive order. Experienced AppSec engineers will know the taxonomy already.

## Related Conf42 talks

- Sven Ruppert on [supply chain security for open source projects](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects) at Conf42 Cloud Native 2023.
- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023.

[Watch Sven Ruppert's talk](https://www.conf42.com/DevSecOps_2021_Sven_Ruppert_Quick_Wins_DevSecOps)

[Watch the talk on YouTube](https://youtu.be/1tX-fVXCnGQ).

## Watch the talk

[The Quick Wins of DevSecOps](https://www.conf42.com/DevSecOps_2021_Sven_Ruppert_Quick_Wins_DevSecOps) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
