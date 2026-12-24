# Your production container has no vim, and that is fine

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/kubectl-debug-koolkits-and-production-snapshots

In short: Shai Almog (Lightrun) at Conf42 Cloud Native 2022 on debugging Kubernetes in production with kubectl debug, KoolKits images and developer observability

You `kubectl exec` into a misbehaving pod to change one log level and find there is no editor, no htop and no debugger. At Conf42 Cloud Native 2022, Shai Almog, Developer Advocate at Lightrun, showed three answers in increasing order of scale: `kubectl debug` with ephemeral containers, the open-source KoolKits images that fill those containers with tools, and developer observability for bugs you cannot pin to one pod.

## Why is Kubernetes harder to debug than a box?

He names three problems. Scale: the failure might be on any of hundreds of pods. Depth: it can sit in the orchestrator, the container or the code, and each layer needs a different skill set. And the bare-bones container: lean images are good practice, but once you are inside one, there is nothing to work with except luck with the logs.

Installing tools by hand inside the live pod is the obvious fix and the wrong one. Shai Almog said at Conf42 Cloud Native 2022: "We don't want people in production just installing packages left and right, even if it's cleaned up." A pod's state should be described by its manifest, not by whoever ran `apt-get` last.

## Ephemeral containers: bring your own toolbox

`kubectl debug` adds an ephemeral container to a running pod. It vanishes when the pod is destroyed, it works on crashed pods and on bare images, and it can come from a completely different image with a full distro inside. He notes the feature arrived in Kubernetes 1.23, so hosted clusters need checking first.

His demo starts with the `busybox` image that the `kubectl debug` docs reference. Technically you are now in a new container rather than the app's, and you still have no vim. You could build your own debug image, but as he points out, everyone wants roughly the same tools.

## KoolKits: one opinionated image per runtime

That is the gap KoolKits fills: curated, platform-specific images for `kubectl debug`, built on Ubuntu so you get a desktop-grade distribution. There are four:

- **Go**: a Go debugger, pprof and friends.
- **JVM**: SDKMAN!, jmxterm, honest-profiler, VisualVM.
- **Node.js**: nvm, 0x, vtop.
- **Python**: pyenv, ipdb, IPython.

All of them add the basics (vim, htop), networking tools such as traceroute and nmap, and clients for PostgreSQL, MySQL and Redis. With access to the main container's file system and process namespace, he edits the log level from INFO to ERROR with vim, and mentions profiling, GDB or JDB, and JMX operations through jmxterm. The package list is open to pull requests.

## What about bugs on a hundred pods at once?

A debugger only helps if you know which server shows the bug, and attaching one in production risks a stuck breakpoint or an expensive condition. Shai Almog said at Conf42 Cloud Native 2022: "JDWP itself is literally an open invitation for hacking." Logs rarely contain the line you need, and APM-style observability is built for the big picture, not for one variable in one method.

His answer is what he calls developer observability. Shai Almog said at Conf42 Cloud Native 2022: "With developer observability, we flip that, we ask questions and then instrument based on those questions."

This part is a demo of his employer's product, Lightrun, with an agent in every pod and actions created from the IDE. Unlike `kubectl debug`, the agent has to be installed before the problem happens. He shows:

- **Injected logs** with expressions in curly braces; expressions that are too expensive or change state are rejected, and a log point pauses itself when CPU use crosses a threshold.
- **Snapshots**: stack trace and variables like a breakpoint, without stopping the server.
- **Conditional snapshots** that fire for one user ID only, for the bug only one customer sees.
- **Metrics**: counters per line, method duration, and timing for a code block, piped to StatsD or Prometheus.
- **Tags** that group agents (production, green, blue) so one action runs across many pods.

## Who should watch

Developers who own services on Kubernetes but do not live in it, and platform teams deciding what debugging access to give them. The first half is vendor-neutral and immediately useful; the second half is a product demo, clearly labelled as such.

## Related Conf42 talks

- Michael Schilonka on [debugging containers with Gefyra](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra) at the same event.
- Shai Almog's follow-up on [kubectl debug and observability](https://www.conf42.com/Cloud_Native_2023_Shai_Almog_debugging_containers_kubectl_debug_observabilit) at Conf42 Cloud Native 2023.
- Pravar Agrawal on [debugging a cluster on call](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pravar_Agrawal_debugging_cluster_oncall) at Conf42 SRE 2024.

[Watch Shai Almog's talk](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits)

[Watch the talk on YouTube](https://youtu.be/eY4hyuaJEWI).

## Watch the talk

[Debugging at Scale in Production - Deep into your Containers with kubectl debug, KoolKits and Continuous Observability](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
