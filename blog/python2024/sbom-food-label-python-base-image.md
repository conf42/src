# Same Python app, three base images, from 1 CVE to about 1,700

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/sbom-food-label-python-base-image

In short: Marco Verleun (i-share) at Conf42 Python 2024 on SBOMs as food labels for software, and how the base image decides your CVE count

A small Python worker app has exactly one medium CVE. Put it in the `python:latest` container image and it ships with about 1,700. At Conf42 Python 2024, Marco Verleun, Linux, DevOps and Kubernetes engineer at i-share, used that one app to argue for software bills of materials (SBOMs): a way to show people your software is safe without showing them your code, the way a food label tells you what is in the jar without giving away the recipe.

## Why a food label?

Would you eat from an unlabelled jar? It might be delicious, it might be dog food. A label lists the ingredients and where the product came from, so people with allergies or diets can decide, but it does not tell you how it tastes or how it was made. As Marco Verleun said at Conf42 Python 2024: "A bill of material tells you what is inside, just like a food label does."

An SBOM, usually JSON or XML (CycloneDX publishes examples), lists package names, types, locations and checksums. Like a label it does not know about your allergies, here CVEs. Every security scanner does the same trick internally: inventory the packages, match them against databases of known vulnerabilities. The advantage of keeping the SBOM is that you can re-run the matching whenever a new CVE drops. When the next curl advisory lands, the question of which of your apps are affected becomes a database query rather than an afternoon.

## What does the base image do to a clean app?

The demo app is `worker.py`, written by Jérôme Petazzoni for Kubernetes demos. Same Dockerfile, only the `FROM` line changes, and the app runs fine in all three images. He generated SBOMs with Syft and scanned them with Grype (chosen for tidy slide output, not as an endorsement). The results, valid when he wrote the talk and likely worse since:

| Source | Critical | High | Medium |
|---|---|---|---|
| worker.py | 0 | 0 | 1 |
| python:latest | 21 | 359 | 519 |
| python:3.9.18-slim | 1 | 11 | 28 |
| python:alpine | 0 | 1 | 18 |

Size tells the same story: the Alpine build is roughly 110 MB, the `python:latest` build almost 1.5 GB, so more than 1.3 GB of software the app never uses. Yes, it is a container and isolated, he says, but anyone who compromises the app finds a well-stocked toolbox inside, and with that many vulnerabilities getting in is not hard either. Switching the base image needs no code change at all. Even the Alpine image was a bit stale, with fixes already available for nine of its known vulnerabilities.

## Keep the SBOM, let a tool watch it

Being, in his words, a bit lazy, he lets tools do the re-evaluation. Dependency-Track stores SBOMs, pulls fresh vulnerability data from several sources about every 24 hours, and opens tickets or sends notifications when a new match appears. Renovate can automate the upgrades.

SBOMs also travel. The US federal government expects vendors to provide them before it buys software, projects publish them on GitHub so you can analyse before you install, and container registries can now store them next to images (Docker's build attestations, sbom-oci), so a Kubernetes cluster can check an image before it deploys rather than after.

One caveat he is careful to make: a clean CVE report says the components are not known to be vulnerable. It does not prove the code is free of malicious logic.

## Which tools?

His starter list: Syft, Microsoft's sbom-tool, Kubernetes' bom and the sbom-operator for generating; sbom-oci and Docker attestations for storing; Dependency-Track, Trivy and KubeClarity for analysis. Trivy fits pipelines well because it generates and scans in one go and can fail a build on a critical CVE. His warning: "there are many scanners, but there are not all good." Some only understand Java, some read `requirements.txt`, some only scan Debian or RPM packages, so benchmark a few against your own stack.

## Who should watch

Python developers who ship containers and have never looked at what their base image brings along, and anyone asked by a customer or procurement team to prove their software is safe. It is an awareness talk with one memorable demo, not a deep supply-chain security course.

## Related Conf42 talks

- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023.
- Sven Ruppert on [supply chain security in open source projects](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects) at Conf42 Cloud Native 2023.

[Watch Marco Verleun's talk](https://www.conf42.com/Python_2024_Marco_Verleun_prove_safety_software)

[Watch the talk on YouTube](https://youtu.be/jWeOeN59n98).

## Watch the talk

[How to prove the safety of your software](https://www.conf42.com/Python_2024_Marco_Verleun_prove_safety_software) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
