# Your config management runs hourly. Your drift runs continuously

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/cnquery-cnspec-graphql-security-posture

In short: Ben Rockwood (Mondoo) at Conf42 Cloud Native 2023 on cnquery and cnspec, open-source GraphQL queries and assertions across clouds, hosts and GitHub

Infrastructure as code told us a comforting story: declare the state, apply it, done. At Conf42 Cloud Native 2023, [Ben Rockwood](https://www.conf42.com/Cloud_Native_2023_Ben_Rockwood_posture_management), VP of Engineering and Operations at Mondoo, called that story a farce, because nobody applies it continuously, and pitched the missing piece: a Kubernetes-style reconciliation loop for security posture everywhere, built on two open-source Mondoo tools, cnquery and cnspec.

It's a vendor talk introducing the company's own projects, but Rockwood spends the first third on how to think about security, and that part travels well beyond Mondoo.

## Security without the scary statistics

He skips the usual ten minutes of breach numbers ("you know that the world is a scary place") and offers three short definitions instead. Security is protecting what matters, including the work you've done; security for its own sake is going in circles. Compliance "really is about doing what we say we do," Rockwood said at Conf42 Cloud Native 2023. If a written procedure is outdated or ridiculous, change the procedure, and treat the auditor as the person who points that out. Posture is situational awareness: we can't stand on a factory catwalk and watch virtual infrastructure hum, so we need tools that see inside it.

Most posture problems, he argues, are one of two things. Outdated software, because most attackers are opportunists hunting known vulnerabilities, not researchers inventing new ones. And misconfiguration, the more egregious of the two: "your biggest threat is your kids leaving the door open," he said. One of the most common ways ransomware attacks begin is an open RDP port.

## Why not just use the tools you have?

Because you have too many. Plenty of good tools scan AWS, or Terraform, or a Kubernetes cluster, or containers, and each does its slice well. Stitching them together is a job nobody has time for. Rockwood's answer is extensibility, which in his view means open source. The goal is assurance: knowing what you built is still in the state you built it, without adding a recurring "go check that thing" to your own to-do list. Configuration management runs every hour or six or 24, finds drift, puts it back, and the drift returns.

## cnquery: GraphQL for your infrastructure

cnquery is a GraphQL interface to, in his words, all the things. GraphQL's appeal over REST is that you ask for exactly the fields you want. Ask the users object for name, uid and shell and you get back a list of users with just those three fields; add a filter on name and ask for star, and you get one user with every attribute.

The demos scale up from there. In a shell over SSH, he queries listening ports not bound to localhost and returns address, port and protocol. Point cnquery at an Ansible-style inventory and the same query runs across the fleet, which beats scanning from outside: you see the ports the host actually has open. Then the same syntax against a GCP organisation lists every Cloud Run service with its annotations, and it works the same way for AWS and Azure.

## cnspec: the same queries, as assertions

cnspec, the sibling, turns queries into pass/fail checks. His best example is offboarding. Assert that a given username (his own, in the demo) does not exist on a host, because somewhere an old Ansible role or Chef cookbook still defines that departed employee, and the next run will quietly recreate the account. Were you looking for that? Another check runs against the Mondoo HQ GitHub organisation and asserts that two-factor authentication is required. Scanning GitHub settings is something he says few tools do well.

You don't have to write queries from scratch: there are ready-made query packs for cnquery and policies for cnspec on GitHub. The integration list on his slides covers AWS, GCP, Azure, Kubernetes, Docker and registries, VMware, GitHub, GitLab, Google Workspace, Microsoft 365, Okta, Slack, Linux, macOS, Arista, DNS, TLS, Terraform and Vagrant. Mondoo calls the approach extensible security posture management, XSPM: open source so anyone can extend it, cloud native, and covering the whole stack rather than one cloud or one layer. Mondoo's commercial platform adds reporting and visualisation on top.

## Who should watch

Platform and security engineers tired of running five scanners with five query languages, and SREs who already think in reconciliation loops and want one for compliance. If you want to see the tools in more depth, his colleague's security-as-code talk at the same event pairs naturally.

## Related Conf42 talks

- Christoph Hartmann, also of Mondoo, on [how to implement security as code](https://www.conf42.com/Cloud_Native_2023_Christoph_Hartmann_security_as_code) at the same event.
- Rotem Refael on [what scanning 10,000+ Kubernetes clusters revealed](https://www.conf42.com/Cloud_Native_2023_Rotem_Refael_scanning_10k_kubernetes_clusters) at Conf42 Cloud Native 2023.
- Mor Manor on [data security posture inside cloud databases](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture) at Conf42 Cloud Native 2022.

[Watch the talk on YouTube](https://youtu.be/QSGLWNBv5Rs).

## Watch the talk

[Cloud Native Posture Management for All](https://www.conf42.com/Cloud_Native_2023_Ben_Rockwood_posture_management) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
