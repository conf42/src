# Endpoint detections as pull requests, with osquery and Fleet

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/osquery-fleet-detections-as-code

In short: Zach Wasserman (Fleet Device Management) at Conf42 DevSecOps 2023 on querying endpoints with SQL via osquery and shipping detections through GitOps

DevSecOps usually means pushing security onto developers; Zach Wasserman runs it the other way and brings developer habits to the security team. At Conf42 DevSecOps 2023, [Zach Wasserman](https://www.conf42.com/DevSecOps_2023_Zach_Wasserman_securing_endpoint_open_software), CTO and co-founder of Fleet Device Management and co-creator of osquery, shows how to query laptops, servers and containers with SQL, and how to ship a new detection as a reviewed pull request that CI applies on merge.

## What counts as an endpoint?

Broadly, any computing device: macOS, Windows and Linux laptops and desktops, Chromebooks, but also servers, containers, factory control planes and Raspberry Pi class IoT devices. The same tooling can reach all of them.

## Why SQL for endpoints?

osquery is the agent. It runs on macOS, Linux and Windows, is MIT licensed, and was built for performance and reliability so it can sit on production servers as well as corporate laptops. Its trick is presenting wildly different sources as tables. `SELECT * FROM users;` returns user accounts on all three operating systems. Behind the same interface are flat files (/etc/hosts, crontab, SSH known_hosts), SQLite stores such as macOS Gatekeeper's configuration, system APIs (Apple System Log, Keychain), application APIs (Docker, Carbon Black), event streams (FSEvents, Linux BPF and audit, Windows events) for file integrity monitoring, file hashes and permissions, and plists.

The payoff is joins. His example joins `processes` and `process_open_sockets` on PID and filters for `sshd` listening on anything other than port 22: an SSH daemon on a nonstandard port, in five lines. The point he makes is that non-developers can ask questions like this without writing code.

## Fleet: osquery at scale, all of it via API

Fleet coordinates the agents across thousands to hundreds of thousands of machines. It runs live queries, inventories software and flags vulnerable versions (his screenshot shows Chrome installs with CVEs), tracks compliance with organisational policies, triggers automations, and ships scheduled query results as JSON logs to S3, Elastic, Splunk or Snowflake. An open source Chrome extension mimics osquery for ChromeOS. Fleet is open core, and "Everything that I'll talk about in this talk today is available on the fully open source MIT license portion of fleet," Wasserman said at Conf42 DevSecOps 2023.

## The demo: a detection goes through code review

This is the section worth the video. A pull request adds a YAML file defining the nonstandard-SSH query, a ten-second interval and logging turned on. Alongside it is an alert definition for Matano, which fires whenever that query returns rows. A teammate reviews it, checking it will produce few false positives and few false negatives; the repo only allows approved PRs to merge. On merge, a GitHub Actions job installs the tools and applies the configuration to both Fleet and Matano.

You get the audit trail for free: who changed the detection, why, and who approved it. "It's the CI actions that enable this Gitops workflow that I think are the really powerful thing here."

## How hard is it to deploy?

Not very. Fleet needs MySQL, Redis and a Linux server binary, with Terraform provided for AWS (a SaaS version exists, but the talk sticks to open source). Whether to expose it to the internet depends on whether laptops off the VPN need to check in. The fleetctl CLI builds osquery packages as .msi, .pkg, .deb and .rpm, which you push with your usual tools, Chef for servers and MDM for workstations, or bake into VM and container images so new instances enroll themselves.

## Who should watch

Security engineers who still manage detections by clicking around a console, and platform teams curious what endpoint visibility looks like with open source tools. It is a compact introduction from the person who co-created osquery, so the SQL examples alone are worth the time.

## Related Conf42 talks

- Christopher Van Der Made on [automating threat hunting workflows](https://www.conf42.com/DevSecOps_2021_Christopher_Van_Der_Made_automate_threat_hunting_workflows) at Conf42 DevSecOps 2021.
- Fulvio Colombrino on [TTP-based threat hunting](https://www.conf42.com/DevSecOps_2023_Fulvio_Colombrino_detect_known_unknowns) at the same event.
- Brian Contos on [asset intelligence and hacking demos](https://www.conf42.com/DevSecOps_2023_Brian_Contos_hacking_demos_secrets_asset_intelligence).

[Watch the talk on YouTube](https://youtu.be/3RzT-Yk8Hzg).

## Watch the talk

[Securing the endpoint with open software](https://www.conf42.com/DevSecOps_2023_Zach_Wasserman_securing_endpoint_open_software) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
