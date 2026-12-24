# One YAML claim, 285 lines of Crossplane, zero tickets

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/platform-as-kubernetes-api-crossplane

In short: Piotr Zaniewski (Loft Labs) at Conf42 Platform Engineering 2024 on designing a platform as an API, demoed with Port, Argo CD, Crossplane and vCluster

The complexity of cloud infrastructure never disappears; a good platform just decides who gets to look at it. At Conf42 Platform Engineering 2024, Piotr Zaniewski, Head of Engineering Enablement at Loft Labs, argues that the way to build an internal infrastructure platform is to design it as an API, and then proves it with a live demo where a developer clicks one button and gets an app, an Azure storage account, a Grafana dashboard and a private virtual Kubernetes cluster.

The talk is roughly half principles, half demo, and the demo is the reason to watch.

## Which kind of platform is this about?

Zaniewski separates three kinds. Business platforms like Uber or DoorDash connect consumers and vendors. Domain-specific platforms wrap cross-cutting business functions, such as a mapping service handling geofencing and address translation. Domain-agnostic platforms are the building blocks underneath, infrastructure or security, and that is his subject.

Why build one if you already have AWS or Azure? Because the cloud is built for every customer at once, so it exposes far more than your developers need. A platform isolates the useful parts so developers do not have to learn Kubernetes or a catalogue of cloud services before shipping.

His six building blocks: a self-service portal (which can be a web UI, a script or a bare API), an abstraction layer of programmatic APIs over existing ones, automated GitOps-style workflows, monitoring and observability with rollbacks and canaries, security and governance including tenant isolation and audit trails, and a product organisation that keeps the platform evolving.

## Why Kubernetes as the contract?

The key principle is API-driven design, the way every successful cloud exposes itself. Zaniewski frames an API as a pipeline: developers on one end with whatever interface they like, outbound processes on the other talking to Argo, Kubernetes or a cloud.

In the demo, platform and developers agree on the Kubernetes-style API. Kubernetes already exists, has a strong ecosystem, and lends itself to custom APIs via CRDs. The developer's entire request is a small YAML file, an app claim custom resource, with a spec holding three parameters (a connection string name, an image, a port) and a namespace hard-coded for the team.

## What happens after the click?

The flow, step by step:

1. The developer picks an action in Port, a developer portal similar to Backstage, and accepts the defaults.
2. Port kicks off a CI pipeline that opens a pull request with the claim against an apps-deployment repository.
3. The platform team reviews and merges (optional, but shown).
4. Argo CD picks up the change and applies it to the cluster.
5. Crossplane, with its Azure provider and functions for Kubernetes, Helm and HTTP, reconciles everything: an Azure resource group and storage account, the app's three replicas, an ingress, a vCluster and a Grafana dashboard scoped to the team's namespace.
6. A Slack notification tells the developer the app is up and how to connect to their vCluster.

The developer then creates a blob with `kubectl apply` on another tiny YAML, refreshes, and the Node.js app reads it. Deleting is the mirror image: another Port action, another PR, and Argo CD and Crossplane remove both the Kubernetes resources and the cloud infrastructure.

The best detail: the whole thing ran on a local kind cluster on his laptop. AKS, EKS or GKE would work the same way.

## Where did the complexity go?

Into a Crossplane composition of 285 lines of YAML, owned by the platform team. That is the honest trade: developers write ten lines, platform engineers maintain the composition that turns them into an account, a service, an ingress, a deployment, a namespace, a vCluster and a container.

He calls out two wins beyond speed. Ticket waits vanish because the vCluster gives developers admin-level freedom in a sandbox, so they stop asking for ingress controllers to try out. And it follows zero-trust thinking: developers never needed Azure access at all. Pull requests double as the messaging system between teams: actionable messages that developers send and the platform team reviews.

His closing quip lands well for 2024: "we didn't even mention AI once," Zaniewski said at Conf42 Platform Engineering 2024.

## Who should watch

Platform engineers choosing between a portal-first and an API-first design, and anyone who wants to see Crossplane, Argo CD, Port and vCluster wired end to end without slides doing the heavy lifting. If you already run Crossplane compositions in production, the principles section will be familiar; the demo is still a tidy reference.

## Related Conf42 talks

- Yuriy Bezsonov on [Kubernetes deployment from platform to API](https://www.conf42.com/Platform_Engineering_2024_Yuriy_Bezsonov_kubernetes_deployment_api), the same event.
- Harel Safra on [creating Terraform providers when infrastructure as code ends](https://www.conf42.com/Platform_Engineering_2024_Harel_Safra_terraform_providers_guide).
- Leonardo Murillo on [multi-cloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2) at Conf42 Cloud Native 2021.

[Watch Piotr Zaniewski's talk](https://www.conf42.com/Platform_Engineering_2024_Piotr_Zaniewski_cloudnative_kubernetes_platforms)

[Watch the talk on YouTube](https://youtu.be/HQNeAZUXzbk).

## Watch the talk

[How to Build Cloud-Native Platforms with Kubernetes](https://www.conf42.com/Platform_Engineering_2024_Piotr_Zaniewski_cloudnative_kubernetes_platforms) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
