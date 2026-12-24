# Static stability means the capacity is already there when a zone dies

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/static-stability-overprovision-before-failure

In short: Eduardo Janicas (AWS) at Conf42 Cloud Native 2021 on static stability, why EC2 avoids control plane dependencies in recovery, and zonal services

If your plan for losing an availability zone is to autoscale in the other two, your recovery depends on the most complicated part of the cloud working perfectly during an outage. At Conf42 Cloud Native 2021, [Eduardo Janicas](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability), Solutions Architect at AWS, explained static stability, the pattern AWS uses to avoid exactly that, and how Amazon EC2 itself is built around it.

The lesson he opens with is short. Eduardo Janicas said at Conf42 Cloud Native 2021 that one lesson AWS has learned is to "be ready for impairments before they happen."

## Control plane versus data plane

The whole talk rests on a split borrowed from networking. The control plane makes changes: for EC2, launching an instance means finding a physical server that respects placement groups and tenancy, allocating a network interface from the subnet, preparing an EBS volume, generating IAM role credentials, installing security groups and propagating all of it. The data plane is the daily business of resources that already exist: routing packets by VPC route tables, reading and writing EBS volumes.

The data plane is far simpler, runs at orders of magnitude higher volume, and matters more to customers. A running instance staying up is worth more to most people than the ability to launch a new one. The control plane has more moving parts, so it is statistically more likely to be impaired. Hence the rule: separate the two, and let the data plane keep its last known state and keep working when the control plane cannot reach it.

## Why is autoscaling into the surviving zones the weaker plan?

Not because you won't be able to launch instances, he says, but because recovery now takes an immediate dependency on the EC2 control plane plus everything your app needs to become useful: downloading config, registering with service discovery, fetching credentials. All of that has to work while something is already broken.

The statically stable version provisions ahead. Stateless fleets behind a load balancer run across three or more zones, overprovisioned so the remaining zones carry the load. As he put it, "when you use three availability zones, we over provision by 50%," which means each zone runs at only 66% of the level it was load tested for. When a zone fails, instances there fail health checks, the load balancer shifts traffic, and nobody does anything. Elastic Load Balancing itself is built this way, and the same pattern works for workers pulling from an SQS queue.

Stateful services get active-standby: Amazon RDS keeps a standby in a different zone and repoints DNS on failover, and leader-based clusters elect a new leader from a standby that is already running instead of launching a replacement just in time.

## The arithmetic behind zonal services

The best part is a probability argument. Take a regional service that calls another regional service, both spread over three zones, with one zone suffering a grey failure the load balancer cannot see. The request avoids the bad zone with probability 2/3 at each hop, so 4/9 over two hops: in his words, "the request has worse than even odds of steering clear of the event." With N regional services in the path it is (2/3) to the power of N.

If the downstream service is zonal, so each caller talks to the endpoint in its own zone, the odds stay at 2/3 however long the chain. That is why the EC2 NAT gateway is a zonal resource that customers create per zone rather than a regional, VPC-wide gateway: an impairment in one zone should stay in that zone.

EC2 applies the same independence to deployments. Software for servers, edge devices, DNS resolvers and the launch path follows a zonal deployment calendar, so two zones in a region get a given change on different days, after the usual one-box-then-more rollout. A bad deploy hits one zone and gets rolled back there.

## Which pattern should you pick?

Regional calling regional is the simpler default and the right choice for most external and internal services. AWS uses it for higher-level services such as Amazon API Gateway. Regional calling zonal, or zonal calling zonal, is for data path infrastructure, and it has a side benefit he mentions in passing: keeping traffic inside a zone has favourable network cost characteristics on AWS.

## Who should watch

Architects running multi-AZ workloads who have never written down what happens in the first ten minutes of a zone failure. It is a lecture, not a demo, and he points to the Amazon Builders' Library for more on the same ideas.

## Related Conf42 talks

- Andrew Robinson on [health checks, fail open and dependency management](https://www.conf42.com/Cloud_Native_2021_Andrew_Robinson_improving_reliability_health_check_dependency_management), at the same event.
- Jorge Fonseca on [global active-active serverless](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless), going one level up to multiple regions.
- Christian Elsen and Lerna Ekmekcioglu on [reliable multi-region architectures](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch) at Conf42 SRE 2022.

[Watch Eduardo Janicas's talk](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability)

[Watch the talk on YouTube](https://youtu.be/dlIYKB8GUuA).

## Watch the talk

[Static stability using availability zones](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
