# Your code shipped. Do you know if it even ran?

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/opentelemetry-feedback-loop-in-the-ide

In short: Roni Dover (Digma) at Conf42 DevSecOps 2023 on continuous feedback, using OpenTelemetry traces in dev to catch N+1 queries and scaling problems

Roni Dover, Co-Founder and CTO of Digma, argued at Conf42 DevSecOps 2023 that the DevOps loop has a hole in the middle: continuous feedback from running code back to the developer. His fix is to switch on OpenTelemetry during development, read the traces while you code, and let tooling surface the problems instead of waiting for production to do it.

He's been a developer for over 25 years. The talk is half argument, half demo in a modified Spring PetClinic, and everything in it is open source or free. The last part shows Digma, his own free IntelliJ plugin, so expect some product.

## What do developers actually know about their code?

Dover's first story sets the bar low on purpose. A developer refactored a data access layer, got it reviewed, wrote tests, shipped it, and a month later the team found it had never run because of a bad if statement. Asked why he hadn't checked, the developer answered: how?

"So in the spectrum of what do I know about my code? Sometimes it doesn't go even beyond do I know whether my code runs?" Dover said at Conf42 DevSecOps 2023.

The second story is the opposite: a strong engineer who printed per-iteration timings of a batch job to the console and watched the numbers scroll past like the Matrix, spotting regressions by feel. Dover doesn't recommend the spam, but he admires the ownership. Debuggers show one instant, tests give pass or fail, and APM dashboards grew up serving SREs, so developers get very little feedback in between. One VP of engineering told him his engineers thought the team's observability dashboards were screenshots.

## Why OpenTelemetry changes the economics

OpenTelemetry merged OpenCensus and OpenTracing and, in Dover's words, is evolutionary rather than revolutionary. What's new is that everybody agrees on it, so Spring, FastAPI, ASP.NET, Kafka, RabbitMQ, Postgres and MongoDB libraries already emit it. In Java you attach the agent with an environment variable, no code changes, and you trade too little data for too much, which he calls the easier problem.

He focuses on tracing: a trace is the anatomy of a request, made of spans for each step.

## What did the traces find in a feature that passed its tests?

He added a vaccinations feature to PetClinic, with an external mock API, a new table, Testcontainers integration tests and a code review. By the usual standards it was done. Then Jaeger showed what adding one pet really did:

- 256 and 164 spans for single requests.
- A classic N+1 select pattern from lazy-loaded ORM relationships around visits and types.
- A pile of background HTTP calls from a leaky abstraction: touching the vaccine record silently called the external service.
- Queries fired during view rendering, the open-session-in-view anti-pattern.

All of it visible in a single trace, without changing the code. His team then had the tools and still didn't use them: one developer found too many issues that weren't his, another found nothing twice and stopped looking. Manual trace review behaves like manual testing did before CI, a chore nobody volunteers for.

## Making the feedback continuous

His conclusion is that analysis has to be automatic, the way tests became continuous. In the demo, Digma reads the same OpenTelemetry data in the IDE and flags excessive HTTP calls, the N+1 query with its affected endpoints, 133 ms of DB queries hiding behind more than 7 seconds of asynchronous HTTP client time, and, from CI performance-test traces, a scaling issue: a roughly 3-second degradation per execution at about 31 concurrent calls, traced to an external owner-validation function.

He also points to continuousfeedback.org, his collection of OpenTelemetry setup guides, an open-source stack and a draft continuous feedback manifesto.

## Who should watch

Backend developers who have OpenTelemetry in production but never open a trace locally, and team leads wondering why code review and green tests still let N+1 queries through. Java folks will get the most from the demo.

Related Conf42 talks:

- Siddhartha Khare on [OpenTelemetry's path to the future of observability](https://www.conf42.com/DevSecOps_2023_Siddhartha_Khare_opentelemetry_path_observability) at the same event.
- Nicolas Frankel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Dave McAllister on [OpenTelemetry for production apps](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps).

[Watch Roni Dover's talk](https://www.conf42.com/DevSecOps_2023_Roni_Dover_opentelemetry_code_prod)

[Watch the talk on YouTube](https://youtu.be/cHNmUU4bjYU).

## Watch the talk

[Coding with the lights ON - OpenTelemetry from code to prod](https://www.conf42.com/DevSecOps_2023_Roni_Dover_opentelemetry_code_prod) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
