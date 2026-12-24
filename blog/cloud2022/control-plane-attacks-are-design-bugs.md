# Cloud breaches are not misconfigured servers, they are bad design

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/control-plane-attacks-are-design-bugs

In short: Josh Stella (Snyk) at Conf42 Cloud Native 2022 on cloud control plane compromise attacks and five fundamentals, built on policy as code, to prevent them

When a breach headline says misconfiguration, the misconfigured server is usually just the doormat. At Conf42 Cloud Native 2022, Josh Stella, Chief Architect at Snyk (and co-founder of Fugue before it joined Snyk), argues that the real damage comes from cloud control plane compromise: attackers using stolen API keys against the cloud provider's own APIs, and getting away with it because of identity and permission design.

## Why doesn't data centre security carry over?

He starts with what changed. Data centre gear was bought, racked and cabled by humans, lived three to five years, got names, and was defended mostly at the network with firewalls and intrusion detection. Cloud resources are an API call away, live for hours, minutes or seconds, never get named, and there are far more of them: Snyk manages millions of resources for its customers. They are also more varied, with a dozen managed databases at one provider alone, each reached through a control plane that has nothing to do with the TCP/IP network your old tools were watching.

Programmable infrastructure cuts both ways. Mistakes happen at the speed of electrons, but you can also test and check things with decades of software engineering practice.

## How do attackers work now?

The older pattern was targeted: pick a victim, hunt for a hole, exfiltrate slowly. His example is North Korea's hack of Sony Pictures. The common pattern now is automated: scan everything public for a known weakness, build a list, pick from the list, then smash and grab. The Capital One attacker was not after that bank in particular; she was collecting anything vulnerable.

His breakdown of the headlines:

- **Twitch**, 125 GB of data and source code, reported as server misconfiguration. He calls that nonsense: no single server should be able to download all your source code. That is an access control design mistake.
- **Capital One**, blamed on a misconfigured WAF. The WAF was the foothold; the target was S3. According to a Department of Justice filing, a running virtual machine had IAM keys with S3 list permissions.
- **Uber**, where API keys stored in GitHub repos did the work.

"You're going to have misconfigured servers. You don't have to shoot yourself in the foot with bad architecture," Josh Stella said at Conf42 Cloud Native 2022.

The path is always the same: initial penetration (an open port during a maintenance window, an application vulnerability like Log4Shell, long-lived keys in source control), then discovery and lateral movement, then data out through API calls that perimeter tools never see.

## What are the five fundamentals?

Snyk's answer, drawn from its most successful customers, puts policy as code at the centre, surrounded by four verbs:

1. **Know your environment**: every resource, its current state, and how it changed over time. S3 list permissions are fine for a human at the console and dangerous on an internet-facing VM; only the combination makes it a risk.
2. **Prevent error**: check Terraform and CloudFormation with policy as code before deploy, inside the CI/CD pipeline.
3. **Empower developers**: one customer has over 2,000 application developers and a cloud security and platform team of about three people. The only way that scales is guidance delivered by the tooling, in the editor and the pipeline, not in emails.
4. **Measure what matters**: risk differs by data set; a small table can have a huge blast radius. Track fixes quantifiably.

Why code and not spreadsheets of rules? "If you're not doing policy as code, the hackers are faster than you because they're doing exploitation as code," he said. Any human in the loop makes you slower than the attacker.

## Who should watch

Cloud security and platform teams who keep getting asked to fix misconfigurations one ticket at a time, and developers who own their Terraform. It is a methodology talk, no demo; the product mentions are light.

## Related Conf42 talks

- Josh Stella's earlier talk on [cloud security and Open Policy Agent](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_cloud_security__open_policy_agent_opa) at Conf42 Open Source Showcase 2020.
- Ashish Rajan on [cloud security assessments](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021) at Conf42 Cloud Native 2021.
- David Melamed on [Open Policy Agent as a control engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine), from the same event.

[Watch Josh Stella's talk](https://www.conf42.com/Cloud_Native_2022_Josh_Stella_cloud_control_plane_compromise_attacks)

[Watch the talk on YouTube](https://youtu.be/HGu1yykzGsg).

## Watch the talk

[Understanding Cloud Control Plane Compromise Attacks](https://www.conf42.com/Cloud_Native_2022_Josh_Stella_cloud_control_plane_compromise_attacks) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
