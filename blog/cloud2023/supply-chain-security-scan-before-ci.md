# SolarWinds shows why CI can't be your only security scan

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/supply-chain-security-scan-before-ci

In short: Sven Ruppert (JFrog) at Conf42 Cloud Native 2023 on software supply chain security, SLSA, SAST vs DAST, and scanning binaries before CI

Sven Ruppert recorded this one on a multi-day hike through the Swedish woods, and the trail ends at a lake just as the talk does. At Conf42 Cloud Native 2023, the JFrog Developer Advocate makes the case that software supply chain attacks have changed who gets targeted, that your dependencies are the low-hanging fruit, and that the CI pipeline is too late to be the first place you scan.

## Why would anyone attack a 20-person company?

Ruppert opens with geopolitics. Attacks used to be about money: a big company, a ransom. Now groups and even governments are involved, and ransomware increasingly wants to cause damage rather than collect payment. Big targets have hardened their own systems, so attackers walk down the supply chain to the weakest link. "Now you are target because you are a political target," Sven Ruppert said at Conf42 Cloud Native 2023. If you deliver software to a large company that some government dislikes, your 20-person shop is in scope.

## What does SLSA give you?

For the developer view of the chain, he leans on SLSA, the Linux Foundation project that maps the path from source to production: code review against malicious commits, a hardened source server, a build system that could be compromised or fed overlaid source, a repository of dependencies and binaries, then delivery. Between those steps he wants a zero trust environment. What developers directly control is narrower: the source code they write, and the binaries they produce and consume.

SLSA itself is documentation, not an implementation: levels from zero to four to calibrate where you are and what the next step is, plus a catalogue of source, build and dependency threats with real examples. It was in alpha at the time, and he recommends it anyway. He also points to Pyrsia, a decentralised package network started by JFrog in which randomly selected peer nodes build the same commit and compare fingerprints before a binary is distributed. Compromising exactly those nodes is hard.

## Which kind of testing first?

Ruppert walks through four approaches:

- **SAST** (static) scans source, configuration and binaries without running anything. It sees everything you give it and can start with the first line of code, but has no runtime context.
- **DAST** (dynamic) attacks a running system from outside through its API, like a hacker would. No knowledge of internals needed, but it only reaches what the API exposes.
- **IAST** (interactive) combines the two, a kind of security debugging. You can't just buy it; you need highly skilled people, or you'll test something and wrongly believe it's secure.
- **RASP** (runtime protection) is an agent in production that spots attacks and either alerts or shuts the system down. It is the last layer, never the only one.

His recommendation: start with static scanning, and start with dependencies. You write thousands of lines; you import millions. Add the base image in your Dockerfile's `FROM`, Helm charts, the operating system, and the binaries of the CI and dev tools themselves.

## Why isn't CI enough?

He calls CI "a security gateway for everything", and you should scan there on every build. But the SolarWinds case shows its limit. Attackers didn't steal data from SolarWinds; they modified the CI environment that built the Orion platform, so every build produced a compromised binary, and the automatic updates shipped it. By Ruppert's account, Orion had 300,000 customers, and within days over 15,000 networks were infected. That led to the US executive order on cybersecurity and the SBOM requirement for software used by the US government.

The lesson he draws is that you defend in two directions: don't consume malicious or vulnerable components, and don't distribute them. So scan earlier as well.

## What does scanning earlier look like?

This part shows JFrog's tooling. Keep every binary (Maven, NuGet, Debian, Docker) behind one central repository, Artifactory, instead of pulling straight from Docker Hub or Maven Central, and scan there with Xray, which uses the dependency managers' metadata (transitive dependencies, scopes, linking) instead of looking at a lone binary. Build Info, which JFrog had before SBOMs were mandatory, stores each build's dependencies, environment and agent next to the binary, so a CVE published tomorrow points at the Helm chart in production without rescanning anything.

Earlier still: a free IDE plugin that shows the dependency tree and vulnerabilities the moment you add a line to your POM, a CLI audit of a freshly cloned repository, and on-demand scans of a local Docker image or JAR whose reports can be shared with colleagues. Wherever you scan, read the CVSS base metrics, which describe the worst case, and adjust them for your environment: a network-exploitable flaw matters less on an air-gapped system.

## Who should watch

Developers who want the supply chain vocabulary (SLSA, SBOM, SAST versus DAST) in one sitting, and teams deciding where to put scanners. The second half is JFrog-specific; the first half works with any tool stack.

## Related Conf42 talks

- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Marek Najmajer and Aleksander Baranowski on [vulnerability risk assessment beyond SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023.
- Melissa McKay on [security at every stage of the software supply chain](https://www.conf42.com/DevOps_2024_Melissa_McKay_addressing_security_concerns) at Conf42 DevOps 2024.

[Watch Sven Ruppert's talk](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects)

[Watch the talk on YouTube](https://youtu.be/fkCu75rn85E).

## Watch the talk

[Supply Chain Security for OpenSource Projects - it's time to prepare!](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
