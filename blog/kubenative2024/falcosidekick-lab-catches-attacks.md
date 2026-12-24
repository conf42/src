# Hack your own minikube and watch Falcosidekick catch you doing it

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/falcosidekick-lab-catches-attacks

In short: Aleksandra Drobnjak (Sysdig) at Conf42 Kube Native 2024 on runtime Kubernetes threat detection with Falco and Falcosidekick in a ready-made Kali Purple lab

The quickest way to believe in runtime detection is to attack a cluster yourself and see the alert appear seconds later. At Conf42 Kube Native 2024, Aleksandra Drobnjak, Customer Solutions Engineer at Sysdig, hands viewers a pre-built Kali Purple virtual machine with minikube, Kubernetes Goat and Falcosidekick installed, and walks through a few attacks, from a simple exec into a pod to a Metasploit-made root shell, with Falco flagging each step.

It is a hands-on lab more than a lecture: a short slide intro to Falco, then a live session in the VM. Drobnjak works for Sysdig, whose commercial threat detection engine is built on Falco, but everything in the lab is open source.

## Why runtime detection, if you already scan for CVEs?

Her point is that not every attacker needs a CVE. Some exploit identities that ignore least privilege, some exploit compliance drift that a point-in-time report misses, and some are insiders, like a candidate who looks good on paper, interviews well and has a malicious intent. Traditional event management tooling was not built for Kubernetes events and short-lived container logs, so you need eyes on what containers actually do at runtime.

## How Falco and Falcosidekick fit together

Falco, a CNCF graduated project, hooks into the Linux kernel through a kernel module or an eBPF probe, collects system calls, and applies rules (filters for the behaviour you care about) in user space. Each event is tagged with container attributes (ID, name, image repository, tags) and Kubernetes attributes such as namespace and pod name. The rules catch early signs of an attack across the MITRE ATT&CK framework: reconnaissance scripts, privilege escalation, log and shell history deletion, binaries downloaded into containers, exfiltration attempts, and the mass file renaming of ransomware campaigns.

Falco on its own ships only a handful of output destinations. "It can fan out Falco's output to over 60 destinations," Aleksandra Drobnjak said at Conf42 Kube Native 2024 of Falcosidekick, across web, chat ops, logging, streaming, alerting and observability platforms. The lab uses Falcosidekick UI, a web view of events by rule, severity and tag, with Swagger docs for API queries.

## What is in the lab VM?

The VM runs Kali Purple, the defensive Kali project structured around the NIST framework's identify, protect, detect, respond and recover. On top: tools for a local Kubernetes cluster, Kubernetes Goat (an intentionally misconfigured learning platform), Kubenomicon (offensive and defensive Kubernetes techniques with practical commands, building on Microsoft's Kubernetes threat matrix), Nmap and Metasploit, and Atomic Red Team tests to simulate ATT&CK-style attacks.

Her setup tips save time: start minikube with about 2 GB less RAM than the VM has (16 GB on her 20+ GB VM, try not to go below 8 GB) and at least two vCPUs, and if Kubernetes Goat pods land in error state, run its teardown and setup scripts again.

## Three attacks, three alerts

First, the Kubenomicon exec-inside-container technique: `kubectl exec` into a pod in the secure-middleware namespace, and Falcosidekick UI reports a terminal shell in a container with the default rules.

Second, the Kubernetes Goat RBAC least-privilege misconfiguration scenario, the classic case of a team granting more than it needs. From inside a pod, the API server address comes out of environment variables, a service account token turns up, and Falco reports that the Kubernetes API server was contacted from a container. Feeding the token to Metasploit's Kubernetes modules shows one token limited to get, list and watch in a single namespace; a second token allows every action on every resource across all namespaces. The exec exploit module then creates a new pod and drops her into a root shell, and the pod creation shows up in the UI.

Third, an Atomic Red Team rootkit test from a pod triggers another default rule. The lesson across all three is that the default Falco ruleset already covers a lot of the noisy first steps attackers take.

## Where to go after the lab

Her next step is Falco Talon, the response engine for Falco detections, which can invoke an AWS Lambda function, enforce a Kubernetes network policy, or label a suspicious pod or terminate it. She also points to Sysdig's free Falco training for writing your own rules, and the Falco Slack community.

## Who should watch

Platform engineers and SREs who run Kubernetes and have never seen what their cluster looks like to an attacker, security engineers new to containers, and anyone preparing for a Kubernetes security certification. Bring a machine that can spare a lot of RAM if you want to follow along.

## Related Conf42 talks

- Thomas Labarussias on [protecting applications with Falco and eBPF](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications) at Conf42 Observability 2023.
- Venukumar Chirlawar on [multi-layered cloud security and threat detection](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered), at the same event.
- Graziano Casto on [policy, RBAC and authorisation](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.

[Watch Aleksandra Drobnjak's talk](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection)

[Watch the talk on YouTube](https://youtu.be/CGmw9UIvwAI).

## Watch the talk

[Runtime Kubernetes Security: Hands-On Threat Detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
