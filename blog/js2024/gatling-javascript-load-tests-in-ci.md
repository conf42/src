# Load tests in JavaScript, from npx to a GitHub Action

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/gatling-javascript-load-tests-in-ci

In short: Samir Akarioh (Gatling) at Conf42 JavaScript 2024 on writing Gatling load tests in JavaScript, reading the report and running them from CI

Your Lighthouse score says nothing about what happens when a few thousand people click Buy at once. At Conf42 JavaScript 2024, Samir Akarioh, Developer Advocate at Gatling, made the case for load testing next to front-end performance work and demoed a Gatling simulation written in JavaScript against a small CRUD API, from `npx gatling run` to a GitHub Actions workflow on Gatling Enterprise.

It is a vendor talk, and it says so: the product is Gatling, the open source load testing tool, with its paid Enterprise edition in the second half.

## Why bother if the pages are already fast?

Because traffic spikes are when sites fall over, and he lists the usual suspects: Ticketmaster during big ticket sales such as Taylor Swift's, and e-commerce sites on launch day. Two figures carry the business argument: the highest e-commerce conversion rates occur on pages that load in 0 to 2 seconds (Portent, 2019), and bounce probability increases by 32% when page load time goes from 1 second to 3 seconds (Google, 2017). Make an Amazon shopper wait five seconds and they are on eBay.

His one-line definition: "load testing is typically, you will send a lot of users and see when the application will crash." He illustrates it with a photo of a packed French train, which any French commuter will recognise as a load test in production.

## Which load test do you need?

He places load testing under non-functional performance testing, beside web performance, with an APM such as Datadog or Dynatrace watching while it runs. Then three shapes:

- **Capacity test**: ramp up, say 5 users every 10 seconds, to find the breaking point and maximum capacity.
- **Stress test**: a sudden spike, like a million users arriving after a TV appearance.
- **Soak test**: sustained high load for a long time, to surface memory leaks and slow degradation.

## What does a Gatling script in JavaScript look like?

The demo API manages users. The script imports from Gatling's core and HTTP modules and defines a simulation, which he describes as the recipe Gatling follows. Each step checks its status: list users and expect 200, create one with a random UUID name and expect 201, then fetch, edit and delete it. Every virtual user gets its own session, so the script stores the new user's ID and name and reuses them in later requests.

The setup block sets the injection profile (in the demo, a minute of nothing, a burst, a capacity ramp, then a soak) and can carry assertions, such as failing the run if more than 20% of requests error. Running it is `npx gatling run`.

## What does the report tell you?

Minimum, maximum, mean and percentile response times per request, error counts, and drill-downs by endpoint. His own run is honest about the API: one request took around a second, some calls returned 404 where 200 was expected, and the checks failed under parallel users. "I don't trust concurrency in my API, so I need to implement this." Finding that before your users do is the whole point.

## Can it run on every pull request?

That is the Enterprise half. You package the simulation, upload it, create a simulation in Gatling Enterprise and copy its ID; a short GitHub Actions workflow then triggers the run through Gatling's action. He mentions integrations with Jenkins, GitHub Actions, Dynatrace, Slack and Microsoft Teams. The Enterprise report adds a summary for business readers (error ratio, total requests, peak concurrent virtual users) plus timelines and filtering by status. It can also generate load from several AWS regions at once, say Sydney, Paris and the US, which open source users would have to build themselves.

## Who should watch

Front-end and full-stack developers who have never written a load test and would rather do it in JavaScript than learn another language. It is a short intro with a live demo, not a capacity-planning masterclass.

## Related Conf42 talks

- Kaye Alvarado on [load testing from multiple clients with a pipeline](https://www.conf42.com/DevOps_2024_Kaye_Alvarado_loadtesting_pipeline) at Conf42 DevOps 2024.
- Adelina Simion and Andy Kuszyk on [load testing with F1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) at Conf42 Golang 2022.
- Peter De Tender on [Azure Load Testing in action](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Peter_De_Tender_azure_load_testing) at Conf42 SRE 2025.

[Watch Samir Akarioh's talk](https://www.conf42.com/JavaScript_2024_Samir_Akarioh_61_loadtesting_optimization_gatling)

[Watch the talk on YouTube](https://youtu.be/Mm4MWsTKCT0).

## Watch the talk

[Maximise optimisation with load testing via Gatling](https://www.conf42.com/JavaScript_2024_Samir_Akarioh_61_loadtesting_optimization_gatling) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
