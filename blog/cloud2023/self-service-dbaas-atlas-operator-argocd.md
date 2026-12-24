# A self-service DBaaS is a YAML file, a Git repo and an operator

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/self-service-dbaas-atlas-operator-argocd

In short: George Hantzaras and Dan Mckean (MongoDB) at Conf42 Cloud Native 2023 on building a self-service DBaaS with the Atlas Kubernetes Operator and Argo CD

Every internal developer platform eventually gets the same ticket: a team needs a database, and needs it today. At Conf42 Cloud Native 2023, George Hantzaras, Director of Engineering for Kubernetes at MongoDB, and Dan Mckean, Senior Product Manager at MongoDB, show how to stop answering it by hand: a developer commits a short custom resource to a Git repo, Argo CD applies it to the cluster, and the MongoDB Atlas Kubernetes Operator turns it into a managed database through the Atlas API.

It is a compact talk, under half an hour, and about two-thirds of it is vendor-neutral thinking about why a database-as-a-service (DBaaS) is the hardest part of an IDP. The last third is MongoDB's own tooling, so expect Atlas to be the database in the example.

## Why build the platform on Kubernetes at all?

Their opening number comes from internaldeveloperplatform.org: 95% of internal developer platforms are built on top of Kubernetes. The reason they give is less about containers and more about extensibility. An operator extends the Kubernetes control plane with product-specific logic, paired with custom resources that describe what you want; the operator watches those resources and acts on them, from deploying an app to taking a backup or running an upgrade.

The part that matters for a DBaaS is that operators can manage things that don't live in the cluster at all. A custom resource can describe a database running in a managed cloud service, and the operator calls that service's API to make reality match. The payoff, in their words, is that external resources get "the same tooling, processes, permissions and automation" as everything else in the cluster.

## Why is the database the risky part of an IDP?

Most applications need a database, and databases are among the most complex services to deploy and run, especially on day two: upgrades, backups, resizing. That makes centralising them valuable, and also dangerous. The questions they raise are the ones platform teams actually argue about: how much configuration do you expose? Security, sizing, performance, backup, sharding and resilience are each a knob a developer can get wrong.

Their observation is that many companies settle on fairly strict templates, such as T-shirt sizes for database deployments with guidance on which size suits which use case. Troubleshooting is the other tension: least privilege says few people should hold the keys, but a central team holding all of them becomes the bottleneck. The common split they describe is loose rules in pre-prod, where developers can break things and fix them, and tight rules in production.

## Self-service, but with oversight

Dan Mckean said at Conf42 Cloud Native 2023: "Self service is nearly always faster, as we haven't got to wait for someone else to become free to do what we need them to." It also frees the central team to work on support and on improving the platform instead of fulfilling requests.

They list three ways to offer it, each trading central-team effort against how much the user must know: published assets such as Helm charts that users customise themselves, a GitOps workflow with Argo CD or Flux, or a portal or marketplace that hides the complexity entirely.

## The build: YAML, Git, Argo CD, operator

The architecture has three steps: the developer defines what database the application needs, the request becomes a resource Kubernetes understands, and Kubernetes creates the deployment. With the operator alone, that resource is an `AtlasDeployment` custom resource: a name, an instance size, a cloud provider and a region, applied with `kubectl`. The operator compares desired and current state and calls the Atlas API.

That still leaves every developer holding a YAML file locally and running `kubectl` by hand, so the second half of the design moves it into GitOps. The prerequisites are an Atlas account and API key, a Kubernetes cluster with the Atlas Kubernetes Operator installed, Argo CD, a dedicated infrastructure-as-code repository and an Argo CD Application pointed at it (repo URL, revision, sync policy). From there, the flow is a pull request: merge to the watched branch, Argo CD syncs the new custom resource, the operator creates the cluster, users and databases. Code review becomes the approval process, which is a neat way to get central oversight without a ticket queue.

## Who should watch

Platform engineers designing the data layer of an IDP, and anyone weighing how much database configuration to expose to product teams. The first half applies to any database and any operator; the second half is most useful if you run MongoDB Atlas. The pattern of operator plus GitOps for external resources carries over to other managed services.

## Related Conf42 talks

- The same pair returned with [Building Internal Developer Platforms with Kubernetes Operators](https://www.conf42.com/Cloud_Native_2024_George_Hantzaras_Dan_Mckean_internal_developer_kubernetes) at Conf42 Cloud Native 2024.
- Natalie Pistunovich on [building a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database).
- Utibeabasi Umanah on [GitOps, Kubernetes and Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd).

[Watch George Hantzaras and Dan Mckean's talk](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform)

[Watch the talk on YouTube](https://youtu.be/i46WnADIn6c).

## Watch the talk

[Building a self service DBaaS for your Internal Developer Platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
