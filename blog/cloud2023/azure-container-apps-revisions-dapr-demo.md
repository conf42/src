# Kubernetes features without the Kubernetes chores, on Azure Container Apps

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/azure-container-apps-revisions-dapr-demo

In short: Bojan Vrhovnik (Microsoft Azure) at Conf42 Cloud Native 2023 on running revisions, autoscaling, secrets and Dapr in Azure Container Apps without touching a cluster

At Conf42 Cloud Native 2023, [Bojan Vrhovnik](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps), Senior Cloud Solution Architect at Microsoft Azure, took a three-service app from his laptop to Azure Container Apps (ACA) and fixed it one revision at a time. The takeaway: ACA gives you traffic splitting, KEDA-style autoscaling and a managed Dapr sidecar while the Kubernetes API server stays out of reach, which is the point.

It is a demo-heavy talk and a Microsoft product talk. Most of the runtime is spent in the Azure portal, so expect clicks, not YAML.

## Where does ACA sit next to AKS?

Vrhovnik's framing is control versus focus. Azure Kubernetes Service is infrastructure-focused: full access to the API server, high control over the cluster, node-based pricing, and you install and maintain KEDA, Dapr or a service mesh yourself. ACA is a serverless abstraction built on top of Kubernetes, priced on consumption, with Envoy (ingress and traffic splitting), KEDA (event-driven autoscale) and Dapr managed by the platform. You deploy with the portal, the CLI or infrastructure-as-code templates, and no Kubernetes manifests.

The use cases he lists are the usual suspects: public APIs with blue-green or A/B rollouts, web apps with custom domains and certificates, background jobs that scale down to zero when they finish, queue readers, and microservices that want retries and service-to-service calls without writing the plumbing.

## Environments are namespaces, revisions are snapshots

An environment is the virtual network boundary around a group of container apps, with shared logging to Log Analytics. In Kubernetes, he said, "we achieve the same logic with the use of namespaces."

Revisions are the part worth watching. Each one is an immutable snapshot of the container app. He builds a small ASP.NET Core app in two versions, deploys both as revisions, switches the app to multiple-revision mode and splits traffic 50/50, so every other refresh through the Envoy ingress shows a different page. No Helm charts, no Ingress objects. Then he adds an HTTP concurrent-requests scale rule with a minimum of two and a maximum of ten replicas.

## The bigger demo breaks on purpose

The second half deploys a work-task app: a web front end on SQL Database, an internal reports API, and a background stats service that writes daily JSON files. All three images come from Azure Container Registry, and the stats service gets no ingress at all. Nothing works at first, because nothing is configured, and the log stream tells you so.

The fixes come in order. Connection strings go into ACA secrets and get referenced from environment variables. "Connection strings are sensitive data so what we need to provide is a way to secure that data," Vrhovnik said at Conf42 Cloud Native 2023. The API key and hash salt follow, then the reports API URL, and the dashboard finally shows stats. The background service, which wrote to a local file system that no longer exists, gets a new image tag that writes to Azure Blob Storage.

## Why Dapr shows up at the end

The blob fix works, but it hard-wires a storage implementation and three new settings into the container. Swap the store for Cosmos DB and you rebuild the image again. "This is where DAPR shines," he said. With the Dapr sidecar enabled on the app, the code calls a generic state API over HTTP and the component in the environment decides it is Blob Storage, scoped to the one app allowed to load it.

The demo then fails in the most realistic way possible: the sidecar can't get a token. He creates a user-assigned managed identity, grants it a data contributor role on the storage account, puts its client ID in the component, attaches the identity to the app and restarts the revision. Then the request comes back. Continuous deployment from GitHub Actions, tagging images with the commit ID, closes the talk. The demo code is on his GitHub.

## Who should watch

Developers and platform teams on Azure who want containers in production without owning a cluster, and anyone curious what Dapr looks like when someone else runs it. Experienced Kubernetes operators who want API server access will find the AKS comparison the most useful five minutes.

## Related Conf42 talks

- Christophe Gigax on [Dapr architectures for cloud-native apps](https://www.conf42.com/Kube_Native_2025_Christophe_Gigax_dapr_architectures_cloudnative) at Conf42 Kube Native 2025.
- Siri Varma Vegiraju on [Dapr workflows that survive failure](https://www.conf42.com/Cloud_Native_2025_Siri_Varma_Vegiraju_workflow_dapr_failure) at Conf42 Cloud Native 2025.
- Sam Williams on [building a serverless-first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days) at the same event.

[Watch the talk on YouTube](https://youtu.be/-oyzSJKXlfU).

## Watch the talk

[Azure Container Apps – serverless container apps in action](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
