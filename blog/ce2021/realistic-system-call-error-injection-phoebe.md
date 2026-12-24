# Inject the syscall errors your app already sees, just more often

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/realistic-system-call-error-injection-phoebe

In short: Long Zhang (KTH Royal Institute of Technology) at Conf42 Chaos Engineering 2021 on Phoebe, which amplifies real system call errors into chaos experiments

Linux has more than 300 system calls and more than 100 error codes, and most of the combinations never happen in production. Long Zhang, PhD student at KTH Royal Institute of Technology, presented Phoebe at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Long_Zhang_error_injection_system_calls): a fault injection framework that watches which syscall errors your application already hits, then turns up their rate in experiments. Realistic failures, observed in less time.

## Why not inject errors at random?

Zhang lists three open problems in chaos engineering: evaluating resilience at different levels, automating experiments, and efficiency. He tackles the third. Experiment time in production is limited and risky, so spending it on failures that can never occur is waste. If the failure model comes from errors that really happen, every experiment teaches you something about a scenario you will meet.

## Do healthy apps really fail system calls?

His demo is the best part. He attaches a syscall monitor to OBS, the program recording his talk, which is plainly working. Within seconds the per-second report shows failing calls: futex returning EAGAIN, and execve failing four times in one second with ENOENT.

"Every application indeed does lots of system calls, and some of them failed naturally," Zhang said at Conf42 Chaos Engineering 2021. A dashboard from an email server they ran in production, subscribed to real mailing lists for natural traffic, shows the same thing at scale: about ten kinds of syscall errors, some frequent, some rare, all while the server worked fine. The question is what happens when the rare ones become common.

## How does Phoebe amplify errors?

Phoebe has two monitors, one for natural errors at the kernel boundary and one for application behaviour (response codes, CPU, heap), so a steady state exists to compare against. An error model synthesiser turns the observations into injection models, an orchestrator runs the experiments through a syscall injector that rewrites return codes, and the output is a resilience report.

The error rate is the share of calls of one type that return a given code within a monitoring interval. Phoebe sorts each syscall/error pair into three categories and amplifies each differently:

- **Sporadic** (low maximum rate): inject at a fixed, predefined rate high enough to see the effect.
- **Fluctuating** (high maximum, high variance): inject at the observed maximum, which is known to occur in production.
- **Steady** (high maximum, low variance): multiply the maximum by a factor, to look for the threshold where the app stops coping.

## What did it find?

They evaluated it on two Java applications. Hedwig, the email server, crashed or ended up in a corrupted state under some injected errors, so it misbehaved even after injection stopped, while it shrugged off others at rates well above the natural ones. TTorrent, a Java BitTorrent client, was resilient to some syscall errors and broke on others that were critical to downloading. Thanks to eBPF, the overhead on response time, CPU load and memory was slight, even in production.

The idea came from Conf42 itself: Zhang learned eBPF and BCC at a Linux observability and chaos engineering workshop at the 2020 edition, went back to Sweden and turned it into a paper.

## What are the limits?

Phoebe targets Java because it wants observability at three layers: the OS, the JVM and the application. The concept should carry over to any Linux executable, and the monitor, visualiser and injector can be reused with small changes. The JVM itself can create or absorb syscall errors, and that interplay is future work. Phoebe is open source in KTH's royal-chaos repository on GitHub, and the paper is on arXiv (2006.04444).

## Who should watch

Chaos engineers looking beyond pod-killing toward kernel-level, evidence-based fault models, and anyone who enjoys eBPF. It's a research talk, but the demo makes it concrete.

## Related Conf42 talks

- Long Zhang's earlier talk on [chaos engineering for the JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm) at Conf42 Chaos Engineering 2020.
- Tammy Bryant Butow on [breaking the network](https://www.conf42.com/Chaos_Engineering_2021_Tammy_Bryant_Butow_breaking_network) at the same event.
- Francesco Sbaraglia and Michele Dodic on [accelerating resilience with eBPF](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) at Conf42 Chaos Engineering 2024.

[Watch Long Zhang's talk](https://www.conf42.com/Chaos_Engineering_2021_Long_Zhang_error_injection_system_calls)

[Watch the talk on YouTube](https://youtu.be/NbAUmoifzdQ).

## Watch the talk

[Maximizing Error Injection Realism for Chaos Engineering with System Calls](https://www.conf42.com/Chaos_Engineering_2021_Long_Zhang_error_injection_system_calls) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
