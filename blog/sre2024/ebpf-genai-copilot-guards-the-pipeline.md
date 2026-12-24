# An eBPF honeypot and a GenAI copilot as a deployment gate

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/ebpf-genai-copilot-guards-the-pipeline

In short: Michele Dodic (Accenture) at Conf42 SRE 2024 on a five-stage AIOps journey ending in zero-touch ops, with eBPF and a GenAI copilot guarding deploys

Most AIOps talks stop at a maturity diagram. Michele Dodic, SRE Associate Manager at Accenture, and his colleague Anastasia (Nastia) Archangelskaya, Cloud Advisory Manager at Accenture, keep going at Conf42 SRE 2024: after the roadmap from reactive monitoring to zero-touch operations, they run a GitLab pipeline where an eBPF experiment catches a container reading `/etc/passwd` and an OpenAI-backed SRE copilot tells you not to ship it.

The takeaway is modest on purpose. Michele Dodic said at Conf42 SRE 2024: "start simple and scale fast."

## Why would an SRE want AIOps at all?

The problems on the list are familiar to anyone on call: siloed multi-cloud estates nobody sees end to end, incidents that spread before anyone has fixed them, and alert fatigue from monitoring that fires without correlating anything. Michele frames the answer in SRE terms: measure everything, learn from failure, automate what makes sense. Better MTTD and MTTR need end-to-end insight first, which is why observability is the prerequisite for AIOps and not an optional extra.

## What does the journey look like, stage by stage?

Nastia walks through it as a ship at sea, which works better than it sounds:

- **Monitoring** (the vigilant lookout): metrics on speed, fuel and engine health, someone shouting when a number goes red. Is it working or not?
- **Observability**: add the captain's journal (logs) and follow the crew (traces). Metrics, logs and traces together tell you why, not just what.
- **Full-stack contextual observability**: the business context. Sailing from Italy to Spain needs one amount of fuel; Italy to Spain via Alexandria needs another. Topology-based correlation and root-cause analysis live here.
- **Intelligent or predictive observability**: machine learning on historical data, so you see the failure before it happens. Resolution is still manual.
- **Autonomous, zero-touch AIOps**: the ship steers itself and heals itself.

She is clear that this is iterative, that different parts of one organisation sit at different stages, and that not every team needs to reach the last one. Knowing where you are is the point of the exercise.

## Where does eBPF fit?

Michele gives a short eBPF refresher: sandboxed programs in a privileged context, extending the kernel without changing its source or rebooting. Programs are event-driven, firing on syscalls such as `execve`, so the kernel sees everything your containers do. In his words, "the kernel becomes a sort of big brother as it is able to see everything."

That visibility is the answer to the black-box container. The talk covers three use cases:

1. **Risk assessment in containerized applications.** eBPF watches container creation, file access and networking per node, and scales from one pod to a large microservice estate, feeding a mission control dashboard that can trigger remediation.
2. **Blocking deploys to an unstable production.** A pipeline stage filters eBPF events; an AI model using context and topology data detects that prod is unhealthy and blocks any deployment until it recovers. Several teams shipping features concurrently is exactly when you want that gate.
3. **An SRE copilot on GenAI.** When response time rises and the error budget burns, one process pages the SRE team while another asks OpenAI for a draft post-mortem and suggested remediation, shown on the mission control dashboard.

## What does the demo show?

The demo is a DevSecOps pipeline in GitLab: deploy the app to Kubernetes, deploy a honeypot, run an eBPF experiment with Cilium's Tetragon, then pass the Tetragon output to the OpenAI copilot. Tetragon logs show `/etc/passwd` exposed in the container; the copilot flags it as a security risk before anything reaches production. A cleanup stage tears it down. Mission control is built on Dynatrace, first as a classic dashboard of eBPF attack events and honeypot heartbeat, then as a custom AppEngine app tracking each pipeline stage, failure ratio and the copilot's suggestions.

It is a demo, not a production case study: no fleet numbers, no false-positive rates. The pattern is the useful part, and it is easy to copy with open-source parts.

## Who should watch

SREs and platform engineers who want a vocabulary for where their team sits on the AIOps curve, and anyone curious how eBPF security events and an LLM can sit together as a pipeline gate. If you already run Tetragon or Falco in CI, the maturity model is the new material; if you don't, the demo is.

## Related Conf42 talks

- Francesco Sbaraglia and Michele Dodic on [accelerating resilience with eBPF](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) at Conf42 Chaos Engineering 2024.
- Thomas Labarussias on [protecting applications with Falco and eBPF](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications) at Conf42 Observability 2023.
- Nikolay Sivko on [zero-instrumentation observability with eBPF](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf), also at Conf42 SRE 2024.

[Watch Michele Dodic and Anastasia Archangelskaya's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Michele_Dodic_Anastasia_Archangelskaya_journey_nextgen_aio)

[Watch the talk on YouTube](https://youtu.be/qMxcF6-W5Vo).

## Watch the talk

[Journey to Next-Gen AIOps Powered by eBPF and GenAI](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Michele_Dodic_Anastasia_Archangelskaya_journey_nextgen_aio) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
