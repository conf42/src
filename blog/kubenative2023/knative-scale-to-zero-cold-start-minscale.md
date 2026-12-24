# Knative gives you scale-to-zero on your own cluster, and minScale to undo it

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/knative-scale-to-zero-cold-start-minscale

In short: Karan Jagtiani (HackerRank) at Conf42 Kube Native 2023 on running your own serverless platform on Kubernetes with Knative Serving, scale-to-zero and cold starts

Serverless from a cloud provider means someone else owns the knobs. At Conf42 Kube Native 2023, Karan Jagtiani, SDE 2 at HackerRank, shows how to run serverless inside your own Kubernetes cluster with Knative Serving: a pod that scales to zero while you watch, wakes up on a curl, survives a load test, and then gets a minimum scale so the cold start stops hurting. The pitch is control. With Knative you keep the scale-to-zero economics and decide how scaling behaves yourself.

It is an introductory talk with a hands-on demo on a local kind cluster, so you can follow along on a laptop.

## Why not just use Lambda?

He starts from the with-server world: provision a VM, configure it, install the app and its dependencies, then maintain and scale it forever. Serverless (AWS Lambda, GCP Cloud Functions, Azure and Vercel functions) moves all of that to the provider. "Contrary to popular belief, serverless is actually a misnomer," he said at Conf42 Kube Native 2023: the servers are still there, just behind the scenes.

The trade-off is that hands-off can become hands-tied. When the provider's scaling behaviour does not fit you, there is little you can change. Knative, an open-source serverless platform for Kubernetes written in Go, is the answer for teams that want that configuration in their own YAML.

## What does Knative Serving actually give you?

Knative has two parts, Serving and Eventing; the talk covers only Serving. Its features as he lists them: scale down to zero and back up, YAML-based configuration that looks like any other Kubernetes object, the same rollout strategies you know from Deployments, and easy integration with service meshes and monitoring, tracing and logging tools.

A Knative Service has revisions (versions of your app), a route and a URL. Traffic can be split between revisions, say 80% to one and 20% to the next, which makes A/B tests and canaries a matter of config.

## The demo: from zero to 4,390 requests per second

Prerequisites are Docker, kind and the Knative client `kn` (Homebrew on a Mac), plus the quickstart plugin. `kn quickstart kind` builds a kind cluster on Kubernetes 1.25.3, installs Knative Serving, the Kourier networking layer that exposes services outside the cluster network, and Eventing. A look at the knative-serving namespace shows the pods, services and horizontal pod autoscalers that manage the workloads.

The hello-world service is a short YAML file using the `serving.knative.dev/v1` API, which looks almost exactly like a plain Kubernetes manifest. He diffs before every apply (a habit worth stealing), applies, and watches the pod run, then terminate a few seconds later because nothing is calling it. `kubectl get ksvc` shows the URL; one curl returns a hello-world response and a pod appears again. Scale-to-zero, demonstrated rather than described.

Then a load test with hey: about 10 seconds at 100 concurrent requests. The slowest request took 1.6 seconds, and the report showed 4,390 requests per second in total.

## How do you kill the cold start?

That 1.6-second slowest request is the cold start: the first requests wait while Knative scales up from zero. The fix is a second YAML with autoscaling annotations:

- target of 10 concurrent requests per pod,
- target utilisation of 80%, so a new pod starts at 8,
- minScale of 2, so it never drops to zero,
- panic window and panic threshold percentages for sudden bursts.

Applying it creates revision two with two pods that stay up. A describe on one pod explains why each shows two containers: your user container plus queue-proxy, the sidecar Knative injects. The same load test then shows a much lower slowest request and slightly better throughput, though he does not read out the new figures.

## Who should watch

Kubernetes engineers curious about serverless without leaving the cluster, and anyone who has felt a Lambda cold start and wondered what owning the dial would look like. It skips Eventing entirely, and production installs (done by hand rather than with quickstart) are mentioned but not shown.

## Related Conf42 talks

- Rob Richardson on [horizontal autoscaling](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.
- Yan Cui on [patterns for efficient serverless](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless).
- Bojan Vrhovnik on [Azure Container Apps](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps).

[Watch Karan Jagtiani's talk](https://www.conf42.com/Kube_Native_2023_Karan_Jagtiani_devops_serverless_knative)

[Watch the talk on YouTube](https://youtu.be/FFK3vTiZeaE).

## Watch the talk

[Beyond Traditional DevOps: A Dive into Serverless with Kubernetes using Knative](https://www.conf42.com/Kube_Native_2023_Karan_Jagtiani_devops_serverless_knative) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
