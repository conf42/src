# Before you containerise it, ask why five times

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/kubernetes-monitoring-start-with-why

In short: Rajalakshmi Srinivasan (Site24x7, Zoho Corp.) at Conf42 Cloud Native 2022 on Kubernetes adoption, its real costs and what a container monitoring tool must cover

Moving a monolith to containers is easy on a whiteboard and expensive in production if you skip the question of why. At Conf42 Cloud Native 2022, Rajalakshmi Srinivasan, Director of Product Management at Site24x7 (Zoho Corp.), walks from client-server to serverless, puts numbers on Kubernetes adoption, and lists what a monitoring tool has to do before you trust your cluster to it.

It is an overview talk with 22 years of industry experience behind it, and it ends with her own product, so expect a vendor close.

## How fast is Kubernetes actually spreading?

She compares VMware's State of Kubernetes reports for 2020 and 2021. Organisations running Kubernetes in production grew from 59% to 65%. On-premises deployments were at 64% in 2020 and are slowly shrinking as workloads move to the cloud, but they have not gone away: Kubernetes is also how teams who can't leave their own data centre get a foot on the path.

Lack of experience and expertise is still the top deployment challenge, cited by 65%. The benefits from the same survey: 58% saw better resource utilisation, 48% easier upgrades and maintenance, 46% a shorter development lifecycle, 41% managed to containerise a monolith, 39% said it enabled the move to the cloud and 28% cut their public cloud bill. She adds a separate estimate that close to 30% of cloud resources are simply wasted.

## Where does it go wrong?

Her list of challenges comes from Site24x7's customers and from moving their own setup to containers: missing expertise, deployment complexity that the architecture diagram hides, monitoring that gets bolted on after the first production outage, security across pod, node, cluster and service, regional compliance, a feeling of lost control over a black box, and scaling cost.

The last one is the most useful warning. Not every workload belongs in an auto-scaled container. Some apps are cheaper on a fixed server or on-premises, and adopting the newest stack because it is new is how teams end up with a bigger bill and the same app. "Don't do things just because somebody else is doing," Rajalakshmi Srinivasan said at Conf42 Cloud Native 2022.

## What should container monitoring cover?

She maps it onto the three pillars of observability:

- **Metrics**: availability (the industry expects four nines for nodes, pods and clusters) and performance, because a component that is up but slow is still a problem.
- **Traces**: when a page takes 10 seconds, you need the container and the line of code, even when each microservice is written in a different language.
- **Logs**: collected centrally and turned from unstructured text into something you can query, because nobody can remote into every short-lived container.

On top of that, she wants the tool to act, not only watch. Her examples: restart a pod automatically once it fails to respond three or five times in a row, and run a cleanup script when node CPU goes above 90%.

## The ICE checklist

Her shorthand for choosing a tool is ICE. Integration: import and export with your in-house metrics and third-party alerting, no data silos. Customisation: change what the dashboards show. Extension: APIs to build your own views, and they have to work, not just exist.

## The product part

The close is about Site24x7, which she describes as an AI-powered full stack monitoring tool hosted in Zoho's own data centres: ten of them in five regions (US, Europe, China, India and Australia), with data kept inside the region you pick. She frames the whole decision with the golden circle from Start With Why and finishes with the Red Queen's line about running twice as fast to get anywhere, which she credits to Alice in Wonderland. Pedants will note it is from Through the Looking-Glass; the point about keeping up still stands.

## Who should watch

Ops leads and engineers early in a Kubernetes migration who want adoption numbers and a checklist for monitoring. If you already run Prometheus, tracing and central logging, the first half will be familiar.

## Related Conf42 talks

- Aliaksandr Valialkin on [Kubernetes monitoring](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring) at Conf42 SRE 2022.
- Michael Levan on [Kubernetes monitoring and observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability).
- Shai Almog on [debugging containers with kubectl debug](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits), from the same event.

[Watch Rajalakshmi Srinivasan's talk](https://www.conf42.com/Cloud_Native_2022_Rajalakshmi_Srinivasan_operations_container_lifecycle)

[Watch the talk on YouTube](https://youtu.be/6PSeuhVsb-U).

## Watch the talk

[Optimizing operations and container lifecycle management](https://www.conf42.com/Cloud_Native_2022_Rajalakshmi_Srinivasan_operations_container_lifecycle) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
