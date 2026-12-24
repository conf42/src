# From useless Lambda logs to real observability in a few clicks

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/lambda-observability-xray-insights-powertools

In short: Pawel Piwosz (Spacelift) at Conf42 Observability 2023 on observing AWS Lambda with X-Ray, Lambda Insights and Powertools, from cold starts to structured logs

Deploy a Lambda behind API Gateway with a 20-line SAM template and the default telemetry tells you it ran, how often and for how long, and nothing about why one invocation took longer than another. At Conf42 Observability 2023, Pawel Piwosz, Developer Advocate at Spacelift and an AWS Community Builder, walked that function from near-useless defaults to proper observability: X-Ray tracing, Lambda Insights for cold starts, JSON access logs with trace IDs, and AWS Lambda Powertools inside the code.

The first half is his philosophy of observability; the second is the AWS walkthrough. He had joined Spacelift only days before, so the talk is about AWS, not Spacelift.

## Why do we see less than we used to?

On bare metal you could observe everything from the air conditioning to each user's behaviour. Virtual machines hide the layer below; containers hide more (on Fargate, almost everything); with serverless you hand over code and an API endpoint and see nothing else. Fewer interactions, less access, more tools, and the idea that central logging is passé.

He blames part of it on a misreading of agile: self-organising teams monitoring only their own component. "Yes, but on the end of the day, it's the company who sell the product, not the team," Pawel Piwosz said at Conf42 Observability 2023. Decoupling into microservices and functions adds complexity to communication between components and between teams, with Conway's law lurking.

## What makes a log structured?

A structured message is not yet a structured log. Wrapping a syslog line into JSON is his tongue-in-cheek hint for becoming a senior engineer, and also a real upgrade, since downstream tools stop pattern-matching text. A structured log goes further, adding the surrounding information: who, which resource, which gateway, what outcome.

He's equally blunt about tools: "observability is not Grafana on kubernetes. If you have Grafana on kubernetes, you don't have observability." Logs (not just errors to save money), metrics (with context, relevant to the business) and traces (to answer the customer who swears his request was slow) all need to be consistent across the system and built for automation, because you want to sleep at night. Logs give the surroundings, traces the path, metrics the scale. His own framework, MEAL (metrics, events, logs, actions), adds the fourth part: act on what you collect, automatically where you can.

## Turning on the lights, click by click

The issue he chases is the cold start, visible to experienced eyes but hard to measure by default.

- **X-Ray on the function and on the API Gateway stage**: request paths, response distributions and per-invocation traces. One click for the Lambda, two for the API, and you've become a regular engineer. The traces show gaps, but not whether a gap is a cold start.
- **Lambda Insights** (enhanced monitoring): memory, CPU time, network I/O, duration and init duration. Init duration is the cold start, so now you can see which invocations paid it.
- **API Gateway logs**: CloudWatch logs plus a custom JSON access log format with `$context.xrayTraceId` added, so one trace ID follows the request everywhere. Contributor Insights then slices the data further.

That covers the outside of the request. For the inside, AWS Lambda Powertools (Python, TypeScript, Java and .NET), added as a Lambda layer, gives traces into sub-functions, custom metrics such as how often a sub-function was called, and consistently formatted logs. The SAM template grows from 20 to 67 lines, partly because he spells out the log format across several lines. His dev.to series has the full Python implementation.

## Where does the data go next?

Everywhere: CloudWatch, Athena, OpenSearch, Kinesis and QuickSight, Timestream with Grafana, or Prometheus, plus alarms that trigger Lambdas. Instrumentation options beyond Powertools include Jaeger, Prometheus and OpenTelemetry; all-in-one options include Honeycomb, Dynatrace and Splunk. He signs off with DevOps Borat's question about who monitors your monitoring server.

## Who should watch

Engineers running Lambda behind API Gateway with only the default metrics, and anyone who needs the argument for structured logs and traces spelled out for their team. If you already ship Powertools everywhere, the first half's opinions are the main draw.

## Related Conf42 talks

- Diren Akkoc on [SLIC Watch, automated CloudWatch dashboards and alarms](https://www.conf42.com/Observability_2023_Diren_Akkoc_slic_watch) at the same event.
- Ozioma Uzoegwu on [observability for serverless applications](https://www.conf42.com/Site_Reliability_Engineering_2021_Ozioma_Uzoegwu_observability_serverless_application) at Conf42 SRE 2021.
- Vamsi Praveen Karanam on [AWS serverless workflows](https://www.conf42.com/Observability_2025_Vamsi_Praveen_Karanam_aws_serverless_workflows) at Conf42 Observability 2025.

[Watch Pawel Piwosz's talk](https://www.conf42.com/Observability_2023_Pawel_Piwosz_use_the_observability__luke)

[Watch the talk on YouTube](https://youtu.be/Zmj9xbY2OSY).

## Watch the talk

[Use the Observability, Luke!](https://www.conf42.com/Observability_2023_Pawel_Piwosz_use_the_observability__luke) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
