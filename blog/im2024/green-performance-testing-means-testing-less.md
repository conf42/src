# Green performance testing means running fewer, shorter load tests

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/im2024/green-performance-testing-means-testing-less

In short: Arun Kumar Dutta (LTIMindtree) at Conf42 Incident Management 2024 on cutting the carbon cost of performance and resilience testing itself

A 48-hour endurance test is great for finding memory leaks and terrible for the electricity bill. At Conf42 Incident Management 2024, Arun Kumar Dutta, Associate Principal for Quality Engineering at LTIMindtree, makes a two-sided case: performance and resilience testing makes software greener, and too much of it makes software testing a carbon problem of its own. His answer for the post-digital-transformation era is to test early and test only when it is needed.

Dutta has spent 19 years in performance and resilience testing, and the talk reads like a practitioner's checklist more than a sustainability lecture.

## How does performance testing help sustainability?

His argument runs two ways. A faster application uses less data to serve each request and so emits less carbon. And testing finds where server resources are wasted, so the same load runs on less hardware. On premises, where you cannot scale down easily, continuous testing keeps utilisation sensible; in the cloud, it feeds sustainable capacity planning.

Web performance optimisation is the obvious lever. On the client side: initial page load, the JavaScript running in the browser, the resources downloaded. On the server side: web, app and database servers, slow queries and third-party dependencies. The usual suspects apply too: caching, CDNs, minification, smaller files, optimised images and fewer resources per page.

## So where's the catch?

Load, stress, endurance, volume, capacity and game-day tests all work by driving high load and high resource use. That is their job. Arun Kumar Dutta said at Conf42 Incident Management 2024: "too many performance testing or too many resiliency testing is also not good". The industry habit of full-blown runs before every release is the thing he wants to break.

## What should teams change?

His list, distilled:

- **Skip tests that cannot tell you anything.** A full-blown run in an under-scaled environment whose hardware or software does not match production gives you neither comparable results nor any sustainability benefit.
- **Component tests first.** Set a baseline and benchmark per component in a smaller environment, compare each release against it, and only escalate to a full run when the small one looks good.
- **Full runs periodically, not constantly.** Same for long endurance tests that teams run for 16, 24 or 48 hours.
- **Shorter and lighter.** If a load test runs two hours, try one. Use average workload instead of always testing at peak.
- **Knock-on savings.** Lighter tests need less test data and fewer load generators, sometimes a single machine; cloud load generators beat a traditional rig.
- **Timing and hardware.** Run tests off-hours, keep on-premises hardware in service longer to cut e-waste, and use emulators for mobile performance testing instead of racks of real devices.

The summary is a shift in slogan: from testing always and often to impact-based, low-volume, short-duration, goal-oriented testing.

## Where to learn more

Dutta recommends two free courses: Green Software for Practitioners (LFC131) from the Green Software Foundation and the Linux Foundation, and Microsoft's The Principles of Sustainable Software Engineering. He has taken both.

## Who should watch

Performance engineers and QA leads who own load-test budgets, and SREs who run game days. The opening on what sustainability and carbon footprints are is introductory, so experienced green-software folks can skip to the second half, where the testing checklist lives.

## Related Conf42 talks

- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Katarzyna Wojdalska on [the carbon footprint of websites](https://www.conf42.com/JavaScript_2022_Katarzyna_Wojdalska_digital_ecology_mitigate_carbon_footprint_websites) at Conf42 JavaScript 2022.
- Adelina Simion and Andy Kuszyk on [load testing](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) at Conf42 Golang 2022.

[Watch Arun Kumar Dutta's talk](https://www.conf42.com/Incident_Management_2024_Arun_Kumar_Dutta_8_sustainability_performance_resilience)

[Watch the talk on YouTube](https://youtu.be/YKeLn1AjTmo).

## Watch the talk

[Sustainability with Performance & Resilience Testing](https://www.conf42.com/Incident_Management_2024_Arun_Kumar_Dutta_8_sustainability_performance_resilience) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
