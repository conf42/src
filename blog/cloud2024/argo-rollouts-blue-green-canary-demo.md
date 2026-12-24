# Argo Rollouts gives Kubernetes the two strategies it doesn't ship with

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/argo-rollouts-blue-green-canary-demo

In short: Karan Jagtiani (Storylane) at Conf42 Cloud Native 2024 on blue-green and canary deployments in Kubernetes with Argo Rollouts, demoed on kind

Kubernetes gives you two deployment strategies out of the box, Recreate and RollingUpdate, and neither lets you hold a new version in front of 20% of users while you look at the graphs. At Conf42 Cloud Native 2024, Karan Jagtiani, Software Engineer at Storylane, compares four strategies and their trade-offs, then demos blue-green and canary releases with Argo Rollouts on a local kind cluster, manual promote button included.

It's a clear, well-paced introduction: half concepts, half terminal. The demo project is on his GitHub.

## Why bother with zero downtime?

His four reasons: downtime costs revenue, it damages user experience, it erodes customer trust, and many companies have SLA obligations to their customers. The setup he builds on is the standard path: DNS to load balancer to Kubernetes ingress, then service, then deployment.

## What do the built-in strategies give you?

**Recreate** deletes the current deployment, then creates the new one. It's simple, needs no extra resources, and avoids two versions writing to the same data source, which makes it fine for non-production environments and single-tenant databases. It also means downtime during every rollout, a slow rollout when there are hundreds of pods, and real trouble if the new version fails after the old one is already gone.

**Rolling** brings up new pods and only removes old ones once the new ones are running. It's resource-efficient and has no downtime, which makes it a good default for dev and staging, but rollbacks get complex, stateful apps get awkward, and spotting problems mid-rollout is tedious.

## Canary or blue-green?

**Canary** sends a subset of traffic, say 20%, to a canary group while the rest stays on the original deployment. It looks like a rolling update, but you control the group and the pace: real-user feedback, gradual resource use and a quick rollback. The price is complex traffic routing, monitoring overhead, users seeing different versions, and a limited testing scope.

**Blue-green**, his favourite, keeps two full copies: one serving production, one taking the new release for testing, UAT or load tests before the two are swapped. You get no downtime and an immediate rollback, and you pay with double the resources, an idle copy for long stretches and harder data management.

## What does the Argo Rollouts demo show?

Argo Rollouts is an open source Kubernetes controller with a Rollout custom resource for blue-green and canary releases, plus rollbacks, traffic shifting and a dashboard. Karan runs it on a kind cluster with nginx:

- **Blue-green**: two Services with the same selector, wired into the Rollout as the active service (live traffic) and the preview service (the test bed). With auto-promotion disabled, changing the image tag to latest creates a new revision that sits alongside the old one until someone clicks Promote in the dashboard (`kubectl argo rollouts dashboard`, on port 3100) or runs the CLI. After the swap, the old ReplicaSet scales down after a configurable delay of 30 seconds.
- **Canary**: one Service, and a Rollout with steps, each a weight and a pause. With five pods, each 20% step adds one pod to the canary group. The first pause is indefinite, so the rollout waits for a manual promote; later pauses last 10 seconds and promote themselves.

The step list is the useful bit: weights, pause durations and the number of steps are all yours to set in YAML.

## What usually goes wrong?

His best practices are rigorous testing in a live environment, real-time monitoring, graceful degradation and traffic control. The pitfalls list is more pointed: inadequate rollback procedures, overlooked dependencies, insufficient load testing, neglected user experience during rollouts, complex monitoring setups, and database migrations. Karan Jagtiani said at Conf42 Cloud Native 2024: "Ignoring database migrations, this is something that is very common." With two environments sharing a database, a migration applied for the new version can take down the one still running the old code. Blue-green doubles your pods; it doesn't double your database.

On rollbacks he speaks from experience: "I have seen this multiple times where there are no rollback procedures and when something goes down then it gets very scary and difficult to roll back to the previous working deployment."

## Who should watch

Engineers whose Kubernetes deployments are still plain RollingUpdate and who want a concrete next step, and anyone choosing between canary and blue-green. If you already run Argo Rollouts with analysis templates and metric-driven promotion, this talk stops before that.

## Related Conf42 talks

- Ramesh Patel on [Argo CD for event-based microservices on Kubernetes](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices) at Conf42 Cloud Native 2022.
- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd).
- Prithvish Kovelamudi on [scalable, secure deployments](https://www.conf42.com/Cloud_Native_2024_Prithvish_Kovelamudi_scalable_secure_deployments), at the same event.

[Watch Karan Jagtiani's talk](https://www.conf42.com/Cloud_Native_2024_Karan_Jagtiani_complex_deployments_kubernetes)

[Watch the talk on YouTube](https://youtu.be/toViG9WCtSE).

## Watch the talk

[The Art of Complex Deployments in Kubernetes Using Argo Rollouts](https://www.conf42.com/Cloud_Native_2024_Karan_Jagtiani_complex_deployments_kubernetes) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
