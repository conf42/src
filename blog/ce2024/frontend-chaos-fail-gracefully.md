# If the profile won't load, hide the Follow button

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/frontend-chaos-fail-gracefully

In short: Olumide Akinremi (Sabi) at Conf42 Chaos Engineering 2024 on chaos for the frontend - map what each view depends on and decide how it should fail

Users never see your backend. They see a blank page, a button that does nothing, a request that times out on a bad connection, and then they leave. At Conf42 Chaos Engineering 2024, Olumide Akinremi, Technical Team Lead at Sabi, brings chaos engineering to the side of the stack where users actually live: deliberately break what the frontend depends on, and decide in advance how each part of the page should fail.

The abstract leans on serverless; the talk itself is mostly about the frontend and the services behind it, and is a good first talk on frontend chaos rather than a serverless architecture session.

## Why is the frontend the hardest place to be resilient?

Most of what breaks a frontend is outside the frontend engineer's control. The backend that returns the data for a page goes down and nothing renders. Customer support, the CTO or the app store reviews let you know. On top of the backend, the frontend has its own list: JavaScript engines, plugins, accessibility, styling, latency, viewports, internationalisation and multi-tenancy. A feature that works end to end in Chrome can fail in another browser because of one unsupported function or style.

New features do not help. Akinremi's point is that every feature adds surface for users to hit, and the feature they relied on yesterday can break while they try the new one.

His analogy is a road trip: you check the car, carry a spare tyre and know what you will do if you run out of fuel, before you set off, not on the hard shoulder.

## Which failures should you plan for?

His worked example is a streaming platform built from microservices: an authentication service, a movie service, a recommendation service and a watch-history service, with a cache in front of some of them and a database that feeds them all, and React, Angular or mobile clients on top.

Walk through each failure. If the database goes down, nothing reaches the frontend. If authentication fails, users cannot log in, but should people who are already in still be able to stream and see recommendations? That depends on how much your application really relies on the service, and the answer decides how you build. Simulate each service failing, watch how the whole system reacts, and design the reaction.

## How should a page fail gracefully?

The LinkedIn profile page makes the idea concrete. It is many small views: the profile section, a feed, recent activity, posts, and suggestions of people to follow, each driven by different data and a lot of personalisation.

Two rules come out of it. First, do not show a control without its context. If the suggestion card cannot load the person's picture and name, showing a Follow button is pointless and confusing: follow whom? Second, know the dependency order. On this page, the user profile is the piece everything else hangs off, because recommendations, suggested posts and recent activity all derive from it. No profile, no point showing the rest; fail the page cleanly. Profile loaded but suggestions missing? Show what you have, because the most important thing is on screen.

"So I said focus on what to fail and how it should fail," Olumide Akinremi said at Conf42 Chaos Engineering 2024. That sentence is the talk.

## Which tools did he suggest?

He closes with a short list for creating the failures: Chaos Monkey, Azure Fault Analysis Service, Gremlin and Chaos Mesh. There is no demo of them, so treat it as a starting list.

## Who should watch?

Frontend and full-stack engineers who have never run a chaos experiment, and backend teams who want a reminder of what their outage looks like from the browser. It is an introduction: the value is the habit of mapping each view's dependencies and agreeing on its failure behaviour before an outage does it for you.

## Related Conf42 talks

- Opemipo Disu (Fermyon Technologies) on [MightyMeld architecture and frontend development](https://www.conf42.com/Chaos_Engineering_2024_Opemipo_Disu_mightymeld_architecture_frontend), at the same event.
- Kiranpreet Chawla (AWS) on [resilient, well-architected apps with chaos engineering](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps), at the same event.
- Dhiraj Kumar Jain (AWS) on [chaos engineering for developers](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems), at the same event.

[Watch Olumide Akinremi's talk](https://www.conf42.com/Chaos_Engineering_2024_Olumide_Akinremi_resilient_systems_serverless_web_development)

[Watch the talk on YouTube](https://youtu.be/IqKFTe4U-u0).

## Watch the talk

[Building Resilient Systems with Serverless Web Development](https://www.conf42.com/Chaos_Engineering_2024_Olumide_Akinremi_resilient_systems_serverless_web_development) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
