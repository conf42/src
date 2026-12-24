# Faster mobile apps start with smaller bundles and better telemetry

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/mobile-app-speed-from-telemetry-to-ai

In short: Jaspreet Kumar of Microsoft at Conf42 DevOps 2025 on mobile app performance, from app size and lazy loading to caching, telemetry, A/B tests and AI monitoring.

Most users won't wait three seconds for your app to load, and they won't file a bug report either; they just leave. At Conf42 DevOps 2025, Jaspreet Kumar, lead software engineer at Microsoft, gave a short, structured playbook for data-driven mobile performance: shrink the app, load what matters first, cache aggressively, instrument everything, and let A/B tests and AI-driven monitoring decide what to fix next.

At around 15 minutes, it's a checklist talk. The value is in the order of operations, from build-time wins to runtime ones, rather than in deep implementation detail.

## Two goals to aim at

Jaspreet opens with research showing more than half of users are likely to abandon an app that takes over three seconds to load, then sets two targets: about 30 percent smaller app size through resource compression and asset management, and 50 percent or more speed improvement through lazy loading and progressive rendering.

## Shrink before you speed up

App size is the easiest win, and it's not only about download speed: large apps eat device storage and become uninstall candidates. His three levers:

- **Resource optimisation**: compress images, video and other assets while keeping quality.
- **Code minification**: strip comments, whitespace, unused variables and files you don't need.
- **Dependency management**: audit and drop redundant libraries, and use tree shaking to remove unused code.

## Load what the user sees first

Lazy loading is about perceived performance. Critical UI should render within the first second for a good first contentful paint; everything else waits. IntersectionObserver-style APIs can pull in images and scripts as the user scrolls. Skeleton screens show the layout while content loads, and blur-up effects soften image transitions. None of this makes the network faster, but users judge the wait, not the bytes.

## Cache, and keep the UI thread free

On data handling, Jaspreet recommends caching with both memory and disk layers; in his example it cuts server requests by up to 40 percent and average load times from 2.5 to 1.5 seconds. Background threads and event-driven processing keep UI updates independent so the app holds 60 FPS during heavy data work, and debouncing and throttling keep scrolling and animations smooth.

## Telemetry in three dimensions

You can't optimise what you can't see. Firebase Performance Monitoring tracks startup time, HTTP requests, frame rates and network slowness; New Relic adds distributed tracing and code-level diagnostics; custom dashboards set thresholds and fire real-time alerts.

Jaspreet splits telemetry into three views that are worth keeping separate: technical (API response time, memory, battery drain), behavioural (which features people use, and where they get stuck) and operational (crashes, errors, anomalies). The combination is what tells you whether a slow screen is also a screen anyone cares about.

## Let the data pick the fix

A/B testing closes the loop: form a hypothesis from the telemetry, roll variants to user segments, compare load times, interaction rates and feedback over a set period, then ship the winner. AI-driven monitoring then adds anomaly detection and prediction on top, aiming to flag a regression before users feel it and to trace bottlenecks to their source faster.

The talk closes with business impact figures for retention, revenue and satisfaction. They're presented as typical potential gains rather than results from a specific Microsoft app, so treat them as a pitch for prioritising performance, not a forecast.

## Who should watch

Mobile engineers and product-minded leads who need a prioritised checklist to bring to a planning meeting, and DevOps engineers who own mobile release pipelines and want to know which metrics the app team should be watching.

## Related Conf42 talks

- Jaspreet Kumar's [Chaos Engineering in Mobile Apps: Building Resilient Systems Through Controlled Failure](https://www.conf42.com/Chaos_Engineering_2025_Jaspreet_Kumar_mobile_apps) tests the same apps under failure.
- Matteo Crippa's [Unveiling the Vital Link between IoT and Mobile: The Power of Telemetry](https://www.conf42.com/Internet_of_Things_IoT_2024_Matteo_Crippa_mobile_telemetry) digs into mobile telemetry.
- Charanpreet Singh Hora's [Platform-First Mobile Automation: Engineering Resilient Testing Infrastructure Across Enterprise Ecosystems](https://www.conf42.com/Platform_Engineering_2025_Charanpreet_Singh_Hora_testing_ecosystems_mobile) covers the testing infrastructure behind it.

[Watch Jaspreet Kumar's talk](https://www.conf42.com/DevOps_2025_Jaspreet_Kumar_ai_mobile_performance)

[Watch the talk on YouTube](https://youtu.be/r57HiqyWCZU).

## Watch the talk

[AI-Powered Mobile App Performance: From Data to Delightful User Experiences](https://www.conf42.com/DevOps_2025_Jaspreet_Kumar_ai_mobile_performance) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
