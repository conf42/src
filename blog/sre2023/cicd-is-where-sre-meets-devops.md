# Every SRE practice is a change, and CI/CD is where changes travel

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/cicd-is-where-sre-meets-devops

In short: Safeer CM (Flipkart, CD Foundation) and Garima Bajpai (Crowdbyte Solutions) at Conf42 Site Reliability Engineering 2023 on CI/CD as the SRE-DevOps overlay

The SRE-versus-DevOps debate usually ends in a Venn diagram. At Conf42 Site Reliability Engineering 2023, Safeer CM, Senior Staff SRE at Flipkart and a CD Foundation ambassador, and Garima Bajpai, founder of the Canada DevOps Community of Practice (Crowdbyte Solutions), drew it differently: the overlap between the two is change, and the pipeline that carries change, CI/CD, is where the two disciplines actually meet.

The talk comes in two halves. Safeer covers the here and now: which SRE and DevOps practices run through the pipeline. Garima takes the longer view: operating models, measurement beyond DORA, SBOMs and net zero.

## Why is change the common thread?

Safeer starts with two short lists. The SRE principles from the Google SRE book: embracing risk, SLOs, eliminating toil, monitoring, release engineering, automation and simplicity. The common DevOps practices: collaboration, continuous improvement, monitoring and automation. The two meet on shared ownership, observability (SLOs on the SRE side, DORA metrics on the DevOps side), automation and platform engineering, and above all on change.

Change is what delivers business value, whether new features or stability work. It is also what causes outages, bugs, SLA breaches and lost reputation. Software change management (Git, pull requests, peer review) tracks and accepts the risk; release management takes it the rest of the way. CI/CD, in Safeer's words, "is the vehicle of all changes in your software infrastructure," he said at Conf42 Site Reliability Engineering 2023. Both disciplines also prefer small incremental changes, and the only way to do that sustainably is a fully automated pipeline.

## Which practices live in the pipeline?

His tour of the overlay:

- **Testing.** Functional tests (unit, integration, smoke, regression) mostly run in CI; non-functional tests (performance, scalability, resilience, security) run at different deployment stages, some after production deploys. In organisations with both teams, DevOps usually drives the functional side and SRE the non-functional one.
- **Application configuration.** Config files, environment variables, external key-value stores or feature flags: pick a method, stay consistent, and make every change versioned and auditable.
- **Infrastructure.** Configuration management (Ansible playbooks, Salt states) for bare metal and VMs; infrastructure as code with Terraform or AWS CloudFormation; network as code for devices.
- **GitOps.** Desired state declared, versioned and immutable in Git, pulled automatically by agents that continuously reconcile drift. A CI/CD system is the natural way to implement it.
- **Everything as code.** Policy as code, SLOs as code (tracking SLOs across many services by hand gets tricky), dashboards and observability config as code, and the pipelines themselves as code, which makes onboarding new projects easier.

His summary: codify as many SRE and DevOps practices as you can, and let the pipeline evolve as the organisation's maturity grows. He also introduces the Continuous Delivery Foundation, the Linux Foundation's vendor-neutral home for Jenkins, Jenkins X, Screwdriver, Spinnaker, Tekton, Pyrsia, Ortelius, Shipwright and CDEvents.

## What comes after DORA?

Garima frames the pressure on both disciplines: exponential tool growth in roughly a decade, complexity and cognitive load, cloud costs pulling finance and engineering together (FinOps), and a skills shortage. She reads the history as two reinforcing pushes: DevOps for developer productivity and lead time, SRE for reliability and customer experience. To get the full value of DevOps at scale, she argued, SRE has to be built in: "the integration of SRE practices is essential. Everybody agrees to that today," Garima Bajpai said at Conf42 Site Reliability Engineering 2023.

Her caution is the law of diminishing returns: past a point, more tools, people and practices lower productivity. To find the optimal operating model, ask why you deploy, what (monoliths or microservices), where, across how many clouds, and how often. The common core she proposes is continuous delivery built on the four GitOps-style principles: declarative, versioned and immutable, pulled automatically, continuously reconciled.

For measurement she argues for going beyond DORA. Functional advancements include cross-cloud ("supercloud") delivery, event-driven pipelines, progressive delivery combined with machine learning, and the SBOM. She cites Gartner: by 2025, 60% of organisations buying mission-critical software would mandate SBOM disclosure in their contracts, up from less than 5% in 2022. Operational measures include portability, flow-optimised and observable delivery, resource-optimised infrastructure and real-time scaling. She closes with net zero: map the carbon footprint of products and services, find hotspot features and decarbonise them, with SRE leading the way.

## Who should watch

Platform and SRE leads deciding what belongs in the pipeline versus in a runbook, and anyone explaining to management why SRE and DevOps teams should share one delivery system. The first half is concrete; the second is strategic and forward-looking, so expect frameworks rather than YAML.

## Related Conf42 talks

- Craig Risi on [automated quality gates in CI pipelines](https://www.conf42.com/Site_Reliability_Engineering_2023_Craig_Risi_automated_quality_gates_ci_pipelines) at Conf42 SRE 2023.
- Pawel Piwosz on [CI/CD at enterprise level](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level) at Conf42 DevOps 2023.
- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.

[Watch Safeer CM and Garima Bajpai's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Safeer_CM_Garima_Bajpai_cicd_sre_devops_overlay)

[Watch the talk on YouTube](https://youtu.be/lL_vsqhja3U).

## Watch the talk

[CICD - The SRE-DevOps Overlay](https://www.conf42.com/Site_Reliability_Engineering_2023_Safeer_CM_Garima_Bajpai_cicd_sre_devops_overlay) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
