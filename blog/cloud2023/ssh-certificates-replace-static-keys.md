# You can't tame SSH keys, so stop trying and issue certificates

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/ssh-certificates-replace-static-keys

In short: Linda Ikechukwu (Smallstep Labs) at Conf42 Cloud Native 2023 on why SSH keys don't scale and how short-lived SSH certificates fix sprawl and TOFU

Every authorized_keys file is an access list nobody audits. At Conf42 Cloud Native 2023, [Linda Ikechukwu](https://www.conf42.com/Cloud_Native_2023_Linda_Ikechukwu_introducing_ssh_certificates), Developer Advocate at Smallstep Labs, argued that SSH keys have a design flaw you can't operate your way out of, and that SSH certificates, signed by your own SSH certificate authority and short-lived by default, are the fix.

It's an explainer with a clear point of view and a vendor at the end: the last part covers Smallstep's own tools. The first two thirds stand on their own as a good primer.

## Are SSH keys really that bad?

Not on a small scale, and she says so. For ten to 20 devices or a home lab, well-managed keys are probably the simplest answer, especially now that servers can enforce hardware-bound private keys. The trouble starts at fifty, hundreds or thousands of servers and users. Do you hand out a dongle to everyone who needs a shell?

She gives three reasons keys break down in larger organisations.

**Key management is manual labour.** A developer runs ssh-keygen, sends the public key to an operator, and the operator pushes it into the authorized_keys file on every host they need. Teams paper over this with an AuthorizedKeysCommand script or Ansible runs that keep files in sync, and it's still messy. Can you list every key that opens a door in your infrastructure, and who owns it? Her slides quote NISTIR 7966: many organisations don't even know how many SSH keys they have.

**Keys never expire.** As long as the public key sits on a host, the private key works, including after its owner has left. Revoking means editing every server, and first working out which key was theirs. The slides cite an ssh.com analysis of 15,000 servers where 90% of the three million keys granting access to production were no longer used.

**Keys train people to type yes.** The first-connection warning is the client telling you it can't prove the server is yours. Nobody checks the fingerprint, the host key lands in known_hosts, and you've just done trust on first use, TOFU. "The truth is you can't tame ssh keys," Ikechukwu said at Conf42 Cloud Native 2023. "They just have a rudimentary fundamental design flaw."

## What is in an SSH certificate?

A public key plus metadata, signed by a CA. She walks through a decoded user certificate: the type (user or host), the public key, the signing CA, a key ID that shows up in SSH logs, a validity window, principals (which users or hosts it can access) and extensions such as agent and port forwarding. One detail people trip over: you can't reuse your X.509/TLS CA, because OpenSSH uses its own, simpler certificate format.

Setup means configuring sshd on each host to trust the CA's public key for user certificates, and adding the CA to each client's known_hosts for host certificates. Hosts get a certificate when deployed and renew it on a timer; users get one when they need it. Then the handshake carries on like public key auth.

## What do you actually get?

Three things, in her order. TOFU goes away, because both sides verify each other against the CA. Static keys in authorized_keys go away, and since the certificate says who it belongs to, logs and audits get useful. And certificates expire: set them to 16 hours, or shorter for sensitive hosts, and a stolen credential dies on its own schedule rather than yours.

## Tooling, open source and otherwise

The open-source list: ssh-keygen itself, Netflix BLESS (a CA running in AWS Lambda with IAM), nsheridan/cashier, Uber's pam-ussh and Smallstep's step-ca. Her caveat is fair: the foundations exist, but dashboards, visibility and auditing are yours to build.

The pitch for Smallstep's paid product is SSO for SSH. A developer types ssh, signs in with the company identity provider, the OIDC token buys a fresh key pair and a 16-hour certificate held in memory in the SSH agent, and the day's sessions need no further login. Offboarding falls out for free: remove the user from the IdP and their SSH access ends. She also shows an Indent integration that lets approvers grant on-demand access from Slack.

## Who should watch

Anyone still distributing public keys by hand or Ansible, and anyone who has ever answered yes to that host-key prompt without reading it. Experienced PKI people can skip to the tooling list.

## Related Conf42 talks

- Allen Vailliencourt on [keys, certificates and SSH access](https://www.conf42.com/Site_Reliability_Engineering_2021_Allen_Vailliencourt_Keys_Certs_SSH_Access) at Conf42 Site Reliability Engineering 2021.
- Ravi Bellam, Chris Ashton and Rohith Gundreddy on [certificate outages in distributed systems](https://www.conf42.com/Chaos_Engineering_2023_Ravi_Bellam_Chris_Ashton__Rohith_Gundreddy_certificate_outages_resilient_dist) at Conf42 Chaos Engineering 2023.
- Atif Siddiqui on [network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.

[Watch the talk on YouTube](https://youtu.be/taqYbT7szhI).

## Watch the talk

[A better way to SSH: Introducing SSH certificates](https://www.conf42.com/Cloud_Native_2023_Linda_Ikechukwu_introducing_ssh_certificates) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
