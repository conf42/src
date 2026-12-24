# Most of your app's resilience lives in code you don't own

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/litmus-chaos-kubernetes-resilience-gitops

In short: Uma Mukkara (Chaos Native) at Conf42 Site Reliability Engineering 2020 on raising Kubernetes resilience with declarative chaos experiments run through GitOps

Your application's uptime depends mostly on things your team didn't write: nodes, kubelets, DNS, Prometheus, Envoy, databases. At Conf42 Site Reliability Engineering 2020, [Uma Mukkara](https://www.conf42.com/Site_Reliability_Engineering_2020_Uma_Mukkara_kubernetes_resilience_sre), CEO of Chaos Native, argued that SREs on Kubernetes should check resilience continuously with chaos experiments, written as YAML and shipped through GitOps, and demoed it with LitmusChaos.

Mukkara is closely involved with Litmus, and the second half of the talk is a Litmus walkthrough. The first half stands on its own.

## Why does Kubernetes make resilience harder?

His definition: resilience is a system's ability to absorb a fault and recover automatically without hurting user-facing services. Pods get evicted, nodes go NotReady (more common on large cloud setups), containers leak memory. Faults will happen however careful you are.

Two things make it worse on Kubernetes. Everything changes faster: with microservices and strong CI/CD, a database that used to upgrade every six months or a year now upgrades every quarter. And your app sits on a stack of dependencies, from platform services through Kubernetes itself to the cloud-native services around it.

"So to summarize, 90% of resilience of your application really depends on the components that you are not developing or you don't own," Uma Mukkara said at Conf42 Site Reliability Engineering 2020.

So you can't check once. Know your steady state, inject the fault yourself instead of waiting for it, and verify the steady state holds. If not, you found a weakness.

## What does cloud-native chaos look like?

Do it the way you already run Kubernetes: declaratively, through Git. Mukkara's four principles are open-source infrastructure with a community you can rely on, chaos APIs as CRDs, bring your own chaos model so you aren't locked into one style of experiment, and community-contributed experiments, because no single team can write them all.

Litmus maps onto that. At the time it was a CNCF sandbox project with more than 10,000 installations and maintainers and contributors from Intuit, Amazon, RingCentral and Container Solutions, among others. It had 30-plus experiments on its ChaosHub: infrastructure faults such as node CPU, memory and disk, Kubernetes faults such as network loss, packet duplication and a kubelet service kill (a community contribution, for the day Kubernetes itself goes down), and application-specific ones such as making a database unavailable or taking down a Kafka broker. There is an SDK in Go, Python and Ansible for writing your own.

## How do you automate and scale it?

Three YAML pieces: the experiment custom resource, a ChaosEngine that ties it to the target application, and a schedule. Commit them to Git, let Flux or Argo CD apply them on merge, and Litmus emits results, Prometheus metrics for alerting, and events for correlation when you go to debug.

To scale, embed experiments in Argo Workflows: two faults in parallel in different namespaces, wait, two more, then drain a node. Mukkara says the same pattern stretches to hundreds of experiments on clusters with thousands of nodes.

His rollout advice is to start small: small experiments in short-lived CI pipelines, deeper ones on long-running test beds, more in staging, and production last, once management and developers are on board. Developers resist; letting them test their own services first is how SREs win them over.

## What does the demo show?

A two-node Amazon EKS cluster running the Sock Shop microservices demo, with Litmus in admin mode. Two Argo workflows fire every five and ten minutes: a CPU hog on the catalog pod and a memory hog on the orders pod, tuned through Git. A Grafana dashboard marks each injection, and you can watch catalog and orders performance dip with it. The Litmus Portal for managing workflows end to end was an early version at the time, expected around the end of 2020.

## Who should watch

SREs running Kubernetes who want chaos experiments that live in the same Git repo as everything else. Teams already happy with another chaos tool can skim the Litmus parts and keep the GitOps pattern.

## Related Conf42 talks

- Mikolaj Pawlikowski on [why SREs love chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2020_Mikolaj_Pawlikowski_sre_chaos_engineering) at the same event.
- Akram Riahi on [chaos engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins).
- Jintao Zhang on [a robust Apache APISIX ingress controller with Litmus Chaos](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos).

[Watch Uma Mukkara's talk](https://www.conf42.com/Site_Reliability_Engineering_2020_Uma_Mukkara_kubernetes_resilience_sre)

[Watch the talk on YouTube](https://youtu.be/eY6NguDGuo0).

## Watch the talk

[Increasing Kubernetes Resilience for an SRE](https://www.conf42.com/Site_Reliability_Engineering_2020_Uma_Mukkara_kubernetes_resilience_sre) at Conf42 Site Reliability Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
