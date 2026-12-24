# Your one-off chaos experiment expired when the other team deployed

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/automate-chaos-experiments-schedule-events-pipelines

In short: Gunnar Grosch (AWS) at Conf42 Site Reliability Engineering 2021 on automating chaos experiments by schedule, by event and in the delivery pipeline

A chaos experiment you ran last month proved something about a system that no longer exists. At Conf42 Site Reliability Engineering 2021, Gunnar Grosch, Senior Developer Advocate at AWS, makes the case for automating chaos experiments and shows three ways to do it with AWS Fault Injection Simulator (FIS): on a schedule, on an event, and as a stage in the delivery pipeline. The safety net that makes all three possible is the stop condition.

## Why aren't one-off experiments and game days enough?

Gunnar starts from the two use cases he sees most: one-off experiments (built from a past outage, a new feature or the services that hurt customers most when they fail) and periodic game days that rehearse a launch or a traffic spike. They get you far, he says, and for many teams they are enough.

Then he builds an ecommerce example to show where they run out. The product service is well architected: instances in Auto Scaling groups across Availability Zones, Amazon Aurora with replicas. Add CI/CD and the team deploys daily, several times a day, sometimes hourly. Add cart, order, user, search and recommendation services, each with its own codebase and team, all depending on each other. His learnings from that picture:

- Frequent deployments are hard to cover manually.
- Covering an extensive set of experiments is time-consuming.
- Unknown parts of the system might change, because other teams ship too.
- Systems are getting too complex for anyone to hold a mental model of them, let alone keep the docs current.

He also ties automation back to the science: repeating an experiment is how you tell a fluke from the normal case.

## Three ways to automate an experiment

**Recurring scheduled experiments.** A small serverless app: an Amazon EventBridge (CloudWatch Events) schedule rule, cron syntax, triggers an AWS Lambda function that starts a FIS experiment template. The demo template stresses CPU and memory on the product service instances once a day. Whatever your teammates and third parties changed since yesterday, the experiment checks again.

**Event-triggered experiments.** The same Lambda, wired to an event pattern instead of a clock. In the demo, an EC2 Auto Scaling launch event fires the experiment: he bumps an Auto Scaling group's desired capacity from two to three, EventBridge catches it, and FIS starts stressing instances. The pattern can be any AWS service event or a custom one, including business events such as items added to a cart. It answers the awkward what-if-this-while-that-happens questions, even when the trigger lives in a different part of the system.

**Continuous delivery experiments.** The one he gets most questions about. A pipeline that deploys to staging and production gets an experiment stage after staging, implemented as an AWS Step Functions state machine that starts the FIS experiment and watches it. He edits code straight in GitHub, as one does for a demo, and the commit goes through, the experiment passes, production deploys. On the second run he flips the stop-condition alarm with the AWS CLI; FIS halts the experiment, the stage fails, and the change never reaches production.

## Stop conditions are what make automation safe

Nobody watches an automated experiment, so it needs an alarm that stops it. What the alarm watches is, in his words, "the traditional it depends answer": fewer users adding items to the cart, or a technical signal such as CPU above a threshold. In the pipeline demo, the stop condition doubles as a deployment gate.

## Keep the manual experiments

Gunnar is clear that automation adds to the practice rather than replacing it. One-off experiments and game days remain the core, the main source of learning and of confidence. The path he suggests: design an experiment by hand, run it, then promote it to run every day, every hour or on every deploy. His takeaways: automation covers a larger set of experiments, it verifies assumptions over time, and safeguards and stop conditions are key to doing it safely.

## Who should watch

Teams that already run chaos experiments on AWS and want them to keep up with their deploy rate. The demos are AWS-specific, but the schedule, event and pipeline patterns translate to any fault-injection tool or homegrown scripts, as he points out.

## Related Conf42 talks

- Uma Mukkara on [continuous SLO validation using chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2021_Uma_Mukkara_continuous_SLO_validation_using_chaos_engineering), from the same event.
- Gunnar Grosch on [chaos for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).
- Adrian Hornsby on [getting out of the starting blocks with chaos engineering](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks).

[Watch Gunnar Grosch's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Gunnar_Grosch_resiliency_performance_automated_chaos_engineering)

[Watch the talk on YouTube](https://youtu.be/7Q8P8FABF_k).

## Watch the talk

[Improve Resilience with automated chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2021_Gunnar_Grosch_resiliency_performance_automated_chaos_engineering) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
