# Server-driven UI lets the backend ship your mobile screens

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/server-driven-ui-skips-the-store

In short: Lucas Fonseca (Zup Innovation) at Conf42 Mobile 2022 on server-driven UI, so mobile apps can change screens and run A/B tests without a store release

Your backend can deploy ten times a day; your app ships when Apple and Google say so. At Conf42 Mobile 2022, Lucas Fonseca, Developer Advocate and iOS Specialist at Zup Innovation, argues that server-driven UI closes that gap: the server returns not just the data but the screen itself, so one app binary can run many layouts, experiments and flows, all changed from the backend.

The talk is half concept, half live demo with Beagle, Zup's open-source server-driven UI framework, including a demo glitch that every mobile developer will recognise.

## Why is hypothesis testing so expensive on mobile?

Fonseca frames everything around a fictional flower shop that wants the same experience on every platform, continuity when a customer moves from phone to desktop, layouts that change per business rule, and updates that reach customers immediately. Each of those is a hypothesis to test: SMS is an effective channel for people over 35; a 20% discount is enough to move customers from a physical to a fully digital solution; value proposition A, B or C communicates best; raising prices by 1.5x makes customers perceive more value and convert more.

A hypothesis needs a metric and a criterion before it becomes a thesis, and that means shipping variants. On the server side that is ten deploys a day. On mobile it is about two releases a week, gated by store review. Feature flags help with releasing functionality, but he notes they still don't give full control over review and releases, and the SMS-style tests are easy on the backend while A/B/C screen tests drag the front end and the stores into it.

## What does server-driven UI change?

The idea, in his framing, is to bring the backend's dynamism to the front end. With one version of the app installed, you can run several versions of the same screen in production with different UIs, vary screens by region or country, or give each user their own flow.

Lucas Fonseca said at Conf42 Mobile 2022: "we can have two versions or three versions, ten versions in production of the same screen but with different uis".

He names Swiggy, Flipkart and Spotify among the companies doing native server-driven UI, and points to frameworks such as Flipkart's Proteus, Facebook's Litho and Airbnb's Lona alongside Beagle.

## What do you need before you start?

Two things. A design system, where every piece of UI (buttons, labels, colours, text inputs, fonts, icons) is a component you can compose into layouts. And a JSON contract, so the backend and the front end agree on which component to render.

He is just as clear on when not to bother:

- the app has no mature design system, or the design system itself changes all the time;
- the screens and flows are static and rarely change;
- the source code has no layers separating business rules from UI, so fix the architecture first;
- the service layer can't handle scaling and A/B testing.

That last point is the honest part of the pitch: you are moving UI work onto the backend, so the backend has to carry it.

## The demo: a Kotlin BFF that draws iOS screens

Beagle runs as a dependency on both sides. On the server, a Spring backend-for-frontend describes screens in a Kotlin DSL and serialises them to JSON; on the device, Beagle deserialises them into native components and uses Facebook's Yoga library to lay them out with flexbox. Fonseca shows a login screen (navigation bar, text input, biometric login button), translates its text to English, adds a password field, and the iOS app picks up each change after a backend restart, with no new build. A condition component validates the input and shows an alert on a wrong value, and a send-request action can call other services, so flows and logic live on the server too.

Mid-demo, macOS decides it is a good moment for Siri to pop up, and the emulator needs a reinstall. Server-driven UI does not, sadly, extend to the presenter's laptop.

## Who should watch

Mobile teams whose product people want weekly experiments that the release train can't deliver, and backend engineers about to be asked to own screen layouts. It is a concept-and-demo talk, not a production war story: expect the case for SDUI and a working Beagle example, not migration lessons or performance numbers.

## Related Conf42 talks

- Travis Gosselin on [deploy velocity with feature flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags) at Conf42 SRE 2022, the other half of decoupling release from deploy.
- Ran Isenberg on [smart AWS feature flags in CI/CD](https://www.conf42.com/DevSecOps_2022_Ran_Isenberg_level_up_cicd_smart_aws_feature_flags) at Conf42 DevSecOps 2022.
- Nicola Zaghini on [cross-platform with React Native](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform), another route to one codebase.

[Watch Lucas Fonseca's talk](https://www.conf42.com/Mobile_2022_Lucas_Cesar_Nogueira_Fonseca_update_apps_perform_rollouts_no_going_through_stores__singl)

[Watch the talk on YouTube](https://youtu.be/IvI91JNzhx8).

## Watch the talk

[How to update apps and perform rollouts without going through stores from a single code?](https://www.conf42.com/Mobile_2022_Lucas_Cesar_Nogueira_Fonseca_update_apps_perform_rollouts_no_going_through_stores__singl) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
