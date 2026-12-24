# Golden path templates that hand developers a VM or an AI app

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/backstage-developer-hub-golden-paths

In short: Cedric Clyburn and Valentina Rodriguez Sosa (Red Hat) at Conf42 Platform Engineering 2024 on platform as a product, Backstage and golden paths

Building an app used to mean opening an editor. Now it means Podman or Docker, a registry, somewhere to run containers, CI/CD, and a lot of YAML. Cedric Clyburn, Senior Developer Advocate at Red Hat, and Valentina Rodriguez Sosa, Principal Technical Marketing Manager at Red Hat, used their Conf42 Platform Engineering 2024 talk to show the platform-as-a-product answer: an internal developer portal built on Backstage whose golden path templates provision a virtual machine or scaffold an AI app with the organisation's practices baked in.

It is a Red Hat talk, and the demos run on Red Hat Developer Hub and OpenShift; the principles and the Backstage parts apply to any portal.

## Where does the developer's time go?

The opening is a two-hander. Cedric lists the stack he has to learn before shipping an internal tool; Valentina adds Tekton pipelines, Argo CD, Helm charts, Grafana, Istio and Kafka. "I'm starting to feel a little bit overwhelmed," Cedric Clyburn said at Conf42 Platform Engineering 2024, and the CNCF project map makes the point for him.

The numbers on the slides come from a Salesforce productivity survey: more than three-quarters (76%) of organisations say cognitive load is high enough to hurt productivity, and 39% point to rising workload and demands from other teams. The traditional model doesn't help: requirements up front, requests by ticket, problems fixed after the fact. Valentina has seen worse: "a customer had sometimes months waiting just to have access to a cluster".

## Platform as a product, defined

They borrow Evan Bottcher's 2018 definition: a digital platform is a foundation of self-service APIs, tools, services, knowledge and support, arranged as a compelling internal product. The product operating model swaps tickets for on-demand automation and fixed requirements for continuous review of user needs. The slides quote Gartner naming platform engineering a top 10 strategic technology trend for 2024, and an IDC prediction that by 2027 70% of enterprises will adopt a composable, internal-facing app platform.

The iceberg slide is the useful mental model: under the portal sit identity and RBAC, compute, network and storage, source control, artifact and image builders, CI, artifact storage, observability, CD, security scanning, and services such as DBaaS or Kafka-as-a-Service. The portal's job is to hide that weight. The pillars of the internal platform: onboarding, code time (a fast inner loop), build time (consistent promotion) and run time (monitoring and logging).

## What Backstage brings

Backstage, created at Spotify and now a CNCF project, has five parts: the software catalog (ownership and metadata for services, sites, libraries, pipelines), plugins (190-plus from the community), software templates (the golden paths), TechDocs, and search.

Valentina's demo walks Red Hat Developer Hub: a customisable home page, the catalog with tags and filters, RBAC so teams only see their own components, API contracts, learning paths and a tech radar. Then a template provisions a medium RHEL virtual machine through OpenShift Virtualization; as the developer she can only pick its name, while the platform team fixes storage, size, cluster and namespace. The VM then shows up with its topology and a VNC console.

Cedric's demo scaffolds a Python Flask app that calls a model served on the cluster with KServe, with source repo, GitOps manifests and pipelines generated from a template.yaml. The app produces photos of Teddy on the beach, which is as good a smoke test as any.

## Security, shifted left

The security slide is a shopping list of open source: Keycloak for SSO, Sigstore for signing, KubeLinter for Kubernetes YAML, Tekton Chains and Konflux, Project Quay and Clair for image scanning, Argo CD for drift, Open Policy Agent, Falco at runtime, StackRox, and GUAC for security metadata. Their best practices: shift security left, find your personas and champions, start small with TechDocs and evolve into templates, and keep one portal.

## Who should watch

Teams about to stand up Backstage or evaluating Red Hat Developer Hub, and anyone who needs a clear pitch for platform as a product. The principles section is short; most of the value is in seeing templates work end to end.

## Related Conf42 talks

- Cansu Kavili Ornek and Val Yonchev on [Team Topologies principles for platform engineering](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering), from the same event.
- George Hantzaras and Dan Mckean on [internal developer platforms with Kubernetes operators](https://www.conf42.com/Cloud_Native_2024_George_Hantzaras_Dan_Mckean_internal_developer_kubernetes).
- Edidiong Asikpo on [closing the developer experience gap of Kubernetes development](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap).

[Watch Cedric Clyburn and Valentina Rodriguez Sosa's talk](https://www.conf42.com/Platform_Engineering_2024_Cedric_Clyburn_Valentina_Rodriguez_Sosa_platform_empower_experience)

[Watch the talk on YouTube](https://youtu.be/LCSlQ9Qs8gU).

## Watch the talk

[Breaking Down the Principles of Platform Engineering: How to Empower Developer Experience](https://www.conf42.com/Platform_Engineering_2024_Cedric_Clyburn_Valentina_Rodriguez_Sosa_platform_empower_experience) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
