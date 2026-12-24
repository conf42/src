# Malicious packages phone home, so firewall the CI runner with eBPF

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/ebpf-egress-control-ci-runners

In short: Mert Coskuner (Yahoo) and Cenk Kalpakoglu (Kondukto) at Conf42 Cloud Native 2024 on kntrl, an eBPF agent blocking rogue egress from CI runners

Most malicious packages that land in a pipeline need to talk to the network: to send stolen credentials out, or to pull the next stage in. Mert Coskuner, Principal Product Security Engineer at Yahoo, and Cenk Kalpakoglu, CEO and co-founder of Kondukto, turned that into a defence at Conf42 Cloud Native 2024: kntrl, an open source eBPF agent that runs on the CI runner, watches every outbound TCP and UDP connection and blocks the ones your policy doesn't allow.

It is a short talk in three parts: why (the threat), how (eBPF), and a demo on a GitHub Actions runner.

## How bad is the package problem?

The slides cite Sonatype detecting 245,032 malicious packages in 2023 alone, twice as many software supply chain attacks as in 2019 to 2022 combined. Mert Coskuner groups the attack vectors into three: vulnerable or typosquatted packages, compromised or look-alike pipeline tools, and broken artifact integrity, where code or a container image is swapped to deploy a crypto miner or a backdoor.

His worked example is an npm package, execution-time-async, posing as the code profiler execution-time and reported by Phylum. It steals login credentials and passwords from browsers, then downloads a Python script to control the compromised machine remotely, and its author keeps changing the IP addresses to stay hidden. It was tied to a North Korean threat group. When the team analysed attacks like this one, including the Lazarus group's, the common pattern was the network layer.

## Why eBPF?

Cenk Kalpakoglu explains the choice. They wanted to monitor and prevent at runtime, and eBPF lets you "write kernel level applications without literally writing or compiling anything in the kernel," Cenk Kalpakoglu said at Conf42 Cloud Native 2024. Thanks to compile once, run everywhere, one binary works on any recent Linux kernel, which covers most CI runners.

The options they explored for future sensors include egress control, DNS queries, file reads and writes, the process tree and spawned processes with their arguments. They started with traffic control.

## How does kntrl work?

The playbook, from the slides:

- Probe TCP events with kprobes on `tcp_v4_connect` and `tcp_close`.
- Probe UDP with a kprobe on `ip4_datagram_connect`.
- Filter egress traffic with a `cgroup_skb/egress` program.
- Decide pass or block in a Go application in user space, which acts as the policy engine.

So the kernel side observes and enforces; the user-space side decides. Events from the pipeline flow up through dedicated channels, and a verdict flows back down to the filter.

## What did the demo show?

First locally: with kntrl running, HTTP calls to Google and Amazon were blocked while the allowed call that downloaded the artifact went through. Then in GitHub Actions, with a deliberately simple workflow: one step simulating a malicious exfiltration call, one uploading an artifact. The malicious step got network unreachable, the legitimate step worked, and a report at the end listed what happened. It ships as a single binary and as a Docker image, depending on your runner.

## What was next for the tool?

The newer version added UDP support and detection of GitHub's meta IP ranges, so traffic to GitHub itself can be allowed or blocked by configuration. In progress at the time: a rule engine based on Open Policy Agent, then a process monitor sensor to track which files a job touches and flag file system anomalies. They asked for contributors from the security and eBPF communities.

## Who should watch?

Platform and security engineers responsible for self-hosted or GitHub-hosted runners, and anyone who has wondered what a poisoned dependency could reach from inside a build. It is a project introduction, not a production case study: no performance numbers, no rollout story. The repository is kondukto-io/kntrl on GitHub.

## Related Conf42 talks

- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks).
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions).
- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf).

[Watch Mert Coskuner and Cenk Kalpakoglu's talk](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners)

[Watch the talk on YouTube](https://youtu.be/UbwK8KDHUS8).

## Watch the talk

[Securing CI/CD runners through eBPF agent](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
