# Kubernetes only protects itself, so scan the container in four places

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/container-scanning-four-places-to-scan

In short: Rob Richardson (Cyral) at Conf42 DevSecOps 2021 on where to put container scanning (pipeline, registry, cluster, admission webhook) and a pragmatic fail policy

Kubernetes keeps Kubernetes running; what happens inside your container is your problem. At Conf42 DevSecOps 2021, Rob Richardson, Developer Advocate at Cyral, Microsoft MVP and Docker Captain, explained what container scanning actually does, the four points where you can run it, and why "fail on any CVE" is a policy most teams will regret. The demo wires the open source scanner Anchore into a scripted build and into GitHub Actions.

## Doesn't Kubernetes handle this?

No. The control plane microservices exist to keep the cluster alive and do nothing for the process in your pod. Once an attacker pops one container, every other container is reachable over the network by default, in Docker and in Kubernetes alike. "Namespaces are not a security boundary, they're an organizational boundary," Rob Richardson said at Conf42 DevSecOps 2021. If you want to restrict east-west traffic, that is a service mesh's job.

A container looks a lot like a Linux machine, with a file system, users, processes and ports, and the usual hardening still applies: do not run as root, remove extra users and unused software, keep packages current. What changes is how. Containers are ephemeral, immutable and deterministic, so "we don't run patch Tuesday inside of a container"; you build a new image and replace the old one. A compromised container is evicted, not scrubbed, though you still chase whatever it pivoted to.

## What does a scanner do?

Two things. It inventories the image (OS packages plus every app ecosystem inside it, including the Node libraries your back-end image ships for the front end), then compares that list of names and versions against a vulnerability database. Because images are deterministic, the inventory stays valid for that image hash forever. You do not need to rescan; you re-compare the saved inventory against the latest vulnerability data and find out which running images became vulnerable overnight.

Container scanning sits alongside the other pipeline checks he runs through quickly: unit and integration tests, static analysis, license analysis (does that GPL library make your system open source?), then a policy step that weighs all the results against the organisation's risk tolerance. His slides on robrich.org link several tools per category.

## Where should you scan?

Scanning is slow, so placement matters. If your build takes ten minutes and the scan takes ten, either accept twenty or move the scan downstream.

1. **In the pipeline**, after the image is built and before it is pushed, so vulnerable images never reach the registry.
2. **In the registry**, periodically, to catch images that were pulled from Docker Hub and pushed without going through your build.
3. **In the cluster**, too late in theory, but the only place to catch pods that reference public registries directly.
4. **In a Kubernetes validating admission webhook**, the last gate before a pod starts. Mutating webhooks run in series and can rewrite the YAML; validating webhooks run in parallel and each one says yes or no. An image you have seen before can be checked against stored results in time; a brand-new one cannot be fully scanned in a webhook's time budget, so you reject it and let the pod retry once the scan finishes.

Which ones you need depends on what flows where. If every image, including third-party ones, is rebuilt in your pipeline, the pipeline may be enough.

## Should one CVE fail the build?

His pragmatic answer is usually no. A known vulnerability with no fix does not mean you stop shipping, and the new image may still be safer than what runs in production. One middle ground he suggests: block high-severity findings and anything that already has a patch. The same logic applies to purging the registry: remove vulnerable images that are not in use, but do not delete the one production needs to restart a pod.

## The Anchore demo

Anchore is free, open source and, in his words, "definitely not fast," with docs that are not great either. It starts from a Docker Compose file that runs the same image several times with different arguments, which he notes looks more like a distributed monolith than microservices. The docs promise a feed sync of about ten minutes; his ran from the 20th to the 23rd.

The scripted build runs image add, image wait, then exports vulnerabilities and the package inventory to JSON, fails on findings, saves both files tagged with the image hash, and only then pushes. The GitHub Actions version skips the feed sync entirely, uploads the reports as build artifacts on every run, and exposes a fail-build flag he could not get to work. One finding worth knowing: Anchore reads package manifests, so a JavaScript file dropped straight into a public folder went unnoticed.

## Who should watch

Developers and platform engineers adding scanning to an existing Docker and Kubernetes pipeline, and anyone writing the policy for what a scan failure means.

## Related Conf42 talks

- Brian Vermeer on [breaking into containers](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in) at Conf42 Cloud Native 2021.
- Adrian Gonzalez on [container security](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers) at Conf42 DevSecOps 2022.
- Chris Nesbitt-Smith on [pod security policy](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy) at Conf42 Chaos Engineering 2023.

[Watch Rob Richardson's talk](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe)

[Watch the talk on YouTube](https://youtu.be/vXrWdjMpccI).

## Watch the talk

[Container Scanning: Run Fast and Stay Safe](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
