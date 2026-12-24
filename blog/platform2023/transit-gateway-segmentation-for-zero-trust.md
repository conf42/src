# Every packet that crosses a VPC boundary gets a firewall

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/transit-gateway-segmentation-for-zero-trust

In short: Atif Siddiqui (Silicon Valley Bank) at Conf42 Platform Engineering 2023 on Transit Gateway route tables and blackhole routes for zero trust segmentation

A flat network is a gift to an attacker who gets one foothold. At Conf42 Platform Engineering 2023, Atif Siddiqui, Senior Principal Software Engineer at Silicon Valley Bank, shows how to segment an AWS estate with AWS Transit Gateway: two route tables, centralised inspection firewalls, and blackhole routes so dev cannot reach prod even by accident.

He opens with the bill. IBM's Cost of a Data Breach report put the average breach at $4.35 million, up 2.6% on the year before. The talk is a short, dense design walkthrough, and the design is the payoff.

## Is zero trust a new idea?

No. Atif traces the term to 1994, when Stephen Paul Marsh used it in his doctoral thesis on quantifying trust. John Kindervag's 2010 Forrester paper, Build Security Into Your Network's DNA, coined the zero trust model, and Atif counts NIST's Zero Trust Architecture publication in August 2020 as the real endorsement. The principles: never trust, always verify; verify explicitly; least privilege; minimise the blast radius by segmenting access. This talk is about that last one: split the network into smaller segments so lateral movement gets hard.

## How does Transit Gateway route traffic?

Transit Gateway, announced at re:Invent 2018, is a managed layer 3 router in a hub-and-spoke model. The common setup provisions it in a foundational network account and shares it to spoke accounts through Resource Access Manager. The vocabulary matters:

- **Attachment**: how a VPC (or Direct Connect gateway, VPN, peering) connects. A VPC attachment shows up as ENIs, one per availability zone you specify.
- **Route table**: every routing decision comes from one. The default table can be purged and replaced.
- **Association**: binding an attachment to a route table. One attachment, one table.
- **Propagation**: the gateway learning routes from attachments. Static routes beat propagated ones, and more specific routes win.

## What does the design look like?

The ground rules: AWS Organizations with one account per environment, so an app with dev, QA, UAT and prod has four accounts. Two Transit Gateway route tables, Spoke and Inspection. Three traffic patterns to inspect: on-prem, inline (account to account) and egress to the internet. Three sets of firewalls sit in their own VPCs in the network account.

The rule that does the work, Atif said at Conf42 Platform Engineering 2023: "The strict control that is being enforced is that all traffic crossing a VPC boundary must be inspected." That includes two VPCs in the same account; they still talk through a firewall.

The Spoke table holds the application VPC attachments, and its static routes push traffic to the right firewall by specificity: the AWS range goes to the inline firewall, the rest of the private range is treated as on-prem, and everything else is egress. The Inspection table holds the firewall attachments and routes inspected traffic to its final hop, one route per application VPC CIDR, appended as new accounts are onboarded. Each application VPC's own route table sends anything non-local to the Transit Gateway, which then owns transit routing.

He deliberately leaves out ingress from the internet and the on-prem plumbing (Direct Connect, VPN, SD-WAN with Transit Gateway Connect); each is a talk of its own.

## How do you stop dev from talking to prod?

Here the design pays off. Swap the single Spoke table for four (dev, QA, UAT and prod spokes), associate each environment's attachments with its own table, and add blackhole routes for the other environments' CIDRs. Dev can then only route to dev, and there is no network path from a dev account to anything non-dev. Want separate firewalls for production and non-production? Deploy a second set of egress, inline and on-prem firewalls in their own VPCs and add a second Inspection table. The design stretches without a rewrite.

## Who should watch

Cloud network and platform engineers building a multi-account AWS landing zone, especially in regulated industries. You should already know what a CIDR is; Atif does not stop to explain.

## Related Conf42 talks

- Atif Siddiqui returned with [Conquering Hybrid DNS with Route 53 Resolver](https://www.conf42.com/Platform_Engineering_2024_Atif_Siddiqui_hybrid_dns_route_53) at Conf42 Platform Engineering 2024.
- Samuel Baruffi's [tour of AWS networking](https://www.conf42.com/Platform_Engineering_2023_Samuel_Baruffi_aws_networking_simplified_a_comprehensive_tour_of_key_featu), from VPC basics to VPC Lattice, at the same event.
- Md Azmal on [Ambient Mesh, the sidecar-less Istio for zero trust](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust) at Conf42 Kube Native 2023.

[Watch Atif Siddiqui's talk](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust)

[Watch the talk on YouTube](https://youtu.be/V4oCsgz2BA8).

## Watch the talk

[Cloud Network Segmentation in pursuit of Zero Trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
