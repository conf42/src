# Crashlytics is green and your iOS users are still stuck

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/ios-observability-beyond-crashlytics

In short: Siarhei Misko (Rakuten Viber) at Conf42 Platform Engineering 2024 on building observability into iOS apps with cheap logs, bitmask metrics and coordinators

A crash reporter only tells you about crashes, and most of the ways a mobile app fails don't crash. At Conf42 Platform Engineering 2024, Siarhei Misko, iOS Team Lead at Rakuten Viber, makes the case that iOS teams should design observability into the app the way backend teams already do, and shows the specific patterns he uses: tiered logging, a bitmask that survives a killed extension, and navigation data harvested from coordinators.

## Why isn't crash reporting enough?

He starts with a team that shipped an app with no analytics, no logging, no Crashlytics. Users complain the second screen crashes, QA can't reproduce it, and the team ships a new build and hopes. Adding Apple's built-in crash reports or Firebase Crashlytics fixes that particular blindness, and he counts it as a first step towards observability.

The harder failures produce no crash at all. A product manager mistypes a field in a feature-flag config that nothing validates, and a slice of users silently loses a feature. A release that passed every test makes registration fail on one phone model and iOS version. "It's important to understand that traces, metrics, and logs by themselves are not observability," Siarhei Misko said at Conf42 Platform Engineering 2024. The property comes from aggregating them where you can chart, break down and alert.

His starting list for what to measure: critical user stories (registration, login, payments, sending messages, search), including how fast they complete; flows that depend on frequently changing configuration; and flows that depend on external systems, including another team's internal API.

## Logs are the heaviest tool you have

Every observability tool costs the device something, and logs cost the most. So he splits the problem into delivery and collection.

Delivery can be live (fine on the backend, wasteful on a phone, since you get logs when everything works), on demand (a flag the app receives at login, a push notification, or a menu item the user taps), or triggered by an event such as a crash or a critical error.

Collection can be continuous or switched on later. Continuous logging needs buffered writes rather than open-write-close per line, file rotation with a size cap (his example is 20 MB), and no debug level in release builds. On-demand collection misses the first occurrence, because recording only starts after someone notices. His answer is a combination: error, warning and critical always on; info and notice switched on by a flag, a push or a user request.

## Where should iOS logs go?

- **OSLog** is fast and privacy-aware, but awkward to get at: connect the phone to a Mac, pull a sysdiagnose (up to 15 minutes and more than 200 MB), or read it programmatically, which only gives you the current process, not extensions or previous launches.
- **A text file**, starting with an open-source framework like SwiftyBeaver and adapting it once you know what you need.
- **Firebase Crashlytics** custom logs and non-fatal events, attached to crash reports. Good for a start, but sampled, limited in log lines, and with no custom queries.

Two Swift tricks keep the overhead down: wrap the body of the debug log function in `#if` so the compiler drops those calls from release builds, and take the message as an `@autoclosure` so expensive descriptions are never evaluated when the level is off.

## How do you observe a process iOS kills without warning?

The best example in the talk is the notification service extension. "iOS strictly enforces a 24MB RAM limit" for it, and exceeding it kills the process with no crash report and no log line. His fix is an option set where each bit marks one completed step, plus a final bit for reaching the end, persisted to disk after every change. On the next launch the app checks the last value and sends a metric if the run stopped early. You learn which step dies, at almost no memory cost.

## Architecture makes metrics cheap

Clean structure does most of the work. With the coordinator pattern the app always knows the user's path, which compresses into a short string of screen codes. The active coordinator at termination time gives a last screen metric: if many users close the app on the same screen, something on it is broken. The same coordinators time app start and key flows like payments, and a clearly defined API layer records which requests ran during startup. His favourite small metric is the annoyed tap: the same UI element tapped again and again, usually because it isn't doing anything.

## Who should watch

iOS and mobile platform engineers with Crashlytics wired in and nothing else, and backend observability people curious what the client side looks like under a 24 MB budget.

## Related Conf42 talks

- Ivan Besarab on [iOS background modes](https://www.conf42.com/Mobile_2022_Ivan_Besarab_iOS_background_modes_timeframes_availability).
- Frank Courville on [state machines in Swift](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines).
- Adnan Rahic on [observability-driven development](https://www.conf42.com/Observability_2023_Adnan_Rahic_observabilitydriven_development).

[Watch Siarhei Misko's talk](https://www.conf42.com/Platform_Engineering_2024_Siarhei_Misko_observability_ios_best_practices)

[Watch the talk on YouTube](https://youtu.be/-ff20DuMctQ).

## Watch the talk

[Building Observability into Your iOS App Platform: Tools, Techniques, and Best Practices](https://www.conf42.com/Platform_Engineering_2024_Siarhei_Misko_observability_ios_best_practices) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
