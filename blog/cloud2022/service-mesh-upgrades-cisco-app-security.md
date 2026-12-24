# Your service mesh wants a new tablecloth every three months

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/service-mesh-upgrades-cisco-app-security

In short: Tim Szigeti (Cisco) at Conf42 Cloud Native 2022 on why service meshes and microservices break old networking and security habits, with Istio demos

You don't upgrade a service mesh, you replace it, and at the usual mesh release cadence that means doing it every quarter on every cluster. That's the sharpest point in Tim Szigeti's Conf42 Cloud Native 2022 talk. The Principal Technical Marketing Engineer and Director of Technical Marketing at Cisco walked through why microservices break networking and security habits built over 30 years, then demoed two tools from Cisco's emerging technologies and incubation group: Service Mesh Manager and Secure Application Cloud.

Be clear on the format: the first half is a solid explainer, the second half is a product tour.

## Why does the old playbook stop working?

He starts with the familiar arc: apps tied to hardware, then VMs with their stacks of operating systems to license and patch, then containers that virtualise the OS instead. Split a monolith into containers and you get portability, continuous delivery and rollbacks by changing pointers. You also get a whole new set of internal connections that used to be function calls on one server, and every one needs authentication, encryption, observability and traffic management.

A service mesh such as Istio or Linkerd makes that consistent. It also brings its own problems.

## The tablecloth problem

Network engineers are used to upgrading routers in place. Immutable infrastructure says you can't do that to a mesh. His analogy is a wine-stained tablecloth at a fancy restaurant: nobody yanks it out from under the plates. They set a new table, move everything over, then seat you. A mesh upgrade is the same: stand up a new mesh, deploy new service instances on it, shift workloads gradually, retire the old one.

Then the cadence. Meshes typically have three-month lifecycles with two supported versions, the current and the previous, so, as Tim Szigeti said at Conf42 Cloud Native 2022, "this forces you to upgrade your mesh every three months." Cluster by cluster. He mentions customers with over 100 clusters.

Two more pain points: observability split across Prometheus and Grafana for metrics, Kiali for topology and Jaeger for traces, each cluster-scoped; and the advanced cases, canary rollouts that start at 20% of traffic and circuit breakers that cut a degrading service before it drags users down.

## What the mesh demo showed

Service Mesh Manager is Cisco's enterprise Istio distribution. Szigeti claims a few firsts for it: active-active multi-primary control planes across clusters, multiple gateways per mesh per cluster, and Istio tuned to carry asynchronous, Kafka-style traffic as well as request-reply, instead of running a separate event mesh.

The demo runs two AWS clusters with 18 services and 11 workloads in one integrated view. He injects 2,000 ms of latency into 100% of a healthy service's transactions and watches the health score slide, then scrolls a timeline back to an earlier incident on the booking service. Finally he splits traffic across three versions of a movie service, 60/30/10, from a form instead of by editing VirtualService weights in YAML.

## Where do you put the firewall now?

The security half opens with microservice dependency graphs from Monzo, Netflix and Amazon, each scarier than the last. "Where is the perimeter of this application that you stick firewalls around it?" Customers' biggest complaint, he says, is plain lack of visibility, across containers, libraries, orchestration and APIs. The answer he argues for is shifting security left into CI/CD and arming developers, not just SecOps.

Secure Application Cloud is built agentless: it uses native Kubernetes API server mechanisms and needs one pod per cluster rather than an agent on every node, with optional Istio integration through an Envoy module that adds DNS-based egress policy. For APIs, it scores third-party endpoints using Cisco Talos, Umbrella and BitSight data so developers can pick the safer one. The demo maps findings to MITRE ATT&CK, applies a fix for defence evasion in one click, flags a privileged, root, public Nginx workload, finds an API still on a deprecated TLS version open to POODLE and BEAST, and builds a geolocation policy that blocks APIs hosted in one country.

## Who should watch

Network engineers moving into Kubernetes, and platform teams weighing whether running Istio themselves is worth the quarterly upgrade cycle. The tablecloth analogy alone is worth stealing for your next architecture review.

## Related Conf42 talks

- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh), at the same event.
- Jason Dudash on [service mesh in action](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action).
- Hammad Mushtaq on [feature-flagging your canaries](https://www.conf42.com/Cloud_Native_2022_Hammad_Mushtaq_pushing_code_flag_your_canaries).

[Watch Tim Szigeti's talk](https://www.conf42.com/Cloud_Native_2022_Tim_Szigeti_application_networking_security)

[Watch the talk on YouTube](https://youtu.be/VeOKV87jafw).

## Watch the talk

[Reimagining Application Networking and Security](https://www.conf42.com/Cloud_Native_2022_Tim_Szigeti_application_networking_security) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
