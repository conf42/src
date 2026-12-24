# Amazon SES won't tell you who bounced unless you wire it up

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/ses-bounce-alarms-with-cdk

In short: Marcos Henrique (Welbe Care) at Conf42 Cloud Native 2024 on tracking Amazon SES bounces, complaints and opens with CDK, CloudWatch and SNS alarms

Amazon SES will happily send your email and say very little about what happened next. At Conf42 Cloud Native 2024, Marcos Henrique, Senior Cloud Engineer at Welbe Care, shows how to fix that with a small AWS CDK stack in TypeScript: a configuration set that publishes sending events to SNS and CloudWatch, plus alarms that page a human when bounces or rejects cross a threshold.

It was his debut talk, and it's a compact one: a quick tour of how SES works, the metrics worth caring about, then the code.

## Why does SES need extra observability?

He names two common problems. The first is deliverability: getting into the inbox rather than the spam folder depends on sender reputation, so you need to watch the numbers that drive it. The second is the lack of monitoring and reporting out of the box. The story behind the talk: his team needed to know how many people had received an email about safety regulations, didn't have the visibility, and had to build it.

He opens with Charity Majors' line that observability is about being able to ask any question of your systems at any time, and closes on the same note. Marcos Henrique said at Conf42 Cloud Native 2024: "We need to know the whys of our system."

## Which SES metrics matter?

The two SES building blocks are verified identities (a domain, subdomain or address that proves you're allowed to send) and configuration sets, the rules applied to those identities, which is where tracking lives. The metrics he walks through:

- **Delivery rate and delay**: did it arrive, and how late.
- **Open rate and click-through rate**: whether anyone cared. His sample dashboard showed healthy delivery peaks but few opens, a hint that the emails' calls to action needed work.
- **Bounce rate**, split into hard bounces (the address doesn't exist) and soft bounces (full mailbox, temporary trouble).
- **Complaint rate**: recipients marking you as spam, which hurts reputation fast.
- **Rendering failure**: a template sent without one of its parameters.

## What does the CDK stack do?

The hands-on part is a single stack class. Step by step:

1. **Create a configuration set** with sending enabled and reputation metrics turned on.
2. **Add an SNS event destination**, so every send, reject and bounce lands on a topic. That's the upstream feed: hang a Lambda off it, ship it to Datadog, or write it to CloudWatch Logs.
3. **Add a CloudWatch event destination** with dimensions, so the metrics can be sliced by sending rate, bounce rate and the rest.
4. **Create alarms** from a map of event types to thresholds. Each alarm sets the metric namespace and name, the statistic (sum, average, min, max, p99), evaluation periods, comparison operator, and how to treat missing data, so silence doesn't wake anyone up.
5. **Send alarms to a separate SNS topic**, the one that notifies people. In his example it's imported from a core infrastructure project and routed to Slack, and a single reject is enough to raise an alarm.

The split between the two topics is the useful design detail: one feeds machines downstream, the other wakes up the DevOps person. Mixing them is how you end up paging someone for every delivered newsletter.

## Who should watch

Anyone sending transactional or campaign email through SES who has been asked whether people got the email and had no answer. CDK beginners also get a readable example of a stack that does one real job. If you already pipe SES events into your observability stack, you can skip it.

## Related Conf42 talks

- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.
- Roy Tal on [infrastructure as code with CDK](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac).
- Yan Cui on [patterns for efficient serverless development](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless), at the same event.

[Watch Marcos Henrique's talk](https://www.conf42.com/Cloud_Native_2024_Marcos_Henrique_unseen_tracking_cdk)

[Watch the talk on YouTube](https://youtu.be/zPK5fKXzgl0).

## Watch the talk

[Discover the Unseen: Tracking SES with CDK and TypeScript](https://www.conf42.com/Cloud_Native_2024_Marcos_Henrique_unseen_tracking_cdk) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
