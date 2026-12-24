# Observability starts with a user who feels awesome

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/observability-starts-with-the-user-feeling-awesome

In short: Rajalakshmi Srinivasan (Site24x7, Zoho Corp.) at Conf42 Site Reliability Engineering 2022 on why user experience is the reason to observe anything

Most observability talks open with a dashboard. Rajalakshmi Srinivasan, Director of Product Management at Site24x7 (Zoho Corp.), opened hers at Conf42 Site Reliability Engineering 2022 with a book about users: Kathy Sierra's *Badass: Making Users Awesome*. Her argument is that metrics, traces and logs only matter because a happy user stays, and that the job of an SRE team is to keep that user feeling capable rather than stuck on a spinner.

It is an introductory talk with a vendor close, and it says so: the last few minutes are about Site24x7's own platform.

## Why does a book on product design open an SRE talk?

Sierra asks whether you want users to feel the product is awesome, the company is awesome or the brand is awesome. Her answer is none of those: you want them to feel that *they* are awesome. Users who feel that way evangelise, tolerate problems, resist the competition and answer each other's questions before your support team gets there.

Srinivasan backs the point with figures from a Forbes roundup of digital experience statistics: 89% of companies have adopted a digital-first strategy, 86% think cloud technology is critical for digital transformation, 67% of consumers will pay more for a great experience, and 83% of enterprise workloads run in the cloud. Her conclusion is that the experience you give customers now shows up directly in the business, which is what she means by an experience-driven economy.

## Observability, monitoring, analysis: a three-layer stack

Her model is a stack. Observability is the bottom layer: a system has to expose some API or protocol before anyone can watch it. Monitoring sits on top and collects the metrics that fit the component. Analysis sits on top of that, and without it the first two layers are a storage bill.

"If you're not going to do anything with the data that you're collecting, do not collect it," Srinivasan said at Conf42 Site Reliability Engineering 2022. That sentence alone would save a fair number of observability budgets.

## Where do DevOps and SRE split?

She tells the familiar story of developers throwing builds over the wall to operators, and adds a number from her own shop: Site24x7 went from roughly one build every three months to three or four builds a day, which is what forced the two roles together. DevOps then picks up security and becomes DevSecOps.

Her short version of the difference: "if DevOps is about principles of what to be done, SRE is about how you do things." In Java terms, she says, SRE implements DevOps. The SRE needs end-to-end visibility from the end user through the application and platform down to the infrastructure, because the outage can come from a customer's ISP, an endless loop in the code, a database connection nobody closed or a bad switch port.

## The three pillars, with a cost column

The pillars section is a tour more than a revelation, but it is a well-organised one. Metrics change with the component (CPU and memory for a server, response time and call counts for an application, connections and slow queries for a database), and she groups them as availability, security, performance, scalability and cost. Two numbers she gives: the industry expects about two seconds of response time, and surveys suggest around 30% of purchased cloud resources go unused, which is the case for watching cost as closely as uptime.

Traces exist because microservices in short-lived containers, each possibly in its own language, turn one slow call into a cascade. Logs are where everyone looks first anyway; log management, in her phrase, is turning unstructured data into structured data, with audit trails as a side benefit when a customer asks who changed what and when.

## What AIOps is supposed to add

The closing section lists what AI can do on top of the pillars: forecasting capacity from past traffic (the next new-year sale), routing alerts by severity, correlating data across tools and test results, dynamic thresholds per transaction, and chatbot integrations into Slack or Microsoft Teams. Her caveat is the useful part: an AI system is only as good as its training data, and the point is to stop false alerts, not create new ones. The goal she names is moving from reactive to proactive.

## Who should watch

Engineers new to observability, or managers who need the user-experience argument for funding it. Seasoned SREs will know the pillars already; stay for the build-cadence number and the cost-metrics framing.

## Related Conf42 talks

- Dotan Horovits on [DevOps observability in 2022](https://www.conf42.com/Site_Reliability_Engineering_2022_Dotan_Horovits_devops_observability_in_2022), also at Conf42 SRE 2022.
- Michael McAllister on [the four golden signals](https://www.conf42.com/Site_Reliability_Engineering_2022_Michael_McAllister_four_golden_signals_monitoring_health_service).
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops).

[Watch Rajalakshmi Srinivasan's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Rajalakshmi_Srinivasan_observability_experiencedriven_economy)

[Watch the talk on YouTube](https://youtu.be/yexDfQAgLDQ).

## Watch the talk

[Future of observability in an experience-driven economy](https://www.conf42.com/Site_Reliability_Engineering_2022_Rajalakshmi_Srinivasan_observability_experiencedriven_economy) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
