# Eight workers, 28 shuffle shards and one unlucky customer

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/shuffle-sharding-shrinks-blast-radius

In short: Andrew Robinson (AWS) at Conf42 Site Reliability Engineering 2021 on shuffle sharding, which shrinks a poison request's blast radius to one customer

One bad request should cost you one customer, not the whole fleet. At Conf42 Site Reliability Engineering 2021, [Andrew Robinson](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Robinson_fault_isolation_shuffle_sharding), Principal Solutions Architect on the AWS Well-Architected team, shows how plain sharding cuts the blast radius of a poison request from 100% of customers to 25%, and how shuffle sharding takes the same eight servers and cuts it much further.

It is a short, focused explainer: one worked example, the arithmetic behind it, and pointers to the code and labs where you can try it. No product pitch beyond the AWS resources he names.

## Why does a fleet without sharding fail all at once?

Robinson opens with the Werner Vogels line he likes to quote: "we need to build systems that embrace failure as a natural occurrence". Then he sets up the usual horizontally scalable service: eight worker nodes behind a load balancer, any worker can serve any request.

That design handles a dead node well. Lose one and the other seven absorb the work with only a little slack capacity. It handles a bad customer terribly. A poisonous request, a flood from a single user or a denial of service that crashes one worker will crash the next one it lands on, and the next. In his words, "the failure is everything and everyone, the whole service goes down and every customer using it is impacted."

## What does plain sharding buy you?

Split the eight workers into four shards of two (his example colours them orange, blue, green and red) and pin each customer to one shard. Now the poison request only takes out its own shard. Robinson said at Conf42 Site Reliability Engineering 2021: "So we've been able to reduce the impact of the failure here from 100% to just 25%."

The bill comes in capacity. Each shard is only two nodes, so a single node failure costs that shard half its capacity. You need more pre-provisioned headroom per shard, or faster scaling, to cover it. As the customer count grows you add shards, and the impact scales roughly with customers divided by shards.

## How does shuffle sharding beat that?

Same eight workers, eight customers, A to H. This time every customer gets a virtual shard of two workers, and the pairs overlap differently. Customer A shares one worker with B and another with F. B shares one with A and another with G.

When A sends the poison pill, A's two workers go down. B and F each lose one of their workers but still have the other, so they keep running at reduced capacity. Everyone else doesn't notice. Customer A is still in trouble, but customer A caused it.

The arithmetic is where it gets fun. Eight workers give 28 unique pairs, so 28 possible shuffle shards, and a failure that follows one customer's combination hits a far smaller slice of the fleet. Robinson puts it at "seven times better than what that regular sharding would offer you", with the same hardware. Add workers and customers and the number of combinations grows much faster than the fleet, so the impact keeps falling. Combinatorics, for once, on the side of the on-call engineer.

## Can you try it without building it yourself?

Robinson points to Route 53 Infima, an open source library from AWS Labs for the AWS Java SDK. It applies shuffle sharding to compartmentalise your endpoints and bakes in the decision tree for removing failed ones, so Route 53 can stop sending traffic to a poisoned endpoint quickly. It is Maven-based and, by his account, takes minutes to get running.

He also notes the idea isn't tied to Route 53: other DNS services or your own load balancer can distribute requests and drop failed endpoints the same way. For more depth he recommends the Amazon Builders' Library article on workload isolation using shuffle sharding, and the AWS Well-Architected Labs reliability pillar, which has a hands-on fault isolation with shuffle sharding lab built on AWS load balancers.

## Who should watch?

Anyone running a multi-tenant service where one noisy or malicious tenant can take everyone down, and anyone who has nodded along to blast radius talk without doing the maths. It is a concise introduction, so if you already run cell-based architectures you will know the idea; the eight-worker example is still a good one to borrow for explaining it to your team.

## Related Conf42 talks

- Rahul Singh Thakur on [multi-zone sharding for 99.99% uptime](https://www.conf42.com/Kube_Native_2025_Rahul_Singh_Thakur_sharding_uptime_architecture) at Conf42 Kube Native 2025.
- Josh Stella on [minimizing the blast radius of a cloud breach](https://www.conf42.com/DevSecOps_2021_Josh_Stella_Minimizing_the_Blast_Radius_of_a_Cloud_Breach) at Conf42 DevSecOps 2021.
- Trista Pan on [automatically sharding and scaling out databases on Kubernetes](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes) at Conf42 Cloud Native 2023.

[Watch the talk on YouTube](https://youtu.be/Ag0Yn7CzYSY).

## Watch the talk

[Fault isolation using shuffle sharding](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Robinson_fault_isolation_shuffle_sharding) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
