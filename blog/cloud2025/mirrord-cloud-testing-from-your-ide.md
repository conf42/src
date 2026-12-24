# Test against the real cluster before you open the pull request

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/mirrord-cloud-testing-from-your-ide

In short: Anita Ihuman of MetalBear at Conf42 Cloud Native 2025 on shifting cloud testing left with mirrord, which plugs a local process into a remote Kubernetes cluster.

Most Kubernetes bugs that matter only show up in the cluster, which is exactly where developers test last. At Conf42 Cloud Native 2025, [Anita Ihuman](https://www.conf42.com/Cloud_Native_2025_Anita_Ihuman_kubernetes_development_testing), Developer Advocate at MetalBear, made the case for moving cloud testing to the moment you write the code, and showed mirrord, MetalBear's open source tool that runs your local process as if it lived inside a remote cluster.

It's a vendor talk in the honest sense: the first half is the problem, the second half is a live demo of the company's own tool. Both halves are short and to the point.

## The build-push-test loop is the expensive part

Ihuman starts with the workflow everyone recognises. Writing the code is the quick bit. Then you build it, make sure it behaves in a container, get it into a cluster, check it plays nicely with the other containerised services, and only at the far end of the pipeline does it meet anything resembling production. When something breaks there, you go round the whole loop again, and with hundreds of microservices that can eat hours or days.

The usual workarounds each carry a bill. Mocks give you optimistic conditions and an implicit guess at what production looks like, and someone has to configure and maintain them. Per-developer remote environments are closer to the real thing, but a team of a hundred engineers with a hundred environments pays for all of them. She cites NIST research on the theme that the later a defect is found, the more it costs to fix.

## "Remocal": local process, remote context

Shifting cloud testing left, in her framing, means validating code against a real cloud environment during development, not waiting for staging. That's where mirrord comes in. It has two halves: a layer that sits in the memory of your local process, and an agent pod that mirrord starts in the same network namespace as the pod you target. The layer intercepts low-level calls and forwards them to the agent, so your local code sees the cluster's network traffic, file system and environment variables while still running in your own debugger.

By default mirrord mirrors traffic, so the deployed service keeps answering requests while you watch a copy. The configuration file lets you switch to stealing incoming traffic instead, and control outgoing traffic, environment and file access.

## The demo: a weather app, a purple header

The demo is deliberately small. A weather microservice runs on an AKS cluster. Ihuman changes the header text and the background colour (purple, for the record), enables mirrord from the VS Code extension, picks a configuration that targets the weather app deployment, and starts a debug session. A mirrord agent pod appears in the cluster, the same URL now shows her changed version, and the production version stays untouched for everyone else. End the session and the agent pod removes itself.

Her list of practical points: no root access needed, available for VS Code, IntelliJ and as a CLI, works regardless of language, and doesn't care whether your cluster runs a service mesh or sits behind a VPN. Several local processes can each attach to a different remote pod at once.

## Who should watch

Developers on teams with many microservices whose "works on my machine" keeps failing in staging, and platform teams weighing shared dev clusters against one environment per engineer. If you already run mirrord, this is an introduction you can skip; if you've only heard the name, it's a quick way to see the workflow end to end. The questions it leaves for you, such as how to stop two developers stealing the same traffic in a shared cluster, are the ones to take to the docs.

## Related Conf42 talks

- [Mirror Mirror on My local machine](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) by Anita Ihuman at Conf42 Kube Native 2024, her earlier take on the same idea.
- [Ephemeral Environments 101](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments) by Natalie Lunbeck at Conf42 Cloud Native 2024, the per-branch environment alternative.
- [Go development on local k8s with Skaffold](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) by Matan Cohen at Conf42 Golang 2021, the run-it-all-locally approach.

[Watch Anita Ihuman's talk](https://www.conf42.com/Cloud_Native_2025_Anita_Ihuman_kubernetes_development_testing) or the [YouTube recording](https://youtu.be/K8Zk7jiOU4I).

## Watch the talk

[Cloud Testing Without the Wait: Transforming the Kubernetes development experience](https://www.conf42.com/Cloud_Native_2025_Anita_Ihuman_kubernetes_development_testing) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
