# You cannot protect software you have not inventoried

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/sbom-is-your-softwares-ingredient-list

In short: Safeer C M at Conf42 DevSecOps 2024 on why supply chain attacks make SBOMs essential, SPDX vs CycloneDX, and a live Syft and Grype demo

When Log4Shell landed, an organisation with an SBOM could see at once which of its systems carried the vulnerable component; everyone else went hunting. Safeer C M, an SRE and DevOps consultant with 19 years in the field, built his Conf42 DevSecOps 2024 talk on that idea: a software bill of materials (SBOM) is the inventory that supply chain security starts from, and generating one takes a single command.

It is a primer, and a good one: a short tour of supply chain attacks, the standards, and a live demo that takes an SBOM apart field by field.

## Why the supply chain is the attack surface

Almost no modern software is built from scratch; it sits on open source dependencies outside the control of the people shipping the final product. Safeer walks through attacks that show the range: event-stream in 2018, where a harmless flatmap-stream package was added as a dependency and later turned malicious, caught only after about 8 million downloads; SolarWinds in 2020, a backdoor in a software update; Kaseya, ransomware pushed with an update, with more than $70 million extorted; Codecov's tampered Bash uploader; and the xz utils backdoor.

The takeaway is simple. "Because if you don't know what is in your software, you cannot protect your software," Safeer C M said at Conf42 DevSecOps 2024.

## SPDX or CycloneDX?

An SBOM lists every component in a product with versions, patches, dependencies, vulnerabilities and licences. To process thousands of them you need standards, and there are two main ones:

- **SPDX**, from the Linux Foundation, around since the early 2010s and focused on compliance and licensing. It can list files and snippets as well as packages; the version he cites is 3.0.1.
- **CycloneDX**, from OWASP, focused on security and vulnerabilities; the version he cites is 1.6.

Naming standards sit alongside them: SWID tags, CPE and package URLs (purl), which give any package, RPM, Debian or Java, a universal identifier. CISA classifies SBOMs into six types by when they are made: design, source, build, analyzed, deployed and runtime.

## What does an SBOM actually contain?

The demo runs Syft from Anchore against the plain Alpine Docker image and writes CycloneDX JSON. Safeer notes that only the serial number and spec version are mandatory; everything else is optional. Metadata records when and with which tool the SBOM was made, and every component gets a bom-ref, a primary key you can point to elsewhere in the document.

Alpine yields 15 components. Each carries its type, publisher, version, a CPE and purl, external references, and a licences array, plural, because open source software often has several. To show why that matters he pulls up Bash from an Ubuntu SBOM, with a whole stack of licences attached. The dependencies section links components by bom-ref; ssl_client, for example, depends on three others.

## From inventory to vulnerabilities

Feed the SBOM to Grype, also from Anchore, and it checks the packages against vulnerability databases. His run finds, among others, CVE-2024-9143 in libcrypto3 version 3.3.2-r0, rated medium, with the fixed version listed. A dependency graph then shows how alpine-baselayout reaches busybox and musl through several levels, which is where the upstream risk hides.

## How should DevSecOps adopt SBOMs?

Learn them, document the use cases, evaluate tools, then generate SBOMs automatically in the SDLC on every build, not once. Store them, analyse them, report to engineering, leadership and security, and alert on vulnerabilities and licence problems. For a starting point he recommends OWASP's SBOM guidance and the CycloneDX Tool Center.

## Related Conf42 talks

- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023.
- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks) at Conf42 DevSecOps 2023.

[Watch Safeer C M's talk](https://www.conf42.com/DevSecOps_2024_Safeer_C_M_software_bill_materials)

[Watch the talk on YouTube](https://youtu.be/ZtXoNbsQFrA).

## Watch the talk

[A Primer on Software Bill of Materials for DevSecOps](https://www.conf42.com/DevSecOps_2024_Safeer_C_M_software_bill_materials) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
