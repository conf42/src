# Don't touch the tested container, bolt a Python sidecar onto the pod

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/python-sidecars-for-kubernetes-pods

In short: Moshe Zadka (Palo Alto Networks) at Conf42 Python 2022 on small Python sidecars for readiness, metrics and scheduled jobs in Kubernetes pods

The application is built, the container passes its tests, and now someone wants readiness checks and Prometheus metrics. At Conf42 Python 2022, Moshe Zadka, Principal Engineer at Palo Alto Networks, made the case for leaving that container alone and adding a small Python sidecar to the pod instead, and set himself the challenge of fitting each sidecar's code on one slide.

It is a fast, funny talk with a Kubernetes refresher up front and a party trick at the end.

## What do you need to know about pods first?

A pod is the unit Kubernetes runs, though not usually what you configure. Its containers always share a network namespace, so 127.0.0.1 is the same for all of them; they may share the process namespace and volume mounts; they never share the filesystem. Readiness answers whether the pod is good, and it matters because a Service routes only to good pods. TCP and HTTP checks are the norm, and he steers people away from command checks.

A sidecar is not a Kubernetes type, just a shape your YAML takes: an extra container next to the one that does the work. He is cheerfully uninterested in arguing what counts as a true sidecar. The classic example is a web app caching to files, with a sidecar that deletes the old ones.

## Why split it out at all?

Three reasons. Each container gets its own resource limits, which helps capacity planning. Restarts and logs stay separate, so dashboards and tools like Prometheus see each one clearly. And both containers stay simple, with Kubernetes handling the supervision you would otherwise write yourself.

Python fits the job because sidecar needs show up late, when the schedule is tight, and because the sidecar is often owned by a different team (infrastructure, SRE) and has to keep up as the main container changes. Quick prototyping and quick iteration matter more than raw speed here.

## The sidecars on a slide

All of them talk to the main container over localhost with httpx, served by Pyramid where they need an endpoint.

- **Readiness.** Fetch a JSON value from the app and raise an exception if it is not 5, so the framework returns a 500. His exception of choice is dividing one by zero, the shortest code that raises in Python.
- **Metrics.** A Prometheus client registry with a latency gauge, fed by a synthetic request to the app on every scrape, so you see slowdowns even if the app never measures itself.
- **Scheduler.** Call the app's flush-queues endpoint every 60 seconds. A CronJob would start a new pod; this has to flush the queue inside each running container.

## How do you read a log you can't see?

The finale is a log analyser for a container that writes to /var/log/something on its own filesystem, with no shared volume allowed. With shareProcessNamespace enabled on the pod, the sidecar reads the inode of its own root under /proc, loops over the other processes until it finds one whose root differs, and reads the peer's log through that process's root link, counting lines and posting them to a metrics endpoint every minute.

"That you can do the impossible in three slides, not even full slides worth of code," Moshe Zadka said at Conf42 Python 2022, admitting he had failed his one-slide rule.

## Make your containers sidecar friendly

His closing advice is aimed at whoever builds the main container: treat containers as black boxes and keep them simple, but give them good internal APIs, for example on a separate port that is exposed only to peers in the pod. Packaging into containers is good; packaging into separate containers is better.

## Who should watch

Python developers who deploy to Kubernetes, and SREs who keep being asked to add health checks to images they did not build. The code is written for slides, not production, as he says himself.

## Related Conf42 talks

- Michael Schilonka on [debugging containers with sidecars and Gefyra](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra).
- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus).
- Rohit Ghumare on [whether a sidecarless service mesh is real](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_).

[Watch Moshe Zadka's talk](https://www.conf42.com/Python_2022_Moshe_Zadka_side_cars)

[Watch the talk on YouTube](https://youtu.be/-vNSfodp8tg).

## Watch the talk

[Python Side-Cars](https://www.conf42.com/Python_2022_Moshe_Zadka_side_cars) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
