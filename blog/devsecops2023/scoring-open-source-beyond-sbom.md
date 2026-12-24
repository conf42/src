# An SBOM tells you what you ship, not whether you should trust it

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/scoring-open-source-beyond-sbom

In short: Marek Najmajer (Linux Polska) and Aleksander Baranowski (EuroLinux) at Conf42 DevSecOps 2023 on scoring open source risk beyond the SBOM

Knowing which open source components are in your build is step one; knowing which of them are about to rot, or come from somewhere you'd rather not depend on, is the hard part. At Conf42 DevSecOps 2023, [Marek Najmajer of Linux Polska and Aleksander Baranowski of EuroLinux](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) present SCARM (Software Composition Analysis - Risk Management), a model that scores every dependency, and the system built from them, on four dimensions: who writes it, how alive it is, how good the code is, and how its CVEs behave.

## Why isn't an SBOM enough?

"There is a big hole in security in every software made and installed due to opensource components," Najmajer said at Conf42 DevSecOps 2023. He quotes 96% of companies using open source and doubts many of them have a structured approach to its risk. DevSecOps covers SAST, DAST and IAST on your own code, but not the components you never bought and never really chose. Their motto is KYCC: know your code and coder.

The SBOM gives you the inventory, including the libraries your libraries call. But "no third party component is risk free," so the goal is picking the less risky one, and swapping a component late can mean new architecture, new licences and lost customers.

## The four dimensions

Baranowski runs through the vectors, and argues the system score matters more than any single component's, the same way you patch systems, not CVEs.

- **Contributor profile**: project load, number of contributors, time zone and geopolitical risk. A repo with stars, open issues and no merged change in two years is abandoned, even if nobody said so. Time zone also predicts how fast a fix lands after an exploit drops at night.
- **Project dynamics**: an interest index (popular code gets more eyes, with the Heartbleed caveat), activity over time and the change in active contributors, since one maintainer means a bus factor of one. Low activity is not automatically bad: mature tools such as the Linux ACL utilities barely need commits.
- **Code quality**: size, style, sensitive code, dead code, documentation. They were surprised how much software fails today's standards, with unchecked buffers in C and volatile misused as thread safety in C++. Language trends count too: a project in a language with a shrinking pool of programmers is a long-term risk.
- **CVE dynamics**: CVSS v2, v3 and v4, and the CVE list for the last 90 days.

## The geopolitics part is blunt

Speaking from Poland, Baranowski does not dodge it: open source can be weaponised, and he would think twice before using software produced in a country threatening his own. "Weaponizing the open source put the whole movement of open and free software at risk," he said. Export controls on software get a mention too.

## CVE counts punish the honest

The CVE dimension is his least favourite. Filing a CVE is bureaucratic, often slower than the fix, and a reputation hit, so plenty of maintainers quietly ship the patch. Score projects by CVE count and you reward that silence. "We are punishing the good guys," he said, pointing to Daniel Stenberg's post on why curl's CVE count reflects honesty. They tried estimating missing CVEs statistically and gave up, because a score must rest on real data.

## Where it plugs into the pipeline

Najmajer names four touchpoints where component choices fail: architecture and design (picking a risky component), CI/CD build (a spoofed or compromised source), maintenance (taking new versions unchecked) and decommissioning (choosing the wrong replacement). SCARM sits in testing and production vulnerability checks. The research is co-financed by the EU through Poland's National Centre for Research and Development, and it surfaces in the SourceMation portal: scored, regularly rebuilt images for around twelve runtime platforms, and side-by-side scores to help choose between, say, MariaDB, MySQL and PostgreSQL, or Redis and RabbitMQ. The portal was about a month from launch when they recorded.

## Who should watch

Security architects and platform teams who already produce SBOMs and wonder what to do with them. It is a model and a product preview more than a how-to, but the four dimensions are a checklist you can apply by hand tomorrow.

## Related Conf42 talks

- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Henrik Plate on [open source vulnerability management](https://www.conf42.com/DevSecOps_2022_Henrik_Plate_opensource_vulnerability_management_source).
- Leonid Akinin on [attacks on open source Python packages](https://www.conf42.com/DevSecOps_2023_Leonid_Akinin_trusty_package_ttps_oss_python) at the same event.

[Watch the talk on YouTube](https://youtu.be/ZwwikVitVpU).

## Watch the talk

[Securing the software supply chain: beyond SBOM - Vulnerability Risk Assessment in DevSecOps Environments](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
