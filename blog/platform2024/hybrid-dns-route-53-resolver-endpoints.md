# Hybrid DNS on AWS without running your own DNS servers

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/hybrid-dns-route-53-resolver-endpoints

In short: Atif Siddiqui (Silicon Valley Bank) at Conf42 Platform Engineering 2024 on multi-account hybrid DNS with Route 53 Resolver endpoints and RAM

"Nobody cares about DNS until it stops working," reads the abstract of Atif Siddiqui's Conf42 Platform Engineering 2024 talk, and the job of a platform engineer is to keep it that way. Atif, Senior Principal Software Engineer at Silicon Valley Bank, walks through a multi-account hybrid DNS design on AWS: Route 53 Resolver inbound and outbound endpoints in a shared network account, forwarding rules shared to spoke accounts through Resource Access Manager, and two security services that belong next to it.

It is a dense 20 minutes for people who already know VPCs; expect a reference design rather than a demo.

## What did hybrid DNS look like before Resolver?

Before Route 53 Resolver arrived in November 2018, you either bought a marketplace product or ran DNS servers on EC2 to forward corporate domains on-prem, and owned their resiliency and scaling yourself. Atif calls it a classic case of a customer doing unappreciated heavy lifting.

The building block was always there: every VPC reserves the .2 address of its primary CIDR (10.0.0.2 for 10.0.0.0/23) as the resolver, which is why it is still called the +2 resolver. Resolver endpoints extend it across the hybrid boundary.

## Inbound, outbound, and which way is which

The direction is from AWS's point of view:

- **Inbound endpoints** take queries from the on-prem network and resolve VPC resources and private hosted zone records. On-prem DNS must send recursive queries to them, not iterative ones.
- **Outbound endpoints** send queries from AWS to on-prem DNS, through forwarding rules that point at the on-prem servers (10.50.50.50 in his example) for the corporate domain.

Endpoints are ENIs, so provision them in every Availability Zone the VPC spans and give them security groups: inbound rules open on port 53 TCP and UDP for the inbound endpoint (from the on-prem range, a 10.0.0.0/8 in his example), outbound rules on 53 for the outbound one. Resolver is regional and a VPC resource, so it lives in a shared services account such as Core Network.

## How do spoke accounts share it?

Two pieces make it multi-account. Resource Access Manager shares the resolver rules with spoke VPCs across the AWS Organization. And every spoke account's private hosted zones are associated with the Core Network VPC where the endpoints live, so an on-prem lookup arriving at the inbound endpoint can resolve an EC2 record in any spoke.

He stresses what DNS doesn't do: it resolves names but VPCs stay isolated. Packets still need Transit Gateway between VPCs and a VPN or Direct Connect to on-prem.

## Two security tools to switch on

GuardDuty, which Atif clearly likes as a model of how security products should ship: one click to enable, and it analyzes VPC flow logs, CloudTrail and DNS logs for threats such as data exfiltration over DNS. And Route 53 Resolver DNS Firewall, announced in early 2021, which filters outbound DNS from VPCs against AWS managed or custom domain lists with allow, block and alert actions, optionally per record type. The slides recommend AWS Firewall Manager to roll it out across the organization.

## Route 53 Profiles

The newest piece, released in April 2024, bundles private hosted zone associations, forwarding rules and DNS Firewall rule groups into a profile you share through RAM. He says plainly that he hasn't tried it yet, but expects it to make the design simpler. "There is no escaping DNS and everyone just expects it to work," Atif Siddiqui said at Conf42 Platform Engineering 2024.

## Who should watch

Cloud network and platform engineers setting up a landing zone with an on-prem data centre still attached. Skip it if your estate is single-account and cloud-only.

## Related Conf42 talks

- Atif Siddiqui on [cloud network segmentation in pursuit of Zero Trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.
- Samuel Baruffi's [comprehensive tour of AWS networking](https://www.conf42.com/Platform_Engineering_2023_Samuel_Baruffi_aws_networking_simplified_a_comprehensive_tour_of_key_featu).
- Siri Varma Vegiraju on [a network telemetry platform for security](https://www.conf42.com/Platform_Engineering_2024_Siri_Varma_Vegiraju_network_telemetry_security), from the same event.

[Watch Atif Siddiqui's talk](https://www.conf42.com/Platform_Engineering_2024_Atif_Siddiqui_hybrid_dns_route_53)

[Watch the talk on YouTube](https://youtu.be/udSdbOzlLLM).

## Watch the talk

[Conquering Hybrid DNS with Route 53 Resolver](https://www.conf42.com/Platform_Engineering_2024_Atif_Siddiqui_hybrid_dns_route_53) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
