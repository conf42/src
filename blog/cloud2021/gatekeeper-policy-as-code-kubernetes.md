# RBAC can't enforce your trusted-registry rule. Gatekeeper can

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/gatekeeper-policy-as-code-kubernetes

In short: Ara Pulido (Datadog) at Conf42 Cloud Native 2021 on policy-as-code for Kubernetes with OPA, Gatekeeper and its reusable policy library

RBAC answers who can do what to which resource. It has no opinion on whether that pod has the labels your organisation requires or pulls from a registry you trust. At Conf42 Cloud Native 2021, [Ara Pulido](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper), Technical Evangelist at Datadog, showed how OPA Gatekeeper fills that gap, and how far you get with its community policy library before writing a line of Rego yourself.

The talk is a compact introduction with two live demos on Minikube. If you have never used Gatekeeper, it is a good place to start.

## Why isn't RBAC enough?

She defines policy as the rules that govern what you can and cannot do with a software service. RBAC covers one slice: subject, Kubernetes API resource, verb, as in user ara may create, get and watch pods in a namespace. Authorisation is only a subset of the rules teams want, though. Images only from approved registries, mandatory labels on deployments and pods, digests on container images, CPU and memory limits on every container: none of that is expressible as RBAC.

## Where do OPA and Gatekeeper fit?

The Open Policy Agent, a CNCF project, decouples policy decisions from enforcement. It takes a JSON query, evaluates it against rules written in Rego plus any stored data, and returns a JSON decision. That's all it does; integrations handle enforcement, and Gatekeeper is the one for Kubernetes.

Gatekeeper embeds OPA and plugs into the API server's request path. A request goes through authentication, then authorisation (usually RBAC), then admission controllers, which can validate or mutate it. Gatekeeper registers as a validating admission webhook, with mutation in progress at the time, and blocks requests that violate a policy.

It is also Kubernetes native: policies are CRDs, reconciled by a controller. A ConstraintTemplate holds the Rego and declares parameters; a Constraint instantiates it. One required-labels template becomes namespaces must carry a gatekeeper label and, separately, pods in default must carry do-not-delete. Because they're ordinary objects, they live in Git with the rest of your cluster config.

## Do you have to learn Rego first?

No, and that's the main message. The common rules are the same everywhere; only the values change. The Gatekeeper Library, part of the OPA organisation, ships tested templates (HTTPS-only ingresses, required labels, allowed registries) with sample constraints and objects that should fail them. "The goal of this talk is for you to see the opportunity for gatekeeper to be used straight away, even if you don't know Rigo," Ara Pulido said at Conf42 Cloud Native 2021. (The transcript's spelling; she means Rego.)

## What does it look like in a cluster?

Demo one installs Gatekeeper from the default manifest: four CRDs, a gatekeeper-system namespace with a three-replica controller and an audit pod. She applies the required-labels template from the library and adapts the sample constraint so every pod needs a conf42 label key. A typo bites first (the kind must be Pod, singular), which is the most realistic thing in the demo.

The audit pod then reports violations on existing objects without deleting them, here 14 pods, so you can roll out a new rule and clean up gradually. A new NGINX pod without the label is rejected with a clear message; add the label and it goes through.

Demo two needs context beyond the object itself: every ingress host must be unique. A Config object tells Gatekeeper to sync ingress objects into OPA's data. The first ingress is admitted, a second with the same host is rejected.

## Can you see what it's doing?

Gatekeeper exposes metrics out of the box: template and constraint counts, webhook request counts and latency, violations. Datadog's agent autodiscovered the pods and filled a ready-made dashboard, including those 14 violations. That's her employer's product; the metrics themselves come from Gatekeeper.

## Who should watch

Platform teams that have outgrown RBAC and want guardrails without building admission webhooks by hand. Rego experts can skip it.

## Related Conf42 talks

- Noaa Barki on [OPA, Conftest and Gatekeeper in action](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action) at Conf42 Cloud Native 2022.
- Mofizur Rahman's [Kubernetes security jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart) at the same event.
- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent) at Conf42 SRE 2022.

[Watch the talk on YouTube](https://youtu.be/l-3tBjuPv_I).

## Watch the talk

[Embracing change: Policy-as-code for Kubernetes with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
