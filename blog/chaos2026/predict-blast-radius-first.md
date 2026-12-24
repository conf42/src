# Predict the blast radius first, then spend your one experiment

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/predict-blast-radius-first

In short: Kevin Brown (Cloud World Model) at Conf42 Chaos Engineering 2026 on simulating a change first, then testing the prediction on DigitalOcean.

Chaos experiments cost engineering time, cloud spend and pager load, so the teams that would learn the most tend to run them least. At Conf42 Chaos Engineering 2026, Kevin Brown, founder of Cloud World Model, proposed a cheaper first move: simulate the change, write the prediction down, and only then spend money on a real test of whatever the simulation couldn't settle.

Heads-up on scope: this is the speaker's own product, a simulation ("world model") of cloud infrastructure, and the talk is one worked example rather than a survey of tools.

## The example: one droplet becomes two

The pull request is deliberately simple: a DigitalOcean droplet count goes from one VM to two. The question is what happens when one of the two disappears in an outage.

Baseline, modelled at 50 requests per second: no errors in either case, p99 latency around 284 ms with one droplet and 214 ms with two, and a cost difference of roughly a penny an hour. Kevin is explicit that this is an estimate and a prediction, not a real bill.

## What did the model predict, and what happened?

The simulated test powers one of two droplets off at 50 requests per second. The model predicted about 50% errors for 45 to 55 seconds while the load balancer worked out that a node was gone, then zero errors, and a rejoin 20 to 30 seconds after the node started serving again. He froze that prediction before touching the cloud ("you want to make it frozen"), then ran the same test on real DigitalOcean.

- **Errors during detection:** predicted about 50% for 45-55 seconds; measured about 48.8% for about 47 seconds, inside the predicted range.
- **Rejoin time:** predicted 20-30 seconds; measured about 53 seconds, longer because a real node has to boot, which the simulation skipped.
- **p99 latency:** the real run came in noticeably lower than the 214 ms predicted.

So the error behaviour was close, the load balancer behaved a bit differently, and the miss on rejoin time is the sort of thing a real experiment is for.

## What is the simulation actually good for?

Kevin does not claim the model proves a change safe. His words: the Cloud World Model "didn't necessarily prove that the change was safe to make". What it does is narrow the space. Two servers, three, five, twenty: running those permutations in a simulator is cheap, and running them all in a real cloud is not. Pick the one worth real money, then compare prediction against reality and decide whether to merge, simulate more, or approve.

His closing ask is to try the Cloud World Model GitHub app on a pull request and tell him what it gets wrong; there's also an MCP server and APIs for use from AI tools.

## Who should watch

Teams who like chaos engineering in principle and can't afford enough experiments in practice, and anyone curious about predicting first and testing second as a workflow for infrastructure pull requests. It's short, and the honest comparison between predicted and measured numbers is the best part. Treat the prediction accuracy as one example, not a benchmark.

Related talks from the same event: [Chaos Engineering for Multi-Region Kafka](https://www.conf42.com/Chaos_Engineering_2026_Harini_Rajendran_kafka_region_chaos) by Harini Rajendran (Citadel), and Uma Mukkara's [The Agent Ships Faster Than You Can Review](https://www.conf42.com/Chaos_Engineering_2026_Uma_Mukkara_chaos_shipping_agents) (Harness), which also argues for predicting risk before proving it.

[Watch Kevin Brown's talk](https://www.conf42.com/Chaos_Engineering_2026_Kevin_Brown_blast_radius_experiment) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/u_6s67Dt1Gg).

## Watch the talk

[Predicting the Blast Radius, Then Spending Your One Experiment](https://www.conf42.com/Chaos_Engineering_2026_Kevin_Brown_blast_radius_experiment) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
