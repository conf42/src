# Ingress is frozen, so here's the Gateway API migration on GKE

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/ingress-frozen-gateway-api-hands-on-gke

In short: Yuri Bacciarini (CRIF) at Conf42 DevOps 2024 rebuilds an Ingress setup with Gateway API on GKE, adding header routing, rewrites, canary and blue-green

The Kubernetes docs say the Ingress API is frozen: no new features, ever, in favour of the Gateway API. At Conf42 DevOps 2024, Yuri Bacciarini, Senior DevOps Engineer at CRIF, took that as his cue to [say goodbye to Ingress](https://www.conf42.com/DevOps_2024_Yuri_Bacciarini_kubernetes_ingress_gateway_api) properly: a short history, an honest list of what Ingress never did, and a hands-on GKE demo that rebuilds an Ingress setup with Gateway API and then does the things Ingress needed annotations for.

## Is Ingress actually going away?

He reads the word choice with some suspicion. "What I suppose is that the frozen word has been carefully chosen to avoid riots from kubernetes users," Yuri Bacciarini said at Conf42 DevOps 2024, adding that this is his opinion and the softer word may come before a deprecation. Then, as any Hitchhiker's Guide fan would, he tells the room not to panic.

The timeline he gives: Ingress arrived in 2015, became stable in 2020, and the Gateway API hit v1.0 GA on 31 October 2023 (he wonders aloud whether that date was trick or treat). The official Gateway API FAQ answers the replacement question with a no, since Ingress has been GA since Kubernetes 1.19 and controllers are expected to keep supporting it. "But in my opinion I'd say the answer is yes," he said.

## What did Ingress never do?

Nothing is wrong with Ingress for the basic job of exposing HTTP, he says. The trouble starts with real systems. Out of the box there is no path rewrite, no weighted routing, no header manipulation, and the Ingress config can't live in a different namespace from the pods it serves. Every controller filled those gaps with its own annotations, so a typical NGINX Ingress grows a header of `nginx.org/...` timeouts and body sizes that no other controller understands. Portability, the original goal, quietly went out of the window.

The deeper problem is that it isn't role oriented. TLS, hostnames and routing all sit in one resource, so developers end up handling certificates they shouldn't need to touch.

He credits Istio as the design's visible inspiration (HTTPRoute plays the role of Istio's VirtualService) and points to the Kubernetes Podcast episode with Rob Scott, lead of the SIG Network Gateway API project, for the backstory.

## The hands-on: same app, two hats

The demo runs on a GKE Autopilot cluster, and all the material sits in his [k8s-gateway-api-playground](https://github.com/texano00/k8s-gateway-api-playground) repository. First the baseline: a blue app exposed with a GCE Ingress, a cloud load balancer, and a hostname faked through `/etc/hosts`. It works, and that's all it does.

Then he wears the cluster operator hat. GKE already ships the GatewayClasses (four of them in his cluster). He creates an `infrastructure` namespace and puts the Gateway there: an HTTP listener on port 80, a hostname, and a rule for which namespaces may attach routes. The TLS secret can be referenced from another namespace, which, as he notes, lets a separate team own certificates entirely.

Then the developer hat, in a separate `development` namespace. One HTTPRoute pointing at the Gateway in `infrastructure` and the blue app gives the same result as the Ingress, on a new load balancer. From there, each step is a small edit to the same route:

- A `RequestHeaderModifier` filter adds a custom header, visible in the app's output.
- A `URLRewrite` filter changes the path the app receives, while clients still call `/`.
- A **canary by header**: requests carrying a traffic header with value `test` go to the green app; everyone else stays on blue.
- A **blue-green split** with weights, 50% to each, the starting point for shifting traffic gradually.

None of it needed a controller-specific annotation, which is the whole argument in four YAML diffs.

## What is coming next?

The closing teaser is Gateway API for service mesh, alpha at the time: the same HTTPRoute attached to a Kubernetes Service instead of a Gateway, bringing those routing features to east-west traffic.

## Who should watch

Teams running Ingress with a pile of annotations and wondering what a migration looks like in practice, and platform engineers who want to give developers routing control without giving them the TLS keys. If you want the theory side, pair it with Gregorio Palama's talk from the same event; this one is the lab session.

## Related Conf42 talks

- Gregorio Palama's [K8s Gateway API 101](https://www.conf42.com/DevOps_2024_Gregorio_Palama_k8s_gateway_api), also at Conf42 DevOps 2024, covers the personas and GAMMA in more depth.
- Shane Utt on [going beyond Kubernetes Ingress with Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api) at Conf42 Cloud Native 2023.
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.

[Watch the talk on YouTube](https://youtu.be/JL7ZKM3wvcg).

## Watch the talk

[Bye Kubernetes Ingress, Long Life to Gateway API](https://www.conf42.com/DevOps_2024_Yuri_Bacciarini_kubernetes_ingress_gateway_api) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
