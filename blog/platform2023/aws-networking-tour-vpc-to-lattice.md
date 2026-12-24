# AWS networking in one sitting, from reserved IPs to VPC Lattice

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/aws-networking-tour-vpc-to-lattice

In short: Samuel Baruffi (AWS) at Conf42 Platform Engineering 2023 on the core AWS networking toolbox, from VPCs and endpoints to Transit Gateway and VPC Lattice

Every AWS subnet quietly eats five IP addresses before you deploy anything, and that is one of the gentler surprises in AWS networking. At Conf42 Platform Engineering 2023, Samuel Baruffi, Senior Solutions Architect at AWS working with global financial services customers, gives a fast tour of the core networking toolbox: VPC basics, security groups and NACLs, gateways and endpoints, Transit Gateway, hybrid connectivity, VPC Lattice and traffic visibility.

It is a survey, not an in-depth design session, and Samuel says so up front: networking fundamentals, not application architecture. As a map of which tool solves which problem, it is a very good one.

## What sits under a region?

At recording time AWS had 32 regions, 102 availability zones and more than 450 points of presence, with Israel the newest region. Each region has two independent, fully redundant transit centres connecting it to the global network; each AZ is one or more data centres with independent power, networking and connectivity.

A VPC is regional and spans the AZs you pick; subnets live in one AZ and are public or private. The primary CIDR block can't be changed, only extended with secondary blocks. In every subnet AWS reserves five addresses: the network address, the VPC router, two reserved for AWS, and the broadcast address. Public IPs come and go with instances; Elastic IPs stay with your account, which is why he recommends them. IPv6 runs dual-stack, with a /56 on the VPC and /64s on subnets.

## Security groups or NACLs?

Both, at different layers. Security groups attach to resources and are stateful: open the port you need and the return traffic is handled. By default nothing comes in and everything goes out. On opening a port to 0.0.0.0/0, Samuel said at Conf42 Platform Engineering 2023: "Unless you know what you're doing, you should always avoid to do zero zero."

The underused trick is referencing groups instead of IPs. His example: the database security group allows TCP 3306 from the web server security group, so it keeps working as instances scale or change IPs. Self-referencing rules let every member of a group (his slide uses a Hadoop cluster) talk to each other. NACLs work at the subnet level and are stateless, so you must allow the ephemeral return ports too.

## How do you leave the VPC, and how do VPCs meet?

- **Internet gateway** for public subnets; **NAT gateway** (in a public subnet, one per AZ for redundancy) gives private IPv4 subnets outbound-only access; the **egress-only internet gateway** does the same job for IPv6.
- **VPC peering** is one-to-one, non-transitive and costs only data transfer. Fine for two VPCs, painful for five, where each VPC needs four peering connections.
- **Transit Gateway** replaces the mesh with one attachment per VPC and central route tables, and peers across regions for multi-region or DR designs.
- **VPC endpoints** keep AWS API calls off the internet. Interface endpoints (PrivateLink ENIs in your subnet) cover most services but cost money; gateway endpoints only do S3 and DynamoDB and are free. Endpoint policies, in the same JSON as IAM, restrict who can use them.
- **PrivateLink** lets a SaaS provider put its app behind a Network Load Balancer and expose it into consumer VPCs privately.

For hybrid: Direct Connect is a private fibre to a Direct Connect location, private but not encrypted by default (add an IPsec VPN on top); Site-to-Site VPN runs IPsec over the internet; Client VPN gives remote developers OpenVPN-based access with split tunnelling and Active Directory or federated auth. Route 53 Resolver handles DNS inside the VPC at the VPC+2 address.

## What does VPC Lattice change?

Lattice, introduced the year before the talk, is service-to-service connectivity across accounts and VPCs without peering, Transit Gateway routes or worrying about overlapping CIDRs. It works at layer 7, so it does path-based routing (his example sends /api/parking and /api/inventory to services in different VPCs), and it applies IAM-based policies so billing can call parking but not inventory. Samuel calls it a mindset change in how you architect.

He closes with VPC Flow Logs (enable them everywhere, query them in CloudWatch or S3) and Traffic Mirroring, which copies every packet to an inspection appliance without touching production traffic.

## Who should watch

Platform engineers who inherited an AWS account and want the whole map in one sitting, and anyone who has nodded through a networking review without knowing why NACLs need ephemeral ports.

## Related Conf42 talks

- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust), a Transit Gateway design in depth, at the same event.
- Atif Siddiqui on [hybrid DNS with Route 53 Resolver](https://www.conf42.com/Platform_Engineering_2024_Atif_Siddiqui_hybrid_dns_route_53) at Conf42 Platform Engineering 2024.
- Samuel Baruffi on [a secure, scalable generative AI solution with AWS serverless and Amazon Bedrock](https://www.conf42.com/Platform_Engineering_2024_Samuel_Baruffi_aws_serverless_amazon_bedrock) at Conf42 Platform Engineering 2024.

[Watch Samuel Baruffi's talk](https://www.conf42.com/Platform_Engineering_2023_Samuel_Baruffi_aws_networking_simplified_a_comprehensive_tour_of_key_featu)

[Watch the talk on YouTube](https://youtu.be/NcFms1dpLQ8).

## Watch the talk

[AWS Networking Simplified: A Comprehensive Tour of Key Features](https://www.conf42.com/Platform_Engineering_2023_Samuel_Baruffi_aws_networking_simplified_a_comprehensive_tour_of_key_featu) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
