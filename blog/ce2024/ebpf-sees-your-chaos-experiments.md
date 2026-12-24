# With eBPF in the kernel, your chaos experiment has nowhere to hide

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/ebpf-sees-your-chaos-experiments

In short: Francesco Sbaraglia and Michele Dodic (Accenture) at Conf42 Chaos Engineering 2024 on eBPF and GenAI to observe, design and seed chaos experiments

A chaos experiment you cannot observe is just an outage you scheduled. Francesco Sbaraglia, SRE Tech Lead at Accenture, and his colleague Michele Dodic used their [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) to argue that eBPF fixes the observing part: it watches every system call on a Kubernetes node, which lets you see the experiment, stop it, and even replay a real incident as a new one. A GenAI copilot then turns that data into the next hypothesis.

They are upfront about the angle: the focus is security observability, not security itself.

## What does eBPF actually add to chaos engineering?

Michele walks through the basics. eBPF (extended Berkeley Packet Filter) runs sandboxed programs in a privileged context, which makes the kernel programmable. It started in networking and is used by Meta, Google and Netflix among others. It extends the kernel without changing the kernel source or rebooting. A process makes a system call such as execve, the call fires the eBPF program you attached, and you see it. A short Python snippet with the BCC library shows the hello-world version: attach a function to execve and every new program on the machine triggers it.

That is the hook for chaos work. With eBPF on every node, "the kernel becomes a sort of big brother because from this point onwards it is able to see basically everything," Michele Dodic said at Conf42 Chaos Engineering 2024. One deployment or a sprawling microservice estate, the eBPF view scales with it, and it needs no application or configuration changes.

## Four problems, one kernel hook

The talk is built around four challenges the pair keep meeting, each with an answer:

- **Connectivity troubleshooting across distributed Kubernetes clusters.** eBPF shows what is really happening inside containers, including the ones doing things they should not.
- **Visibility and control during experiments.** eBPF events and metrics feed the Big Red Stop Button, the abort switch borrowed from factory machinery, and become input for AI prediction.
- **Security chaos experiments.** Using Cilium's eBPF network policies, they isolate pods and run network, service mesh, multi-cluster and resource exhaustion experiments without killing pods or deploying new tools. The slides list the top three Kubernetes attack routes as misconfigured containers, unintentional cluster misconfiguration and malicious container images; the talk focuses on the second.
- **The very first experiment.** A Chaos Engineering Copilot built on generative AI, fed with postmortems, incident data, architecture documents, eBPF behaviour data and live observability data.

## The copilot is a prompt, and that is fine

Francesco shows the copilot as a small script against the OpenAI service, run from the CI/CD pipeline on every deployment. A system role makes the model a chaos experiment expert, a second step adds context (past incidents, postmortem reports, live data), and the last asks for a step-by-step hypothesis and experiment for one service. Each finished experiment feeds the next run. The advice is the right kind of cautious: "We always need to validate before we run."

## The demo: Tetragon watching a boutique shop

The live part runs the Online Boutique microservices demo, with Hubble UI showing traffic between services and the checkout service as the target. Tetragon listens for eBPF events. Francesco applies tracing policies one by one (loaded libraries, capability use, every process, then all TCP connections) and plays the bad guy inside a container, listing users and probing for privilege escalation. Every step lands as an event. A CPU stress experiment shows up too, as a process event, so you can confirm the experiment does what you meant it to do.

The TCP policy is the clever bit. It logs Locust, the load generator, opening connections to the front end, plus some calls that are not normal ones. Capture that from a real production incident, hand it to AI, and you can rebuild the incident as a controlled experiment. Running experiments directly in kernel space is next, and he admits it is a bit dangerous, so it stayed out of this demo.

## Who should watch

Platform engineers and SREs running chaos on Kubernetes who want better proof of what an experiment did, and anyone curious where eBPF tools such as Cilium, Hubble and Tetragon fit in a resilience practice. Michele's closing advice: "Start simple and scale fast."

## Related Conf42 talks

- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops) at Conf42 Chaos Engineering 2022.
- Indika Wimalasuriya on [generative AI across the chaos workflow](https://www.conf42.com/Chaos_Engineering_2024_Indika_Wimalasuriya_smart_chaos_generative_AI), from the same event.
- Thomas Labarussias on [Falco and eBPF for protecting applications](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications) at Conf42 Observability 2023.

[Watch the talk on YouTube](https://youtu.be/VcTYEkCL8aE).

## Watch the talk

[Chaos Engineering in the Fast Lane: Accelerating Resilience with AI and eBPF](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
