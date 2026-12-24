# Load-test the chat server, then measure the browser

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/mattermost-client-load-testing-chat-performance

In short: Mohammed Zubair Ahmed (Mattermost) at Conf42 JavaScript 2024 on load-testing a React and Redux chat client and comparing builds, not absolute metrics

Server load tests tell you how many users a chat backend can hold. They say nothing about whether the browser tab of the next user to log in is freezing. At Conf42 JavaScript 2024, Mohammed Zubair Ahmed, Software Design Engineer at Mattermost, explained how the team points a real browser at a server under synthetic load, measures the client, and compares builds to find performance regressions in the Mattermost web app.

The talk is about the client only; the server side, as he puts it, needs its own talk. And despite the 100k users in the title, the talk is about method rather than a scaling war story with headline numbers.

## Why is a real-time client hard to keep fast?

Mattermost's web app is a single-page React app with Redux and Redux Thunk for state and the WebSocket API for real-time updates. The trouble starts with the volume of incoming WebSocket events at elevated usage. Many of them trigger more requests: a new post arrives with a user ID, and if that user isn't already in the Redux store, the client goes back to the server to fetch them. Add the constant trade-off between over-fetching and under-fetching, and a UI that still has to respond to clicks.

## How do you simulate thousands of users?

With Mattermost's in-house load testing tool, mattermost-load-test-ng. A user controller drives each simulated user in a loop (posting, switching channels and teams, opening threads, reacting), and a coordinator manages the cluster of load-test agents. The coordinator keeps adding users while reading server metrics from Prometheus, then backs off until it reaches equilibrium, the point where no more active users can be added.

The client-side extension connects a real browser to one of the app nodes while that load runs, drives it with an automated test suite, and pipes browser metrics into the same Prometheus, with Grafana on top. To compare versions, they run build A in an environment, wait for equilibrium, run the client automation and record the metrics; then repeat with identical settings for build B.

## Which metrics matter?

Because client numbers depend on hardware, browser and whatever else the user has open, Mohammed Zubair Ahmed said at Conf42 JavaScript 2024 that "comparison is the key over here, not the absolute values". The toolkit:

- **Memory profiles** in Chrome DevTools, to find leaks and wasteful allocation before they crash the tab.
- **CPU profiles**, because a hot client slows down every other app on the machine too.
- **Frames per second** during interaction, to catch choppy re-renders.
- **HTTP archives (HAR)**, to find long-pending requests nobody knew about. The request itself is cheap; processing the response into the store is the heavy part.
- **Web Vitals** via Google's library and **Lighthouse** for FCP, LCP, CLS, Interaction to Next Paint, total blocking time and speed index.
- **Custom Mattermost metrics** such as channel switch and team switch time.

## What did they actually fix?

He walks through pull requests, each backed by before-and-after comparisons that also serve as a record of why the change was made. One reducer accounted for 34% of memory usage in a profiled interaction because objects were left dangling and never garbage collected, and browser GC pauses are expensive. A third-party profile popover library leaked memory and was replaced by a newer, supported one. User status updates, which aren't sent over WebSocket because of server cost, were being polled and hammering the Redux store until the app froze; a small data manager now queues status requests and flushes them at a configurable interval. Another fix stopped the client fetching full threads for channels the user wasn't viewing.

## What are the caveats?

Network latency first: "network latency will eat away all your hard work", so 30 ms shaved off the client disappears behind a slow server. Then perception: a slow first load makes users decide the app is bad, so reports like "channel switching is slow" have to be reproduced with the load tool rather than taken at face value. And gains aren't linear; some fixes pay a lot, most pay a little.

## Who should watch

Anyone running a React and Redux app with live updates (chat, dashboards, collaboration tools) who suspects the browser is the bottleneck and wants a repeatable way to prove it. It is a process talk with real PRs, not a code walkthrough.

## Related Conf42 talks

- Muhammad Yasir Rafique on [taming memory leaks in Node.js](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) at Conf42 JavaScript 2024.
- Assaf Krintza on why [React is killing your performance](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) at Conf42 JavaScript 2021.
- Vladi Stevanovic on [real-time collaboration features in Node.js apps](https://www.conf42.com/JavaScript_2023_Vladi_Stevanovic_nodejs_app_realtime_collaboration) at Conf42 JavaScript 2023.

[Watch Mohammed Zubair Ahmed's talk](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers)

[Watch the talk on YouTube](https://youtu.be/wzDVPtKodZI).

## Watch the talk

[Mission: Performance Impossible – Real time chat webapp’s performance with 100k active users](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
