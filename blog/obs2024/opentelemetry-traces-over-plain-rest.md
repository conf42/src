# If it can send an HTTP request, it can send a trace

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/opentelemetry-traces-over-plain-rest

In short: Justin Scherer and Justin Snyder (Northwestern Mutual) at Conf42 Observability 2024 on a REST service turning CI jobs and human steps into OTel traces

OpenTelemetry is easy if you write code in a language with an SDK. It is a lot less easy for an ActionScript app, a no-code prototype, a GitLab pipeline or a four-eyes approval step. At Conf42 Observability 2024, Justin Scherer, Lead Software Engineer, and Justin Snyder, Manager DevOps Engineering, both at Northwestern Mutual, show the OTel rest-trace service they built: a small API that hides OpenTelemetry behind a few REST endpoints, so anything that can make an HTTP call can start a trace, add spans and close it.

It's a short talk, two code walkthroughs and a clear idea, and that idea travels well beyond insurance.

## What gap does it fill?

Scherer lists three. OpenTelemetry is simple for developers who live in code and arcane for everyone else. Legacy integration is sparse; mainframe users have the Open Mainframe Project, but plenty of other legacy tech has nothing, and he names ActionScript, which Adobe stopped supporting while companies kept running it. And manual human processes, like a request that one person approves and then a manager signs off, don't fit any instrumentation library.

You could call the OpenTelemetry ingestion API directly, but Snyder explains why few processes can: requests are protocol buffers with complicated formatting and responses, and you have to keep a copy of OpenTelemetry's schemas in your own code base and update it as they change. Put that behind a service, and the instrumentation and the connection to the observability backend become one point of ingestion that everything else talks to over plain HTTP.

They credit the open source TracePusher project as the starting point; the rest-trace service grew from using and extending it.

## Which use cases does that open up?

Four, in their list: technologies with no SDK, including in-house tools nobody else uses; manual processes such as deliveries or phone support; no-code platforms whose built-in APM isn't the one you use; and CI/CD systems like Jenkins, GitLab, GitHub and CircleCI. Justin Scherer said at Conf42 Observability 2024: "You now don't just have your DevOps loaded into APM, you also have bizops loaded in."

## What does it look like in code?

The first demo extends an Express app that already has standard OpenTelemetry instrumentation. The API handler calls the service to start a trace and gets back a trace ID, and that ID is the one thing you must carry everywhere, passing it into each function. Each business sub-process starts a span (getting a span ID back), adds a name and properties that show up as attributes, does its work and closes the span. A final call ends the trace and the service ships it to the backend. In Dynatrace, which the team uses day to day, you see one trace with two spans, their timings and the attributes you can query and alert on.

The second demo is a GitLab CI pipeline. The first stage starts a trace and writes the trace ID to a file passed between jobs; build and test each open and close a span; the last stage closes the trace. The span closure can carry the test result, so success or failure becomes part of the trace rather than a log line somewhere else. Since every context shares IDs, traces from the API, the pipeline and a human process can be linked into one end-to-end picture.

## What is still missing?

They are candid that it was early days. Teams inside the company were each creating traces their own way, so the first job is standardizing what deserves a trace and what goes into APM. The REST bodies map one-to-one to OpenTelemetry keys, which helps nobody who doesn't already know OpenTelemetry, and leads to a pile of near-duplicate attributes. And they planned to open source the tool.

## Who should watch

Platform and DevOps engineers who want pipelines, legacy systems or business processes on the same trace view as their services. If you already emit spans from CI with a native integration, the design discussion is still worth the 20 minutes.

## Related Conf42 talks

- Zameer Fouzan's [OpenTelemetry 101 for Node.js](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) at the same event.
- Steve Flanders and Curtis Robert on [OpenTelemetry Collector configuration](https://www.conf42.com/Observability_2024_Steve_Flanders_Curtis_Robert_mastering_collector_configuration).
- Alberto Gastaldello and Andrea Caretta on [hacking OpenTelemetry](https://www.conf42.com/Observability_2023_Alberto_Gastaldello_Andrea_Caretta_hacking_opentelemetry_manipulating_pillars) at Conf42 Observability 2023.

[Watch Justin Scherer and Justin Snyder's talk](https://www.conf42.com/Observability_2024_Justin_Scherer_Justin_Snyder_restifying_traces_tracing)

[Watch the talk on YouTube](https://youtu.be/64FY0yIW3lk).

## Watch the talk

[Tracing For Everything - RESTifying OpenTelemetry Traces](https://www.conf42.com/Observability_2024_Justin_Scherer_Justin_Snyder_restifying_traces_tracing) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
