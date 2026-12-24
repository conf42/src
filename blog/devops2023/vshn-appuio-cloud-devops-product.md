# VSHN built APPUiO Cloud docs-first and let Conway's law win

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/vshn-appuio-cloud-devops-product

In short: Adrian Kosmaczewski (VSHN AG) at Conf42 DevOps 2023 on building the APPUiO Cloud OpenShift platform with the Three Ways, async work and trust

The first thing VSHN built for its new OpenShift platform was not a cluster. It was the documentation. At Conf42 DevOps 2023, Adrian Kosmaczewski, Developer Relations at VSHN AG, tells how the 50-person Zurich company that calls itself The DevOps Company used Gene Kim's Three Ways to build APPUiO Cloud with a small team, fully async, and why he thinks writing skills and trust matter more than any tool in the stack.

It is a company story, so expect some pride and a product at the end, but the process details are concrete and transparently shared.

## What kind of company builds like this?

VSHN (pronounced like vision) was founded in 2014, has been self-funded since day one, and profitable and growing since 2017. It sells DevOps as a service around Kubernetes and OpenShift; "Everything we do runs on Kubernetes," Kosmaczewski said. Decisions are made by consensus under sociocracy, with any employee able to file a VSHN Improvement Proposal as a Jira ticket. The company handbook runs to 573 pages in print. It worked remote and asynchronous before the pandemic, so when Switzerland sent everyone home in March 2020, nothing changed.

## Why a new product instead of a migration?

APPUiO, a 2016 joint venture with Puzzle ITC, packages Red Hat OpenShift for companies without the staff or budget to run it, as a shared public platform, managed clusters or self-managed with training. APPUiO Public ran on OpenShift 3. Given the architectural changes in OpenShift 4, they built APPUiO Cloud from scratch rather than migrating it, launched it in September 2021, moved customers over, and fully decommissioned APPUiO Public in September 2022. It is an entry-level, pay-per-use platform for the long tail of OpenShift users (startups, CI/CD, mobile back ends, education, resellers), running in cloudscale.ch's Aargau zone and Exoscale's Geneva zone, with honest restrictions: best-effort SLA, fair-use policy, no privileged containers and 72 hours of log retention.

## The principles of flow: write it first

The first value stream was the product documentation, written and commented on asynchronously until everyone agreed, from product owners to the DevOps engineers who would run it. Then they structured the team before designing the system, so the architecture mirrors the team on purpose. "We do not fight Conway's law. We embrace it," Kosmaczewski said at Conf42 DevOps 2023. The output is three public documentation sites, for product owners, system engineers and end users, which he calls great marketing tools.

Automation comes from Project Syn, the GitOps tool suite VSHN started in 2019 to manage hundreds of clusters from one place: commit to Git, and within seconds every cluster has the change. They use it to roll the same Kyverno security policies out to every zone, and to write down the differences between the two cloud providers.

## The principles of feedback: everything as code

Observability was built in from the start, reusing OpenShift's management stack. Policies, builds, configuration, infrastructure and documentation all live in Git, with GitLab CI building, testing and deploying them. Even the docs are pipelines: AsciiDoc sources, Antora to assemble them, and style and syntax checks on every push.

## Continual learning: the CPU pricing mistake

The best story is a failure. After launch, they found their pricing had not accounted for CPU requests properly, and some users were consuming disproportionate amounts of CPU without knowing it, with VSHN covering the cost. The fix, from May 2022, counts CPU requests beyond the zone's fixed memory-to-CPU ratio as memory-equivalent usage. They changed the cluster policies, updated the docs, told every customer openly, and absorbed some of the cost. "We didn't lose a single customer because of it," he said.

## Crunchy details

The team, called Aldebaran, was one project and product manager (CTO and co-founder Tobias Brunner), one product owner, three core DevOps engineers (six now) and a system architect, plus three to five engineers from other teams and marketing and sales help. The stack: Red Hat OpenShift 4.11, Kyverno, Keycloak, Vault, Rook (which won their storage benchmark against Ceph and Longhorn), Isovalent Cilium Enterprise, K8up for backups (a CNCF sandbox project VSHN started), Project Syn and Antora. First discussions were in February 2021; later came AppCat for requesting S3 buckets and databases in YAML, the Vertical Pod Autoscaler and user workload monitoring.

## Can anyone copy this?

Yes, with three caveats: writing skills (documentation is a deliverable, reviewed and proofread, not a chore), the cloud native open source ecosystem to stand on, and trust, which he ranks above flat hierarchies. "You cannot really go full async if you do not trust your teams."

## Who should watch

Engineering leaders curious about async, consensus-run teams, and platform teams launching an internal or public product. Skip it if you want a deep technical OpenShift build.

## Related Conf42 talks

- Roberth Strand on [actual GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes) at Conf42 DevOps 2023.
- JJ Asghar on [using GitOps to wrangle clusters and projects](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects) at Conf42 Cloud Native 2022.
- Tomasz Manugiewicz on [trust-driven DevOps transformation](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice) at Conf42 Chaos Engineering 2023.

[Watch Adrian Kosmaczewski's talk](https://www.conf42.com/DevOps_2023_Adrian_Kosmaczewski_creating_products_vshn)

[Watch the talk on YouTube](https://youtu.be/k62u_Adl0jE).

## Watch the talk

[Creating Products through DevOps: The Story of VSHN](https://www.conf42.com/DevOps_2023_Adrian_Kosmaczewski_creating_products_vshn) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
