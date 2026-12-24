# An ingress controller that never reloads, and can live outside the cluster

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/apache-apisix-ingress-controller-design

In short: Wei Jin (API7) at Conf42 Cloud Native 2022 on the design of the Apache APISIX Ingress controller - dynamic config, plugins, a decoupled data plane

Kubernetes already has plenty of ingress controllers, so why build another? At Conf42 Cloud Native 2022, Wei Jin, Software Engineer at API7, Apache APISIX PMC member, Apache SkyWalking committer and the founder of the Apache APISIX Ingress controller, gave three reasons: configuration changes apply without reloads, one readable resource can describe a complex route, and the controller is split from the proxy, so the gateway can even sit outside your clusters. It's a short, focused talk, best watched by people choosing an ingress for a new platform.

## What is APISIX Ingress?

Apache APISIX is a dynamic, real-time API gateway and a top-level Apache project. Its data plane handles traffic with a large plugin library; its control side exposes an Admin API. The ingress controller is the bridge to Kubernetes. It usually sits at the edge of the cluster as the entry point, forwarding requests to services.

The mechanism is a standard controller loop. It watches the Kubernetes API server for Secrets, Endpoints and Ingress objects, plus its own custom resources such as ApisixRoute, ApisixUpstream and ApisixTls. It converts and diffs them, then pushes the result into the APISIX cluster through the Admin API. You can configure it with plain Ingress resources or with the CRDs.

The feature list he gives: dynamic configuration, service discovery, flexible load-balancing strategies, built-in health checks, traffic splitting, more than 70 official plugins and support for custom ones.

## A short history

He wrote the first line in 2019. The project was donated to the Apache Software Foundation in December 2020 and, after half a year of community polishing, shipped its first GA release in June 2021. At the time of the talk, 1.4 was the latest release and 1.5 was on the way, with a steadily rising contributor curve.

## Why another ingress?

First, everything in APISIX takes effect dynamically, with no reload when the configuration changes. Anyone who has watched a proxy reload drop long-lived connections will see why that's the headline.

Second, readability. His traffic split example is one resource in two parts: a match section with the routing rules and a backends section with the weights between upstreams. The whole canary is one declarative file you can read top to bottom.

Third, plugins as the extension model. Want CORS or URI rewriting on that route? Add a plugin to the same declaration. There's no code embedded in your YAML, just a few named variables per plugin, which keeps the configuration general and readable.

## Can the gateway live outside the cluster?

This is the most interesting design choice. Unlike ingresses that bundle controller and proxy into one deployment, APISIX Ingress keeps them separate. Wei Jin said at Conf42 Cloud Native 2022: "The advantage of this is that you can deploy them together or separately."

Together, it behaves like any other ingress for one cluster. Separately, the APISIX cluster runs outside Kubernetes and fronts traffic for several Kubernetes clusters at once. All routing is managed in one gateway cluster, and you save a forwarding hop. The catch is the one he names: you have to sort out networking between the gateway and the clusters.

## What was next

Two items on the roadmap: support for the Kubernetes Gateway API, and a deployment mode without etcd, aimed at people who'd rather not run another stateful store. "I think users who mind etcd being stateful will be happy to hear about that."

## Who should watch

Platform engineers comparing ingress controllers, and teams with multiple clusters who'd like one gateway in front of all of them. It is a brisk overview, not a tutorial, so pair it with the project docs.

## Related Conf42 talks

- Jintao Zhang on [testing the APISIX Ingress controller with Litmus Chaos](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos) at Conf42 Chaos Engineering 2023.
- Shane Utt on [moving beyond Ingress to the Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api).
- Bobur Umurzokov on [API gateway plugins](https://www.conf42.com/Observability_2023_Bobur_Umurzokov_api_gateway_plugins).

[Watch Wei Jin's talk](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress)

[Watch the talk on YouTube](https://youtu.be/bjumLUNzwUk).

## Watch the talk

[Simpler and more flexible Kubernetes Ingress: Apache APISIX Ingress](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
