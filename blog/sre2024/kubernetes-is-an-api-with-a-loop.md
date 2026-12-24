# Kubernetes is an HTTP API with a reconciliation loop attached

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/kubernetes-is-an-api-with-a-loop

In short: Alex Dejanu (Systematic) at Conf42 SRE 2024 on why Kubernetes is a platform for building platforms, shown with a live log-draining operator and its CRD

Every Kubernetes talk opens with the same architecture diagram: control plane, etcd, workers. Alex Dejanu, SRE at Systematic, points out at Conf42 SRE 2024 that other orchestrators have the same diagram, so that can't be what makes Kubernetes special. What does is underneath the YAML: an HTTP API you can extend, and a watch loop that keeps reality matching what you declared. He proves it with a small operator, built and deployed live, that drains logs from any pod carrying a label.

It's an explainer for people early in their Kubernetes journey, or anyone who uses it daily without ever having looked behind `kubectl`. It does that job well, in about half an hour.

## Where did it come from?

A quick history: Kubernetes grew out of Google's internal Borg cluster manager and its successor Omega, whose papers he recommends reading. The first prototype was written in Java, effectively a Borg cell on a local machine, before the rewrite in Go. The first public commit came in 2014, and a year later it was donated as the seed technology of the CNCF, which now hosts almost 200 projects. Google's announcement called it an open source cluster scheduler, not an orchestrator, and that wording matters.

He illustrates the lingo with a story from his early meetings: someone asked for a solution that supports automatic resource bin packing for workloads, and he assumed they weren't talking about Kubernetes. They were. Bin packing is the Borg scheduling heritage, and it is the textbook definition.

## Everything is an API endpoint

The first demo makes Kubernetes look like a computer. On a laptop you run `top` and sort by CPU. In a cluster, `kubectl top pods` sorted by CPU across all namespaces gives you the same view, and `kubectl top nodes` does it per node. Turn up the verbosity and you can see the request to the metrics API. Send the same request raw, pipe it to `jq`, and the JSON is the same, just in nanocores instead of millicores. `kubectl api-resources` lists every kind as what it really is: an endpoint in an API group with a version.

`kubectl explain pod` shows the two halves the controller cares about: `spec`, the desired state, and `status`, the most recently observed one, with phases such as Pending, Running, Succeeded, Failed and Unknown.

## A controller observes, analyses and corrects drift

The controller pattern is a generic watch loop: observe the desired state, compare it with the current one, correct the drift. An operator is just a custom controller, usually paired with a custom resource that configures it. Run `kubectl get crds` on any real cluster and you'll find Harbor, Jaeger or Keycloak resources sitting there already.

## The demo: an operator in a few steps

1. Apply a CRD that adds a new API group with one kind, `LogDrain`, whose only spec field is a string called `target`. `kubectl explain` immediately documents it.
2. Build the operator, a small binary, into a Docker image. Give it a service account and cluster role bindings, because it has to talk to the API, then deploy it. Its logs show it watching for LogDrain objects and finding none.
3. Create a LogDrain named `demo-ld` with target `kcd`. The operator picks it up at once.
4. Start a bare Nginx pod with the matching label. As soon as it's ready, its logs appear in the operator's output. A second pod, a small Flask app, gets the same treatment.

The whole thing is small enough to read in one go, which is the point.

## Should you build an operator?

His advice is short and worth repeating: extending the Kubernetes API with custom resources and controllers is easy, which is exactly why you should think twice. Something can work and still lack a proper developer experience or a real use case. Kubernetes is a platform for building platforms, and that is how platform engineering grew on top of it, but every custom resource is another abstraction someone has to maintain.

The closing line is the one to tape to the monitor. Alex Dejanu said at Conf42 SRE 2024: "Kubernetes is only as good as the infrastructure it runs on top of". The many-small-nodes versus few-large-nodes debate continues, and an under-provisioned cluster gets no magic.

## Who should watch

Engineers new to Kubernetes, and developers who use it every day through YAML and want the mental model behind it. If you have already written a controller with kubebuilder, you can skip this one.

## Related Conf42 talks

- Rohit Mishra on [Kubernetes operators in depth](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.
- Natalie Pistunovich on [a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database) at Conf42 Cloud Native 2021.
- Itiel Shwartz on [troubleshooting Kubernetes independently](https://www.conf42.com/Site_Reliability_Engineering_2021_Itiel_Shwartz_troubleshoot_K8s_independently) at Conf42 SRE 2021.

[Watch Alex Dejanu's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Alex_Dejanu_k8s_strategies_ask)

[Watch the talk on YouTube](https://youtu.be/0aEwa8KI8D8).

## Watch the talk

[2024: I Don't Know K8S and at This Point, I'm Too Afraid To Ask](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Alex_Dejanu_k8s_strategies_ask) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
