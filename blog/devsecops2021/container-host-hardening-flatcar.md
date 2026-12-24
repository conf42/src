# A hardened Kubernetes cluster still sits on an OS you have to harden

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/container-host-hardening-flatcar

In short: Mathieu Tortuyaux and Sayan Chowdhury (Microsoft) at Conf42 DevSecOps 2021 on hardening the container host with auditd, SELinux, capabilities and seccomp

Every `gcloud container clusters create` ends in the same place: a handful of nodes running an operating system you never looked at. At Conf42 DevSecOps 2021, Mathieu Tortuyaux and Sayan Chowdhury, both Linux engineers at Microsoft and maintainers on the Flatcar Container Linux team, walk through four kernel-level tools that shrink what an attacker can do once they land on that host: auditd, SELinux, Linux capabilities and seccomp.

## What does a container OS actually change?

Mathieu's framing is deliberately plain: a container OS is "not so different from regular Linux", just built with a minimal footprint so the workload, not the base system, is what you operate. He names the field (Bottlerocket from AWS, Container-Optimized OS from Google, k3OS, Flatcar) and then gives Flatcar's lineage in two minutes: Chromium OS gave it the update mechanism and immutable partitions, CoreOS built Container Linux on top, and Kinvolk forked that into Flatcar.

The running example is Alice and Bob, who are asked to rework an infrastructure so the container OS underneath their cluster is secure. The talk is their toolbox, and the speakers say up front that it is only the beginning of a toolbox.

## Can you see what the host is doing? Start with audit

Audit is the Linux framework that turns what the kernel knows into logs, with rules deciding what you want to see. Mathieu's demo is small and effective: run `docker images` and the journal shows nothing, add a rule that watches execution of `/usr/bin/docker`, run it again and the event appears. The point is visibility: you stop flying blind.

## SELinux: do not switch it off, and the demo shows why

Mathieu covers the three modes (disabled, permissive, which only logs violations, and enforcing, which blocks them) and a piece of advice worth screenshotting: when something breaks, disable SELinux temporarily to confirm it is the cause, then file an issue with your distro so the maintainers can fix the policy, rather than leaving it off. He adds that for a distro maintainer, finding the line between too restrictive and too lax is genuinely hard.

The demo mounts `/etc/machine-id` from the host into a Docker container and tries to overwrite it. In enforcing mode the write is refused, because the label on the host file does not match what the container is allowed to touch.

## Capabilities: root is not one switch

Sayan takes over with the idea behind the whole talk: reduce the attack surface. Fewer entry points means a more robust host. Capabilities, introduced in Linux 2.2, break root's powers into small independent privileges, so a compromised process that holds one or two of them cannot take over the machine the way a full root process can.

He explains the capability sets (permitted, inheritable, effective, bounding and ambient), and shows how to read them from `/proc/<pid>/status`, decode the hex with `capsh`, check a live process with `getpcaps` and assign them with `setcap`. The worked example is `ping`. Most distros ship it setuid root because it needs raw sockets. In an Alpine container with all capabilities dropped, pinging flatcar-linux.org fails with permission denied; add back just `NET_RAW` and it works again.

## Seccomp: filtering system calls

Seccomp arrived in Linux 2.6.12 as a strict mode: enable it and the process may only use read, write, exit and sigreturn, so the next `open` gets it killed, which Sayan demonstrates in a short C program. The later seccomp-BPF mode lets you filter a much wider set of calls with richer return values. It is what Docker's default profile is built on, and you can swap in your own with `--security-opt` and a custom profile file. Mathieu adds that Flatcar ships Docker with seccomp and SELinux enabled by default.

## Hardening is also how you build the image

The closing section is the Flatcar-specific one. No package manager ships, which prevents the host drifting away from the release. Packages come from Gentoo, so features can be switched off with USE flags (their example disables regedit in Samba to cut size and attack surface). And `/usr` is mounted read-only, so the configuration you run is the configuration they shipped. In Mathieu's words: "The less you ship, the less you need to take care of."

His sign-off is the honest one: "security is an incremental process like many other things", so try, test and learn from the results.

## Who should watch

Platform and SRE people who run Kubernetes nodes and have never opened an audit rule or a seccomp profile. It is an introductory tour with short live demos, not a detailed guide to writing SELinux policy, and the Flatcar section is a vendor-neutral argument for immutable hosts rather than a sales pitch. Skip it if you already write your own seccomp profiles.

## Related Conf42 talks

- Rob Richardson on [container scanning that runs fast and stays safe](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe), also at Conf42 DevSecOps 2021: the image side of the same problem.
- Adrian Gonzalez (Microsoft) on [how to contain security in your containers](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers) at Conf42 DevSecOps 2022.

[Watch Mathieu Tortuyaux and Sayan Chowdhury's talk](https://www.conf42.com/DevSecOps_2021_Mathieu_Tortuyaux_Sayan_Chowdhury_securing_hardening_containers_hosts)

[Watch the talk on YouTube](https://youtu.be/v-RHlHe8h_8).

## Watch the talk

[Securing and hardening containers hosts](https://www.conf42.com/DevSecOps_2021_Mathieu_Tortuyaux_Sayan_Chowdhury_securing_hardening_containers_hosts) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
