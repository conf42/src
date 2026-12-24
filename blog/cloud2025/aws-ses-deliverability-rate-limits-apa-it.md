# AWS SES is simple until you send 500,000 emails a day

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/aws-ses-deliverability-rate-limits-apa-it

In short: Dmytro Hlotenko of APA-IT at Conf42 Cloud Native 2025 on SES domain setup, deliverability, rate limiting with Step Functions and using SES events.

Amazon Simple Email Service sends the email. Everything else (domain alignment, reputation, throttling, knowing whether the message arrived) is on you. At Conf42 Cloud Native 2025, Dmytro Hlotenko, cloud engineer at APA-IT in Vienna and AWS Community Builder, shared what running SES for one of Austria's largest media groups taught him, at a volume of over 500,000 emails a day.

It is a long, practitioner-heavy session with real opinions, a few war stories and an architecture he built himself. If you have ever had a well-formed transactional email vanish into a spam folder, this is your talk.

## Verify the domain, and do it within 72 hours

Dmytro's setup advice is specific. Verify a domain rather than individual addresses. When you create the identity, the DKIM records you are given expire if not validated within 72 hours. Use Easy DKIM so Amazon manages and rotates the keys; at his scale, with verifications for hundreds of customers, bringing your own keys is not worth it. Set a custom MAIL FROM domain and SPF so Gmail and Microsoft 365 see aligned headers, and add DMARC, starting with a percentage of mail while you debug. Put the SES configuration on a subdomain to keep it isolated from the domain your employees send from, which many enterprise security policies require anyway.

Two smaller tips stood out. Test alignment with mail-tester.com before production. And Apple's private email relay bounces SES mail by default until you register your sending domain in the Apple developer console; if you missed it, the bounced relay addresses sit in your suppression list and need a Lambda to clean up.

Getting out of the sandbox is its own skill: explain the use case, show a sample email, include an unsubscribe link, and do not try to fool support.

## The shared pool is shared reputation

By default SES sends from shared IP pools, so you share reputation with other senders. Dmytro's rule of thumb is that below about 100,000 emails a day the shared pool is fine. Above that, dedicated IPs give you control, but you then own blocklist monitoring (SES does not do it for you) and IP warm-up, starting with a couple of thousand emails a week and climbing. For one customer he split sending across SES accounts per region, mixing shared and dedicated IPs.

## Never call SendEmail naked

The core of the talk is rate limiting. Calling the send API directly works until you grow and start hitting throttling, and then emails quietly go missing. His reading of the limit: it counts recipients per second, so with a limit of 32 you could send one email to 30 recipients and another to 2 in the same second.

He walks through three escalating patterns:

1. **Chunking in the app.** Split the limit across workers (two pods at 15 each for a limit of 30) and pace calls with a leaky bucket or Resilience4j. Fine for stable, single-recipient sending; fragile under autoscaling.
2. **SQS plus a dead-letter queue, with Lambda sending.** Sending moves out of every application into one cloud-level service, with retries for free.
3. **A Step Functions "heartbeat".** EventBridge triggers a state machine every second, which reads the queued recipients and adjusts Lambda concurrency so each second fills the send rate without exceeding it. A broadcast to about 900 customers that used to take minutes now takes seconds.

He credits published work from several AWS community members as inputs to that design, including an article by Dennis Traub on precisely timed Lambda triggering with Step Functions.

## Events are the product

Configuration sets publish delivery, bounce, complaint, open and click events. Dmytro routes them through SNS and a small Lambda into CloudWatch for alarms, metric filters and Logs Insights, stores message IDs so applications can track each email's status, and uses QuickSight dashboards so non-technical colleagues can see failing deliveries. One app even shows users a banner asking them to fix their address when their mail bounces.

## Who should watch

Cloud and backend engineers who own transactional or bulk email on AWS, and anyone about to request an SES production limit increase. The rate-limiting section alone is worth the time if your app calls SES directly.

## Related Conf42 talks

- [Suraj Modi (Uber) on exponential backoff for system resilience](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) at Conf42 Rustlang 2024, the theory behind not hammering a throttled API.
- [Dmytro Hlotenko's earlier talk, Journey Beyond: AWS Quest for Excellence](https://www.conf42.com/Cloud_Native_2024_Dmytro_Hlotenko_aws_quest_excellence) at Conf42 Cloud Native 2024.
- [Dmytro Hlotenko on event photography with AWS AI and serverless](https://www.conf42.com/Machine_Learning_2025_Dmytro_Hlotenko_photography_community_serverless) at Conf42 Machine Learning 2025.

[Watch Dmytro Hlotenko's talk](https://www.conf42.com/Cloud_Native_2025_Dmytro_Hlotenko_aws_communications_integration), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/MBQyAC9fDb4).

## Watch the talk

[Netrunner's Guide to AWS SES: Hacking Communication Barriers](https://www.conf42.com/Cloud_Native_2025_Dmytro_Hlotenko_aws_communications_integration) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
