# Chaos-test the ingress controller, the data plane must keep proxying

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/chaos-test-the-ingress-controller-not-the-proxy

In short: Jintao Zhang (API7.AI) at Conf42 Chaos Engineering 2023 on using LitmusChaos to prove Apache APISIX Ingress keeps serving traffic when its controller fails

An ingress controller has one job that matters, and Jintao Zhang knows it: "Proxy traffic is the most important capability so I write it three times," he said at Conf42 Chaos Engineering 2023. Zhang, Technical Expert at API7.AI, Apache APISIX PMC member and a Kubernetes Ingress-NGINX maintainer, showed how the APISIX Ingress project used LitmusChaos to check that traffic keeps flowing when the controller itself misbehaves - and the bug it turned up.

It is a compact maintainer's talk: one open-source project testing another, with a clear method you can lift for your own controllers and operators.

## Where can an ingress controller break?

Zhang starts with the basics. An Ingress is a deliberately simple Kubernetes resource holding routing rules. It does nothing on its own: an ingress controller watches those resources and translates them into proxy configuration. Real deployments need more than the spec offers (access limits, authentication), so controllers extend it with annotations, and every controller does it differently.

Apache APISIX Ingress uses APISIX as the data plane, with nearly 100 built-in plugins, and accepts three configuration styles: plain Ingress, the Gateway API and its own CRDs. The architecture choice that makes the chaos story interesting is the separation of planes. The controller handles routing rules but carries no traffic; every client request goes through the data plane. A retry module re-syncs rules to the data plane once the control plane comes back.

## Which experiments are worth running?

This is the part to steal. Zhang walks the path a configuration takes: user applies Ingress, Gateway API or CRD objects, kube-apiserver authenticates and stores them in etcd, the controller watches and translates, the data plane routes client requests upstream. Then he crosses out what does not need an experiment:

- If kube-apiserver fails, writes fail. Obvious, so no experiment.
- If the data plane itself crashes or loses its network, traffic stops. Also obvious.
- Bad configuration is already covered by end-to-end tests.

What is left is the interesting question: when the ingress controller has a problem - a DNS error, a network interruption, its pod killed - can the data plane still proxy requests normally? The hypothesis follows the template: when the controller pod gets hit with fault X, the client's request still gets a normal response.

His method is the standard five steps, done properly: define the system under test, choose the right experiment, establish a hypothesis, run it (in a controlled environment such as staging, with SLOs in mind), and evaluate the results against the hypothesis.

## Why LitmusChaos?

LitmusChaos is a CNCF incubating chaos framework for Kubernetes, declarative and extensible. Asked why he picked it, Zhang's answer is refreshingly unmarketed: it has the functions he needs and he knows it best. Experiments can be built in the ChaosCenter portal or submitted as YAML manifests, and can be scheduled. He calls out Litmus probes - pluggable checks attached to the chaos engine that decide whether an experiment passed. Results come from the built-in statistics reports; Prometheus and Grafana integration exists, but his scenario did not need it.

## What did it find?

The experiments built confidence that the data plane holds when the controller fails, which matters for a project with many production users. They also found a real bug: after the ingress controller pod was restarted multiple times, configuration could become invalid. The GitHub issue on the project's tracker describes `resolveGranularity: service` no longer taking effect after repeated restarts of the controller. It has been fixed.

Next steps at the time: run the Litmus experiments in the APISIX Ingress project's CI and publish reference docs and examples so users can run the same chaos in their own environments.

## Who should watch

Maintainers of Kubernetes controllers and operators, platform teams running an ingress or gateway, and anyone who wants a worked example of scoping chaos experiments by ruling out the obvious first.

## Related Conf42 talks

- Wei Jin on [Apache APISIX Ingress](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress) at Conf42 Cloud Native 2022.
- Akram Riahi on [chaos engineering with Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) at Conf42 Chaos Engineering 2022.
- Shane Utt on [going beyond Kubernetes Ingress with the Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api) at Conf42 Cloud Native 2023.

[Watch Jintao Zhang's talk](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos)

[Watch the talk on YouTube](https://youtu.be/EstawZAVaVo).

## Watch the talk

[Building a more robust Apache APISIX Ingress controller with Litmus Chaos](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
