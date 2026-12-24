# Generate SDKs as a service, then trace them before your users do

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/sdks-as-a-service-test-before-you-ship

In short: DeveloperSteve Coochin (Lumigo) at Conf42 DevOps 2023 on OpenAPI Generator as a containerised SDK service, traced and tested end to end

Hand-maintaining SDKs in a dozen languages is a slow way to make your API less popular. At Conf42 DevOps 2023, DeveloperSteve Coochin, Senior Developer Advocate at Lumigo, walked through the setup he used at a big telco: OpenAPI Generator run as a containerised service that turns an API spec into SDKs automatically, with distributed tracing across the API, the generator and a test harness so you know how the generated code behaves before anyone installs it.

The talk opens with his disclaimer: he loves tech jokes. Why do devs prefer dark themes? Because light attracts bugs. The rest is more useful.

## What makes an API worth adopting?

Coochin has run hackathons for large companies around the world and lists four things a good API needs. DeveloperSteve Coochin said at Conf42 DevOps 2023 that "a good API really needs to provide a valid service", and provide it in a valid way. Then it needs good documentation, which for him means sample code and video tutorials next to the written docs. Then integration options for the platforms and languages your users actually work in (survey them, or offer a request form). And then SDKs, the part he has spent many hours building, debugging and fixing by hand.

## From a bash loop to a containerised generator

OpenAPI Generator, which he calls one of the most amazing open source communities he has contributed to, loads an OpenAPI spec (and legacy Swagger 1 and 2 specs, depending on the target language) and generates SDKs, with documentation, in more than 50 languages. Each language has its own template and its own sub-community under the core maintainers, and the templates are customisable. He points to Square, which published its own Mustache templates for the SDKs it generated and took community contributions to them.

His first version was the CLI (a `brew install` away) driven by a bash script: one YAML or JSON configuration per language sitting in a folder, the script loops through them, and out comes a stack of SDKs. If you are still on Swagger 2, he recommends upgrading to OpenAPI, which gives the generator more to work with.

The later version runs the generator as a deployable container. The flow: an API (his example is a Lambda with DynamoDB behind it; the Pet Store demo works if you have none) publishes its spec, the containerised generator outputs SDKs, and each generated SDK is deployed into a Lambda that exercises its functions.

## Why trace all three parts?

He calls this full circle observability, and it is where the Lumigo angle shows: distributed tracing, agentless, across managed services. Tracing the API shows each invocation through API Gateway, the Lambda and the database, with memory, cost per call and cold starts. Tracing the generator in its container (ECS in the example) shows resource use and the jobs that get stuck on a particular part of a spec. Tracing the test Lambda shows how the SDK performs inside an application, which is what users complain about when an SDK pulls in a heavy library or eats memory.

None of this has to run constantly. Regeneration only needs to happen when a new API version lands, ideally in staging.

Two lessons from experience are worth the video on their own. When generating 40 to 50 SDKs at a time across languages and products, he got the Python ones working first because Python was the strictest; once those were happy, the other languages usually followed. And he once shipped SDKs without testing them fully. The support inbox told him exactly how many people used them.

## Who should watch

API product teams and developer experience engineers who maintain SDKs for public or partner APIs. It is a practitioner's story with a vendor's tracing tool in the observability half; the generator part is fully open source and stands on its own.

## Related Conf42 talks

- Adam Furmanek on [lessons from maintaining an SDK in Python](https://www.conf42.com/Python_2024_Adam_Furmanek_lessons_learned_maintaining_sdk_in_python) at Conf42 Python 2024.
- Nicolas Frankel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at the same event.
- Navendu Pottekkat on [SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design) at Conf42 SRE 2022.

[Watch DeveloperSteve Coochin's talk](https://www.conf42.com/DevOps_2023_DeveloperSteve_Coochin_building__deploying_observing_sdks_aas)

[Watch the talk on YouTube](https://youtu.be/vxrSWGAt-r8).

## Watch the talk

[Building, Deploying and Observing SDKs as a Service](https://www.conf42.com/DevOps_2023_DeveloperSteve_Coochin_building__deploying_observing_sdks_aas) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
