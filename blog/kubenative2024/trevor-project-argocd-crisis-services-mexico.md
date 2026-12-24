# How The Trevor Project took crisis services to Mexico on Argo CD

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/trevor-project-argocd-crisis-services-mexico

In short: Paul Pham and Alfredo Pizana (The Trevor Project) at Conf42 Kube Native 2024 on moving crisis services to Kubernetes and Argo CD to launch in Mexico.

Some launch dates are set by the business; this one was set by the calendar. At Conf42 Kube Native 2024, Paul Pham, Engineering Manager, and Jesus Alfredo Pizana Espinosa, Technical Lead, both at The Trevor Project, explained how the LGBTQ+ suicide prevention nonprofit moved its crisis services off a managed Salesforce platform onto an open source stack of Kubernetes, Argo CD and Terraform, and went live in Mexico on National Coming Out Day, October 11, 2022. Since then the platform has supported more than 20,000 young people in Mexico.

It is a rare Kubernetes talk where the SLO has a human on the other end, and the lessons are the ones any small team learns when it adopts GitOps under a hard deadline.

## Why leave Salesforce?

The Trevor Project took its first phone call on August 11, 1998, and has since added SMS and web chat. Its US crisis services ran on a managed Salesforce service that connected young people with counselors and kept case records. That works for one country. For a global expansion, Paul said, it would take too long to scale and to maintain separate instances per country.

Choosing where to go first was its own project: the team started from 194 countries and used five criteria (safety, scale, equity, language and learning) to narrow the list to Mexico and the Philippines. Mexico went first as a neighbouring country where operations could be set up safely. The result was the global platform, also called CSM (crisis services management), built to be scalable, highly available, multi-language and multi-channel.

## What does the stack look like?

Alfredo walked through the architecture:

- **GCP** for infrastructure, **GitHub** for source and GitHub Actions for CI/CD.
- **Terraform** for infrastructure as code, with templated cluster definitions driven by variables for environment and region.
- **Kubernetes**, with one cluster for the UI and one for the backend, per environment (QA, dev, staging, production).
- **Argo CD** for continuous delivery into those clusters.
- **Twilio** as the contact centre platform, handling SMS, WhatsApp and web chat in real time.
- **MongoDB** for persistence and **Redis** for caching.

Application manifests are built with Kustomize: a base plus per-application overlays, rendered into real manifests with config maps, deployments and external secrets. Before Argo CD, the team generated those files with scripts, which was tedious and error-prone. Argo CD follows the GitOps pattern of treating the repository as the source of truth, so branches and tags map to versions per environment, and its UI shows at a glance which services are healthy, out of sync or crash-looping during a release.

## What went wrong along the way?

Three challenges, honestly stated. A strict launch date meant defining an MVP and choosing tools that cut delivery time. The team lacked experience with the open source stack and learned it while building. And during the migration they maintained up to 10 repositories, carrying data from the old platform to the new one, before consolidating into monorepos.

The lessons follow directly. Paul was candid about cutting corners: "we were deploying manually instead of, sometimes going through the whole pipeline." So: upskill engineers, product managers and the rest of the team on new technology before the project, not during it. Add observability as part of the launch rather than after the first outages, since knowing whether pods are up, and for how long, is what speeds up root cause analysis across several clusters. And track costs. As a nonprofit, they want to autoscale pods with traffic, scaling down when it is quiet, to keep service quality without paying for idle compute.

## What did it achieve?

Two numbers: more than 20,000 young people in Mexico supported with the help of specialised counselors, and a platform that sustainably scales to more than 1,500 chats per month.

## Who should watch

Small platform teams adopting Argo CD and Kustomize on a deadline, and nonprofit engineers weighing a managed SaaS platform against an open source stack. The architecture is conventional; the context and the candour are what make it worth the time.

## Related Conf42 talks

- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.
- Yuriy Bezsonov on [scaling multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops) at the same event.
- Ramesh Patel on [Argo CD for event-based microservices](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices) at Conf42 Cloud Native 2022.

[Watch Paul Pham and Alfredo Pizana's talk](https://www.conf42.com/Kube_Native_2024_Paul_Pham_Jesus_Alfredo_Pizana_Espinosa_argocd_kubernetes_crisis_intervention)

[Watch the talk on YouTube](https://youtu.be/3kSAYOaXbR0).

## Watch the talk

[Utilizing ArgoCD & Kubernetes to provide and expand Suicide Prevention and Crisis Intervention Services for LGBTQ+ Youth](https://www.conf42.com/Kube_Native_2024_Paul_Pham_Jesus_Alfredo_Pizana_Espinosa_argocd_kubernetes_crisis_intervention) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
