# Mobile app speed is a retention problem, so measure it like one

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/data-driven-mobile-app-performance

In short: Jaspreet Kumar of Microsoft at Conf42 Chaos Engineering 2025 on data-driven mobile performance with smaller apps, caching, APM, anomaly detection and A/B tests.

Users don't file bug reports about a slow launch screen; they uninstall. At Conf42 Chaos Engineering 2025, Jaspreet Kumar, Lead Software Engineer at Microsoft, makes the case for treating mobile app performance as a data problem: measure launch times, latency, frame rates and crashes continuously, then optimise where the numbers say users are hurting.

The talk is listed as "Chaos Engineering in Mobile Apps: Building Resilient Systems Through Controlled Failure". The session as recorded covers data-driven mobile performance optimisation and monitoring rather than failure injection, so watch it for the performance playbook.

## Performance is a business metric

Jaspreet opens with the numbers that get performance work funded. He cites that "53 percent of users abandon apps that take over 3 seconds to load", that every 100 milliseconds of extra load time can cost around 7% in conversions, and that users who hit delays are far less likely to buy again. Ratings follow the same curve in his figures: well-performing apps average 4.5 stars or more, slower ones around 3.5. The recording doesn't name the studies behind these, so treat them as industry rules of thumb.

## Four optimisations before anything clever

The practical core is a short list most teams can start on this sprint:

- **Reduce app size.** Compress assets, optimise images and split code so the first download is smaller.
- **Lazy loading.** Defer non-critical resources and load progressively, aiming for sub-second first screens.
- **Data caching.** Cache on the client with service workers and local storage to cut API calls and keep the app usable offline.
- **Efficient storage.** Optimise database queries, compress data and index what's read often to keep the memory footprint down.

None of this is new, which is rather the point: the gains come from doing the boring things systematically, and knowing which one matters for your app.

## Measure first, with tools that already exist

For knowing which one matters, he points to application performance monitoring platforms such as Firebase Performance Monitoring and New Relic, tracking cold and warm launch times, API response latency, frame rates and crash frequency, with dashboards and automated alerts on top. The analysis layer applies statistics and machine learning to that telemetry to find patterns, predict bottlenecks and put a return on each optimisation.

From there the talk moves to predictive monitoring: models trained on historical performance data that flag anomalies across sessions, device types and network conditions, and alert when metrics drift from their baseline before users feel it. He quotes large reductions in incidents and crash rates for teams that adopt it; as with the opening figures, the recording presents them without naming where they come from.

## Ship it in small, testable steps

The closing advice is iterative: change one thing, A/B test two or three variations at once, and watch load time, memory use and engagement along with direct user feedback. Each cycle compounds on the last. The final slides tie it back to the business case with figures for monthly active users and revenue growth from better performance and fewer crashes.

## Who should watch

Mobile developers and engineering managers who need a structured checklist for performance work, or ammunition to get it prioritised. It's a high-level overview without code or a worked case study, and if you came for chaos experiments on mobile clients, this recording doesn't run any.

## Related Conf42 talks

- [AI-Powered Mobile App Performance: From Data to Delightful User Experiences](https://www.conf42.com/DevOps_2025_Jaspreet_Kumar_ai_mobile_performance) by Jaspreet Kumar at Conf42 DevOps 2025.
- [Platform-First Mobile Automation: Engineering Resilient Testing Infrastructure Across Enterprise Ecosystems](https://www.conf42.com/Platform_Engineering_2025_Charanpreet_Singh_Hora_testing_ecosystems_mobile) by Charanpreet Singh Hora at Conf42 Platform Engineering 2025.
- [Mobile as a Platform: How Five Autonomous Teams Ship into One 53-Million-User App](https://www.conf42.com/Platform_Engineering_2026_RanjithKumar_Ragavan_mobile_teams_app) by RanjithKumar Ragavan at Conf42 Platform Engineering 2026.

[Watch Jaspreet Kumar's talk](https://www.conf42.com/Chaos_Engineering_2025_Jaspreet_Kumar_mobile_apps) from [Conf42 Chaos Engineering 2025](https://www.conf42.com/chaos2025).

[Watch the talk on YouTube](https://youtu.be/Z67_HlXjEEE).

## Watch the talk

[Chaos Engineering in Mobile Apps: Building Resilient Systems Through Controlled Failure](https://www.conf42.com/Chaos_Engineering_2025_Jaspreet_Kumar_mobile_apps) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
