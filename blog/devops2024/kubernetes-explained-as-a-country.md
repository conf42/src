# Kubernetes explained as a country, with a president and a phone network

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/kubernetes-explained-as-a-country

In short: Siddhant Khisty (Cloud Native Nashik) and Aakansha Priya (EmpathyOps) at Conf42 DevOps 2024 map every core Kubernetes component onto a nation

If you have ever tried to explain the Kubernetes control plane to a new hire and watched their eyes glaze over at "etcd", this one is for you. At Conf42 DevOps 2024, Siddhant Khisty (co-organizer at Cloud Native Nashik) and Aakansha Priya (DevRel at EmpathyOps) gave [Kube-Nation](https://www.conf42.com/DevOps_2024_Siddhant_Khisty_Aakansha_Priya_kubenation_exploring_k8s), a beginner talk that builds a whole country first and only then reveals that you've just learned the Kubernetes architecture.

Set expectations accordingly: it's a first talk on Kubernetes, not an internals session. Its value is the analogy, which is tidy enough to steal for your own onboarding docs.

## Why bother with an analogy?

The talk opens with the honest version of the Kubernetes pitch: the de facto container orchestrator, used everywhere from Google to Netflix, distributed across machines that can sit anywhere on the globe. And then the catch. One wrong letter in a config file, they warn, and you have opened a range of security or performance problems. So they throw Kubernetes "out of the window" for a while and build a nation instead.

## The country checklist

Aakansha Priya walks through six things a nation needs: land, authority, people, homes, communication and builders. Land can be bought, rented, conquered or (not recommended) stolen. The country has a capital where the authorities sit, plus ordinary cities: Park City, Industrial City and Night City, the last one a nod to the gamers in the audience.

The authorities are a cast of four:

- A **president**, the face of the nation, through whom every important request and decision passes.
- A **manager** who checks the cities are working and the nation is healthy, and steps in when something breaks.
- A **task manager** who decides who does which work, and where.
- A **central reserve**, the history books: past commands, who did what, why something failed.

Homes hold one or more people, telephones let any house call any other, and two crews of hard workers do the building and wiring, present in every city.

## So which part is the API server?

Then Siddhant Khisty flips the map over. Land is your hardware: CPU, memory, storage. Each city is a node, and the capital is the control plane node. "The API server is your entry point to a Kubernetes cluster. All the requests that you make, all the actions that you make inside a cluster, they will all go through the Kube API server," Siddhant Khisty said at Conf42 DevOps 2024. The rest of the cluster is ordinary nodes, all taking instructions on how to run containers.

The mapping, in one list:

- President = **kube-apiserver**, the face of the cluster.
- Manager = **controller manager**, which restarts or heals what isn't working.
- Task manager = **kube-scheduler**, which decides which node runs what.
- Central reserve = **etcd**, a database built to work well with Kubernetes.
- Homes = **pods**, people = **containers**.
- Telephones = **Services**, with ClusterIP, NodePort and LoadBalancer named as the three main types.
- Builders = **kubelet**, which builds pods and rebuilds destroyed ones based on deployments.
- Phone company = **kube-proxy**, which handles networking.

Both kubelet and kube-proxy run on every node, control plane included, just as the builders and phone company exist in every city. The talk leaves the analogy there; there is no YAML, no demo cluster and no discussion of what happens when the president goes down.

## Who should watch

Students, career switchers, and anyone writing a Kubernetes onboarding session who wants a picture to hang the components on. If you can already explain why the scheduler doesn't talk to your pods directly, skip it, or watch it to borrow the metaphor. The speakers also share a GitHub repository of learning resources at the end.

## Related Conf42 talks

- Mikkel Mork Hegnhoj on [Kubernetes architecture and extensions](https://www.conf42.com/Cloud_Native_2025_Mikkel_Mork_Hegnhoj_kubernetes_architecture_extensions) at Conf42 Cloud Native 2025, a good next step after this one.
- JJ Asghar on [deploying a simple app to Kubernetes and OpenShift](https://www.conf42.com/Python_2022_JJ_Asghar_deploying_simple_app_kubernetes_openshift) at Conf42 Python 2022.
- Rohit Mishra on [Kubernetes operators](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators), from the same event.

[Watch the talk on YouTube](https://youtu.be/uqZ10obNqDo).

## Watch the talk

[Kube-Nation: Exploring the Land of Kubernetes](https://www.conf42.com/DevOps_2024_Siddhant_Khisty_Aakansha_Priya_kubenation_exploring_k8s) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
