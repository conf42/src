# Mobile app speed is a stack of small, boring wins

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/mobile-app-performance-checklist-microsoft

In short: Jaspreet Kumar of Microsoft at Conf42 Python 2025 on mobile app performance, from app size and lazy loading to caching, async UI and A/B tests.

Users rarely uninstall an app because of one big failure; they leave after a hundred small waits. At Conf42 Python 2025, [Jaspreet Kumar](https://www.conf42.com/Python_2025_Jaspreet_Kumar_python_performance_optimization), Lead Software Engineer at Microsoft, walked through a layered checklist for mobile app performance: shrink the app, load less up front, cache aggressively, keep the UI thread free, and then measure, predict and test your way to the next improvement.

A note on scope before you press play. Despite the title and the event, the recording barely touches Python; it is a platform-neutral performance strategy talk, with most concrete examples drawn from Android tooling. Treat it as a structured checklist, not a code session.

## Smaller apps install faster and start faster

Kumar starts with app size, because every megabyte is a download, an install and a cold start. His toolkit: remove unused code paths, use vector drawables instead of bitmaps where possible, compress images as WebP, and run resource-shrinking tools. On the code side he recommends modular architecture, ProGuard for shrinking and obfuscation, dynamic feature modules so rarely used parts download on demand, and careful dependency management. If you have ever found three JSON libraries in one APK, you know why that last item is on the list.

## Load what the user sees, defer the rest

Lazy loading is the next lever. Heavy graphics, video and secondary features should wait until they are requested, so the core screen is usable immediately and the rest arrives in the background. Kumar frames this as perceived performance: the app feels fast when the first useful thing appears quickly, even if the full feature set takes longer.

Caching is the network-side twin. Store critical data locally, combining in-memory and persistent caches, to cut redundant requests and keep the app usable on weak connections. Pair that with a mobile-appropriate database, lightweight transactions and queries that avoid fetching the same data twice.

## Keep the UI thread for the UI

Asynchronous processing gets its own section: push heavy operations to background threads so the interface never freezes. It is the oldest rule in mobile development and still the one most often broken under deadline, which is probably why Kumar spends time on it.

## Measure, predict, experiment, listen

The second half is about the feedback loop. Real-time monitoring captures granular metrics on responsiveness, memory and resource use so bottlenecks can be found rather than guessed. Machine learning anomaly detection then flags subtle performance deviations before they become incidents, and predictive models suggest where the next bottleneck will appear.

A/B testing turns opinions into evidence. Kumar recommends trying several optimisation techniques, measuring their effect on user experience, and running that as a continuous cycle. User feedback closes the loop: in-app surveys, usage analytics and interviews, prioritised by impact.

The abstract cites 50 percent faster load times, 15 percent fewer crashes and a 7 percent retention gain, and the closing slide adds 10 percent revenue growth. The talk presents these as achievable outcomes of the strategy rather than results from one named app, so use them as a sense of scale, not a promise.

## Who should watch

Mobile engineers and leads who want a complete checklist to audit an app against, or a structure for a performance roadmap. Experienced Android performance engineers will recognise every item; Python developers expecting Python tooling should look elsewhere.

## Related Conf42 talks

- [Chaos Engineering in Mobile Apps: Building Resilient Systems Through Controlled Failure](https://www.conf42.com/Chaos_Engineering_2025_Jaspreet_Kumar_mobile_apps), Kumar's own talk at Conf42 Chaos Engineering 2025.
- [Engineering Reliable Mobile Applications](https://www.conf42.com/Site_Reliability_Engineering_2021_Pranjal_Deo_reliable_mobile_applications) by Pranjal Deo at Conf42 Site Reliability Engineering 2021.
- [Attacking/Defending Mobile Apps Training](https://www.conf42.com/Chaos_Engineering_2021_Romansh_Yadav_mobile_apps_attack_defend) by Romansh Yadav at Conf42 Chaos Engineering 2021.

[Watch Jaspreet Kumar's talk](https://www.conf42.com/Python_2025_Jaspreet_Kumar_python_performance_optimization) or the [YouTube recording](https://youtu.be/oB_5a_LSFCg).

## Watch the talk

[Python-Powered Performance: Mobile App Optimization at Scale](https://www.conf42.com/Python_2025_Jaspreet_Kumar_python_performance_optimization) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
