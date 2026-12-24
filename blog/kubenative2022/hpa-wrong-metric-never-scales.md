# Your autoscaler is only as smart as the metric you feed it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/hpa-wrong-metric-never-scales

In short: Rob Richardson (Jetpack.io) at Conf42 Kube Native 2022 on picking the right metric for the Kubernetes HPA, and the pitfalls once it scales

A horizontal pod autoscaler watching CPU on an I/O-bound service will sit at its minimum pod count forever while users queue up outside. Rob Richardson, Developer Advocate at Jetpack.io, makes that the centre of his Conf42 Kube Native 2022 talk: Kubernetes can scale your pods for you, but only if you pick the metric that matches how your workload actually gets busy, and only if you fence in the ways it can go wrong.

It is a practical tour of the HorizontalPodAutoscaler, with live demos on minikube, from built-in CPU metrics to Prometheus-driven scaling, then the pitfalls: runaway scale, slow scale, sloshing and scale to zero.

## Why isn't autoscaling just a button?

Richardson starts with the history. We used to over-provision for Black Friday because getting a new server took weeks. Utility billing changed that: buy what you need, hand it back when demand eases. He notes that teams now run machines hot, and 80 or 90% utilisation is not unusual.

The catch is that Kubernetes cannot guess what busy means for your service. He walks through three cases. A CPU-scaled service that mostly waits on an external data store never looks loaded, so it never scales. A service scaled on concurrent requests, behind a framework that caps concurrency and pushes back to the load balancer, never crosses its threshold either. The one that works scales on a message queue length, because that metric is the business concern: emails waiting to be sent.

## What does the setup need?

The checklist is short and easy to get wrong:

- Turn on the metrics server first (kubectl top pods tells you if it is there).
- Scale something that knows how to build pods: a Deployment, StatefulSet or DaemonSet.
- Set resource limits, because utilisation targets are a percentage of them. With a 0.5 CPU limit and a 50% target, a quarter of a CPU per pod is the line.
- Remove the replicas field from the Deployment and let the autoscaler own the count.

By default the HPA checks metrics every 15 seconds and, after a scaling change, waits five minutes before the next one. Both are configurable.

## Beyond CPU and memory

The metrics side has three APIs: resource metrics (CPU and memory via the metrics server and cAdvisor), custom metrics (for example via the Prometheus adapter) and external metrics (queue lengths, load balancers, cloud resources). Richardson installs Prometheus and the Prometheus adapter from the prometheus-community Helm charts and annotates the pods so Prometheus discovers them, with a reminder that the annotation values must be quoted strings, not a boolean and an integer. He also tours a collection of adapters: HTTP JSON, InfluxDB, AWS SQS queue length, Istio, and a schedule-based scaler for clusters nobody uses overnight.

## The pitfalls

**Scaling too high.** An attack, a bug or going viral can all drive pods up. Set a max replica count that matches your budget, and accept that the system may be less available past it. With several metrics, Kubernetes uses whichever demands the most pods, so a quiet CPU graph does not mean the scale-up was wrong.

**Scaling too slow.** Missing metrics count as the best case: 0% when scaling out, 100% when scaling in. Pods that are slow to publish metrics will not trigger action.

**The reset to one pod.** A hard-coded replicas line means every deploy throws away the autoscaled pods. The fix creates a small edge case on the very first deploy, which he is happy to live with.

Rob Richardson said at Conf42 Kube Native 2022: "I'd rather have 15 seconds of only one pod than have it reset to one on every deployment."

**Sloshing.** The docs call it flapping; Richardson prefers water pushed up a beach. A slow-booting Java app is not live after 15 seconds, so the HPA adds more, then has too many, then scales down, and round it goes. The stabilisation window is the brake; he sets one to 600 seconds for such an app.

**Scale to zero.** The HPA stops at one pod. Getting to zero needs a reverse proxy that holds the request and wakes a pod, which means reaching for Knative or KEDA. If you only have one microservice, he suggests just leaving it running may be simpler than running their pods.

## Who should watch

Engineers who have an app on Kubernetes and a vague HPA with a 50% CPU target copied from a tutorial. It is an intro-to-intermediate talk with working YAML and kubectl, not a cluster-autoscaling talk: node scaling is explicitly out of scope.

## Related Conf42 talks

- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes), the node side Richardson leaves out.
- Raja Ganesan on [cluster autoscaling with Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter).
- Giovanni Paolo Gibilisco on [using ML to tune Kubernetes apps](https://www.conf42.com/Cloud_Native_2022_Giovanni_Paolo_Gibilisco_ml_automatically_tune_k8s_apps), for the resource limits the HPA depends on.

[Watch Rob Richardson's talk](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling)

[Watch the talk on YouTube](https://youtu.be/r-tVKhb1W98).

## Watch the talk

[Horizontal Autoscaling with Kubernetes](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
