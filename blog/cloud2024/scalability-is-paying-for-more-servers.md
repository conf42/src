# Scalability is the art of spending money on purpose

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/scalability-is-paying-for-more-servers

In short: Gaurav Raje (MoneyLion) at Conf42 Cloud Native 2024 on scalability vs efficiency on AWS and picking fixed, auto scaling or serverless by demand shape

Scalability and efficiency both get you more requests per second, and teams mix them up all the time. At Conf42 Cloud Native 2024, Gaurav Raje, Engineering Manager at MoneyLion and author of the O'Reilly book Security and Microservice Architecture on AWS, draws the line cleanly: efficiency gets more out of the resources you have, scalability means adding resources, and on AWS the real question is which kind of scaling your demand curve deserves.

He labels it a beginner talk, and it is: a well-organised tour for engineers who are about to make their first architecture trade-offs on AWS, built around one running example, an e-commerce site that sells sunglasses.

## You can't have all six

He judges every system on six dimensions: efficiency, scalability, availability, security, cost and simplicity. His rule of thumb is that you get at most four, often three, and sometimes one or two. Choosing which to give up is, by his definition, the architect's job.

The AWS shared responsibility model is the main lever. He uses Albert Barron's pizza-as-a-service analogy: cook at home and you control the gluten-free base and the buffalo mozzarella but also wash the dishes; eat out and you control nothing but worry about nothing; takeout sits in between. Managed and serverless services sit on the same spectrum, trading flexibility for responsibility.

## Is it scalability or efficiency?

When the e-commerce site has its overnight success and RAM is through the roof, you can add memory or servers (scalability), or make the code handle more with the same hardware, for example by adding caching (efficiency). You want efficiency first, but it hits diminishing returns, and the last thing a growing business wants is to turn away customers when the extra resources were one API call away.

Scaling has a price beyond the bill. The first casualty is simplicity: you scaled, and now you have a Frankenstein application with cables going everywhere that somebody has to tame.

## Vertical first, horizontal when it runs out

Vertical scaling means a bigger box: more RAM, CPU or throughput, a switch to a memory or compute optimised instance at a similar cost, or moving a database off a shared cluster onto dedicated hardware. No code changes, and in the cloud it takes minutes. But instance sizes have ceilings and the returns flatten fast.

A small pricing aside is the most useful minute of the talk. Walking through on-demand prices for the t4g family, he shows that each tier step tracks the extra gigabytes of memory, while the jump from two to four vCPUs between t4g.large and t4g.xlarge does not appear to cost anything extra. Memory is what AWS charges for, so memory is what to optimise when projecting costs.

Horizontal scaling needs an application built for it. "A fun joke one of my old boss used to tell me was nine couples can't have one baby in one month," Gaurav Raje said at Conf42 Cloud Native 2024. Adding a server only helps if the work can actually be split.

## Fixed capacity, auto scaling or serverless?

Over-provisioning wastes money on day one and still runs out on day one hundred. Auto scaling teaches AWS when to add a server, say at 90% average CPU or 85% RAM, but it is still stepwise, it can lag or overshoot, and the logic itself adds complexity. Serverless (Lambda, Aurora Serverless, DynamoDB) hands scaling to Amazon, within limits, as long as your workload fits its shape.

His closing case study puts Aurora's three modes against three demand curves:

- **Flat, sustained demand**: a fixed-capacity cluster. Cheapest and simplest; serverless would mean paying a premium for scaling you never use.
- **Steady with a predictable lunchtime spike**: time-based auto scaling, up at 11:00 and down at 13:30, rather than paying the serverless premium all day.
- **Bursty and unpredictable**: serverless, so you don't build and maintain complicated scaling logic yourself.

Same database, three right answers. That is the talk's real lesson.

## Who should watch

Developers and new architects on AWS who want a clear vocabulary for scaling conversations, and anyone who has to explain to finance why the serverless option is not always the cheap one. Seasoned AWS architects will find little new.

## Related Conf42 talks

- Rob Richardson on [horizontal autoscaling](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.
- Raja Ganesan on [cluster autoscaling with Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter).
- Durgaprasad Budhwani on [serverless, cost-effective apps with gqlgen and AWS Lambda](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda).

[Watch Gaurav Raje's talk](https://www.conf42.com/Cloud_Native_2024_Gaurav_Raje_scalability_cloud_native)

[Watch the talk on YouTube](https://youtu.be/Bd9M3CkJbVU).

## Watch the talk

[Scalability and Cloud Native Architecture on AWS](https://www.conf42.com/Cloud_Native_2024_Gaurav_Raje_scalability_cloud_native) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
