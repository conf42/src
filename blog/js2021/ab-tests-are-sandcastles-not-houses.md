# A/B test code is a sandcastle, so build it to wash away

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/ab-tests-are-sandcastles-not-houses

In short: Bill Coloe (Lovevery) at Conf42 JavaScript 2021 on writing A/B test code that ships fast, avoids flicker and survives single-page apps

Most front end code is written to last. A/B test code is written to be thrown away, and that changes almost every decision you make about it. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Bill Coloe, Front End Optimization Engineer at Lovevery and a veteran of several conversion rate optimization agencies, walked through how an experiment goes from hypothesis to live variation, and what a developer has to get right along the way: snippet placement, a real build step, and code that copes with pages that re-render under your feet.

It's a practical talk built around one example, adding a mini cart to the header of a demo apparel store, run through Optimizely. Coloe is clear that the platform choice matters less than people think: "at their core they all do the same thing."

## Why does the testing snippet have to block rendering?

The first rule surprises developers trained to make every script async. With client-side testing, the platform snippet goes as high in the document as possible and loads synchronously. Otherwise users get a glimpse of the original page before their variation swaps in, the flicker that makes an experiment look broken and skews its results.

"So it's very important that this script is implemented synchronously," Bill Coloe said at Conf42 JavaScript 2021. The trade-off is honest: yes, it's render blocking, which is exactly why the variation code you ship through it has to be small and fast. He also flags the classic beginner mistake of dropping the snippet into a tag manager, which quietly makes it async. The one exception he allows is a test that only touches elements below the fold.

## What does a developer need before writing a line?

A test plan. Coloe's template restates the hypothesis (if we add a mini cart to the header, users will find checkout easier and order conversion rate goes up), then lists the problem, devices, targeting, key metrics, duration until statistical significance, mockups of control and variation, dev specs and QA stories. With that in hand the developer knows exactly what to build, and the QA team knows what to break.

He then walks the execution order every platform shares: the snippet loads, checks the URL against the targeting rules, checks the audience (desktop only, in his example), checks traffic allocation, and only then picks a variation. Allocation doesn't have to be 100%: to limit risk you might expose 10% of traffic, split 50/50 between control and variation.

## In-house or third party changes everything

An in-house developer has source code access. That allows hide/show tests (ship the new component hidden, reveal it with one CSS rule in the variation), deploys synced with the main site, and redirect tests for full page redesigns. A third-party developer only has the live page: every change is injected JavaScript, you hunt for global functionality to hook into, and a client deploy can remove a dependency your variation relied on without anyone telling you. Coloe spends most of the talk on the third-party case, because it's the harder one.

## A build step for code you'll delete

You can paste one long IIFE into the Optimizely editor, CSS assembled through string concatenation and all. Coloe shows it, then shows why you shouldn't: past a small experiment it gets unwieldy. His preferred setup is a webpack project per experiment, with imported CSS and HTML, transpiling and npm packages, compiled into a single bundle you paste into the variation. A preview link built from the variation ID (the `optimizely_x` and `optimizely_token` query parameters) then lets designers and QA see the real experience before launch.

For single-page apps, where virtual page changes re-render components and wipe your changes, he lists four tools: mutation observers, intersection observers, overriding the XHR prototype to hook into completed requests, and polling functions that wait for a condition before running a callback.

## Sandcastles, not houses

The best line of the talk is borrowed. Coloe quotes his former coworker Aaron Montana, who contrasts the architecture analogies of normal software with experiments: "Experimentation, however, is the art of building sandcastles." The point is velocity: build quickly, learn, and let the tide take it. A winning variation can run at 100% for a short while, but it belongs in the core team's roadmap as a permanent change, not living on in the testing tool.

His remaining tips are the kind you learn from incidents: avoid concurrent tests on the same page, namespace classes, IDs and globals, QA on real devices, check logged-in and logged-out states, and when a bug report comes in, first opt out of the testing platform to confirm it isn't already on the control. Keep a hypothesis library, prefer small changes so a result can be attributed to one thing, and make sure the page has enough traffic to reach significance at all.

## Who should watch

Front end developers who have just been handed their first experiment ticket, and agency developers who write variations against sites they can't see the source of.

Related Conf42 talks:

- Riteek Srivastava on [running an A/B testing platform at scale](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale) at Conf42 Chaos Engineering 2023.
- Assaf Krintza on [React performance](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance), also at Conf42 JavaScript 2021.
- Ran Isenberg on [smart AWS feature flags in CI/CD](https://www.conf42.com/DevSecOps_2022_Ran_Isenberg_level_up_cicd_smart_aws_feature_flags) at Conf42 DevSecOps 2022.

[Watch Bill Coloe's talk](https://www.conf42.com/JavaScript_2021_Bill_Coloe_Art_Science_AB_Test_Development)

[Watch the talk on YouTube](https://youtu.be/uev8MdVZj_o).

## Watch the talk

[The Art & Science of AB Test Development](https://www.conf42.com/JavaScript_2021_Bill_Coloe_Art_Science_AB_Test_Development) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
