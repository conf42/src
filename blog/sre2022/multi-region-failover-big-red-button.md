# Fail over on the data plane and keep a big red button

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/multi-region-failover-big-red-button

In short: Christian Elsen and Lerna Ekmekcioglu (AWS) at Conf42 Site Reliability Engineering 2022 on fast multi-region routing and failover with no control plane dependency

A multi-region architecture only helps if users reach the nearest region quickly and you can move them off a broken one while half of the cloud's APIs are struggling. At Conf42 Site Reliability Engineering 2022, AWS solutions architects Christian Elsen (Principal, networking specialist) and Lerna Ekmekcioglu (Senior) showed how to do both with AWS Global Accelerator and Amazon Route 53 Application Recovery Controller. Their summary: minimise hops before the AWS backbone, remove control plane dependencies from disaster recovery, and build a big red button for manual failover.

It is an AWS talk about AWS services, with three recorded demos. The control plane versus data plane idea travels well beyond AWS.

## Why not just let users cross the public internet?

Every hop between a user and your endpoint adds latency. Global Accelerator hands you two static anycast IP addresses, announced from AWS edge locations at the same time, so a user in Jakarta enters the AWS network at the Jakarta edge and rides the backbone the rest of the way. The talk puts the network at 96 points of presence in 84 cities across 46 countries. The headline figure: about 60% faster p50 download time for a 100 KB object, from third-party real-user measurements. The accelerator sits in front of ALBs, NLBs, EC2 instances or Elastic IPs.

## Blue/green across two regions with traffic dials

Global Accelerator has two controls. A traffic dial per endpoint group (a region) runs from 0% to 100%, default 100%, and applies only to traffic already headed to that group by proximity and health. Endpoint weights inside a group run from 0 to 255 (default 128), so traffic splits by each endpoint's share of the total.

That makes a multi-region blue/green deployment simple. Both regions serve live traffic at version 1. Dial us-west-2 to 0%: Japanese users still enter at Tokyo or Osaka but get routed to us-east-1, and you upgrade us-west-2 to version 2. Then do the same for us-east-1, then dial it back to 100%. Nobody's connection changes entry point, only where the backbone takes it. The demo shows a CloudWatch dashboard moving from a 50/50 split to 100% on one side and back over two to three minutes per shift. One gotcha from the demo: the dials act on traffic already directed to the group, so a 50/50 split means setting both regions to 50% explicitly.

## What should a failover depend on?

Here the talk gets more interesting. Every AWS service has a control plane (create, modify, delete: launching an EC2 instance, changing a security group) and a data plane (keep running what exists: reading an EBS volume, routing packets by existing VPC routes). The analogy is a flight: takeoff and landing need the control tower, but a plane in the air has its fuel and instruments and keeps flying if the tower goes quiet. Data planes are built for availability, control planes favour consistency, so recovery should lean on the data plane.

Route 53 Application Recovery Controller applies that. It has readiness checks (configuration drift, capacity, routing policies across replicas, or cells), routing controls (on/off switches for manual failover of a whole stack), and safety rules, such as refusing to switch every routing control off at once and stop all traffic. Each routing control maps to a Route 53 health check, and health checks live on the Route 53 data plane with a 100% uptime SLA. So even when you cannot edit the public hosted zone, flipping a routing control forces the health check unhealthy and the failover DNS record answers with the standby region. The controller itself runs as a cluster with endpoints in five AWS regions; one reachable endpoint is enough to change state.

"We can imagine each of these routing controls to be like a circuit breaker," Christian Elsen said at Conf42 Site Reliability Engineering 2022, in a demo that fails a tic-tac-toe game over from us-east-1 to us-west-2 with one switch.

## Why a manual button?

The talk makes the case that a regional failover is often a conscious human choice, based on application metrics or a gray failure that automation cannot judge well. Routing controls also cover maintenance traffic shifts and the case where your monitoring is what failed. The target audience they name, regulated industries such as payments and trading, is exactly where a reliable manual lever matters.

## Who should watch

Cloud and SRE teams running, or about to run, active/active or active/standby on AWS. If you are not on AWS, the control plane versus data plane section is still worth twenty minutes of your DR planning.

## Related Conf42 talks

- Ana Van Straaten on [going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region) at Conf42 Cloud Native 2022.
- Lerna Ekmekcioglu and Jack Iu on [multi-region deployments with Terraform](https://www.conf42.com/Chaos_Engineering_2022_Lerna_Ekmekcioglu_Jack_Iu_multi_region_terraform_deployments_with_terraform_b).
- Kyle Shelton on [disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness).

[Watch Christian Elsen and Lerna Ekmekcioglu's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch)

[Watch the talk on YouTube](https://youtu.be/EyHejt7WUTI).

## Watch the talk

[Optimize end user connectivity for multi-region architectures](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
