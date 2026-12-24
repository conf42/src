# If you deploy with YAML, you should break things with YAML

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/cloud-native-chaos-engineering-litmus-crds

In short: Uma Mukkara (Chaos Native) at Conf42 Chaos Engineering 2020 on cloud-native chaos engineering as Kubernetes CRDs, GitOps and a shared hub of experiments

Killing a pod by hand proves the pod came back. It doesn't prove the application works, and it leaves no record of who killed it. At Conf42 Chaos Engineering 2020, [Uma Mukkara](https://www.conf42.com/Chaos_Engineering_2020_Uma_Mukkara_cloud_native), CEO of Chaos Native and co-creator of the Litmus project, defined cloud-native chaos engineering as chaos declared in a Kubernetes manifest: custom resources, an operator, results you can scrape, and experiments developers publish for SREs to reuse.

The talk is explicitly about practice rather than preaching. It's also, inevitably, an introduction to Litmus, the open-source project his team built and the talk's worked example.

## Why does cloud native need its own kind of chaos?

Mukkara's picture of a cloud-native stack is the argument. Linux is about 17 million source lines, Kubernetes about 35 million, Node.js about 12 million, libraries another 2.5 million, and your own code maybe 50,000 lines on top. Linux upgrades every 12 to 18 months; Kubernetes, and the microservices around your app, change far more often, and you control almost none of it.

So the job isn't verifying your code, it's verifying the 99% you depend on, continuously. You can't assume your cloud provider's managed Kubernetes is hardened. Don't assume, verify, as several speakers said that day.

The second difference is operational: in Kubernetes everything is YAML, applied with `kubectl apply` and kept in Git. A chaos experiment is an infrastructure change. "I'm killing a pod. Who gave you permission?" he asks, which is why chaos needs to go through GitOps like everything else. His definition fits in one line: if you put chaos engineering as an intent into a YAML manifest, you're practising cloud-native chaos engineering.

## Four principles

From building chaos tests for the storage project OpenEBS, where users needed proof their data would survive, his team distilled the principles:

1. **Open source**, because generalised tooling only spreads that way, as Kubernetes itself did.
2. **Chaos APIs as CRDs**, so chaos is defined like a pod or a service.
3. **Pluggable chaos logic**, so you can bring the tools you already use, such as Pumba, which came up earlier in the day.
4. **Community driven**, so experiments are built and shared together.

He wrote them up on the CNCF blog.

## How does Litmus model an experiment?

Litmus, Apache 2.0 licensed, had just reached general availability, with 50+ contributors and 600+ GitHub stars. Three custom resources do the work:

- **ChaosExperiment**: the smallest unit of chaos, such as deleting a pod.
- **ChaosEngine**: binds experiments to an application, with the service account and permissions for who can kill what.
- **ChaosResult**: where the outcome lands, so Prometheus or another tool can pull it.

An operator runs the engine. Chaos libraries are pluggable: PowerfulSeal and Pumba were built in, and adding your own means wrapping your chaos logic in a Docker image that does the damage when you `docker run` it, then pointing a new experiment CR at it. "Think litmus as a way to use your chaos experiments with a more acceptable Gitops way," Uma Mukkara said at Conf42 Chaos Engineering 2020.

## Generic versus application-specific chaos

The Chaos Hub is to chaos experiments what Helm charts are to applications. Developers push experiments; SREs pull the ones they need, install Litmus from its Helm chart, and create a ChaosEngine.

Generic experiments cover Kubernetes resources: pod delete, container kill (one container in a multi-container pod), CPU hog, network latency, loss and packet corruption, plus cloud-specific infrastructure faults like node loss, disk loss and disk fill. The interesting ones are application-specific. Mukkara points back to Andrew Pruski's KubeInvaders demo from the same day: pods came back, but did SQL Server actually work? An application experiment encodes the pre-checks, the attack and the post-checks. For OpenEBS that means killing a storage controller target or a replica, with the expected behaviour written by the OpenEBS developers, so a user doesn't need to know the internals to verify it.

## Who should watch

Platform and SRE teams on Kubernetes who have run a few `kubectl delete pod` experiments and want them reviewable, repeatable and in Git. Also a useful snapshot of where Litmus started.

## Related Conf42 talks

- [Chaos Engineering for SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server) by Andrew Pruski at Conf42 Chaos Engineering 2020, the demo Mukkara builds on.
- [Chaos Engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) by Akram Riahi at Conf42 Chaos Engineering 2022.
- [Building a more robust Apache APISIX Ingress controller with Litmus Chaos](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos) by Jintao Zhang at Conf42 Chaos Engineering 2023.

[Watch the talk on YouTube](https://youtu.be/KUyIjjgYhl0).

## Watch the talk

[Cloud Native Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2020_Uma_Mukkara_cloud_native) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
