# Humana put the change board inside the pipeline, and patented it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/humana-greenlight-api-pipeline-compliance

In short: Rupesh Kumar and Andrew Foster (Humana) at Conf42 DevOps 2023 on scaling DevOps in a regulated insurer with Greenlight API, a pipeline compliance gate

In a regulated health insurer, releasing software usually means leaving your pipeline to fill in a change ticket. Humana decided its engineers should never have to. At Conf42 DevOps 2023, Rupesh Kumar, Principal DevOps Engineer, and Andrew Foster, Director of DevOps Engineering, both at Humana, describe how the Fortune 41 company scaled DevOps from 2018 onwards, with a patented pipeline task called Greenlight API that encodes the company's SDLC, security and change rules so a release can go to production straight from the pipeline.

## What does DevOps look like at an insurer?

Humana serves 5.1 million individual and group Medicare Advantage members, plus military families through Tricare, and works with the federal government, so traceability and audits are not optional. Foster's team owns all the DevOps platforms across open systems, mainframe and Salesforce, and calls itself the IT team for the IT teams. Its mission: give engineers the most compelling development experience possible, and get out of their way.

Kumar opens with culture: "we say that culture is pretty much everything to do with DevOps," he said at Conf42 DevOps 2023, tying Humana's company values (cultivate uniqueness, rethink routine, inspire health, thrive together, pioneer simplicity) to the DevOps model the team runs: listen to engineers actively, empower them with tools and platforms, guide them with standards for branching, progressive delivery, GitOps, environments and microservices, measure with data and OKRs, and improve by cutting cognitive load.

## Three moves that made it scale

Foster credits three things.

- **Alignment and feedback.** In 2018 Humana achieved unusual alignment across its engineering community, then kept it with tight feedback loops: regular updates to leaders and regular sessions with engineers.
- **Engineer-first platforms.** The rule from the start: to release to production, an engineer should never leave their native tooling for a CMDB or change management tool. Security and quality posture has to show up inside the workflow, with separate experiences for open systems, mainframe and Salesforce engineers.
- **Automated SDLC and smaller releases.** One component, one repo, one pipeline, which maps source code to application components and pushes teams towards smaller, more iterative releases.

## How does Greenlight API work?

Greenlight API (GLAPI, US patent 11467810) is a required, enforced task in every pipeline. From the first commit and build, it tells developers which parts of the Humana SDLC they have satisfied and which they have not, across plan, build, accept, deploy, run and feedback. Its checks include traceability to a business requirement, source code policy, security and quality scanning, releasing from the main branch, unit test coverage, no open defects, security and performance gates, approval validation and release within a maintenance window. An integration with ServiceNow opens the change order automatically and sends it through approval.

The result, in Foster's words: "So literally, DevOps do not have to leave their pipeline interface to release software in a certified and trusted way at Humana."

## What's in the open systems toolchain?

The developer experience is a fully integrated stack: Azure Repos and GitHub for code, Azure Boards for planning, Azure Pipelines for CI and CD, SonarQube, Checkmarx, AppScan, Contrast and Burp Suite for code and runtime security, JFrog Artifactory and Xray for open source packages and CVE blocking, LaunchDarkly for feature flags, qTest and Azure Test Plans, Tosca and Selenium for testing, LoadRunner, Dynatrace and Keptn for performance testing and SLO enforcement, and Splunk for events. A developer control plane lets teams self-serve things like SonarQube projects and Artifactory repos. Teams own their pipelines, because the pipeline is part of the application; Greenlight API is the guardrail on that ownership.

## What did it deliver?

Kumar puts the scale at more than 1,600 applications and components, more than 300 teams, more than 10 million lines of code, over 17,000 CI/CD pipelines and over 24 tools run by the DevOps platform team. For teams fully adopting the DevOps capabilities, they report a 56% improvement in automation over manual release processes, a better than 80% improvement in process, wait and lead time, and more than 97% of eligible releases going to production through DevOps pipelines month over month. Kumar closes with the reminder that "DevOps is certainly a journey and not a destination."

## Who should watch

Platform and DevOps leads in regulated industries who are stuck between auditors and engineers. It is an enterprise case study rather than a technical deep look at GLAPI's internals, but the list of automated checks alone is worth stealing.

## Related Conf42 talks

- Pawel Piwosz on [planning CI/CD at enterprise level](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level) at Conf42 DevOps 2023.
- Tomasz Manugiewicz on [DevOps transformation in practice](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice) at Conf42 Chaos Engineering 2023.
- Abby Bangser on why [platforms are experiences, not tools](https://www.conf42.com/Cloud_Native_2023_Abby_Bangser_platforms_tools_experiences_kubernetes_foundation) at Conf42 Cloud Native 2023.

[Watch Rupesh Kumar and Andrew Foster's talk](https://www.conf42.com/DevOps_2023_Rupesh_Kumar_Andrew_Foster_humana_devops_journey)

[Watch the talk on YouTube](https://youtu.be/YJ-AW7hwKhQ).

## Watch the talk

[Humana DevOps Journey - The Road Less Traveled](https://www.conf42.com/DevOps_2023_Rupesh_Kumar_Andrew_Foster_humana_devops_journey) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
