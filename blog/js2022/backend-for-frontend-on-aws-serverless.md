# Give each frontend its own serverless backend, and three ways to feed it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/backend-for-frontend-on-aws-serverless

In short: Roman Boiko (AWS) at Conf42 JavaScript 2022 on building the backend-for-frontend pattern with API Gateway, Lambda, DynamoDB and Step Functions

When the web team and the mobile team both call ten microservices directly, every new field becomes a cross-team negotiation and a pile of glue code in the client. At Conf42 JavaScript 2022, Roman Boiko, Senior Specialist Solutions Architect for Serverless at Amazon Web Services, shows how to build the backend-for-frontend (BFF) pattern on AWS serverless services, with a concrete answer to the question most BFF diagrams skip: how does the data get into the BFF in the first place?

It's an architecture walkthrough with diagrams. The abstract mentions a live demo, but the recording sticks to patterns and service choices.

## What problem does a BFF solve?

The pattern comes from Sam Newman. Each type of client (web, iOS, Android) gets its own thin backend, owned by the frontend team, that consumes the downstream microservices and serves exactly the shape of data that client needs. The frontend talks to one endpoint, is decoupled from how the microservices are built, and the team can change its own presentation logic without waiting on anyone. The web BFF and the mobile BFF can call different services and store different data.

Why serverless for it? The usual reasons (no servers to patch, automatic scaling up and down, availability and security built into the managed services) plus one he stresses for BFFs specifically: pay per use makes a dev environment per developer and plenty of test environments cost a fraction of always-on infrastructure.

## The starting stack

The simplest BFF is API Gateway as the front door exposing a REST API, Lambda functions for the business logic and transformations, and a DynamoDB table holding the data this frontend needs. The missing piece is a set of event consumers that fill that table from the backend microservices.

## Three ways to get data from microservices

This is the most useful part of the talk, because it maps to what your downstream teams can actually offer:

- **Events.** If the microservices already publish events, route them through Amazon EventBridge, match the ones you care about with rules, and send them to a Lambda that transforms and stores them.
- **Webhooks.** If a team can send HTTP requests, give them a Lambda Function URL, a then-recent feature that exposes a function over HTTP directly, no API Gateway needed. Your function can enrich the payload with extra calls before writing it.
- **Polling.** If all they have is an API (REST, gRPC or a queue), use EventBridge Scheduler with a rate or cron expression to trigger a Lambda that queries them on a schedule.

All three land in the same DynamoDB table, so the frontend sees one API no matter how messy the backends are.

## What do you add before production?

Authentication through Amazon Cognito: the frontend shows the login form, gets a JWT, and API Gateway checks it on every call. Credentials for the downstream services go in AWS Secrets Manager, not hard-coded in a function. Observability comes from CloudWatch logs and metrics, which API Gateway, Lambda and DynamoDB emit by default, plus AWS X-Ray, which assigns a trace ID at API Gateway and follows the request through Lambda and DynamoDB so you can find the slow hop.

## Where Step Functions fit

For a BFF that has to orchestrate rather than just read a table, he brings in AWS Step Functions: a state machine with a visual editor, built-in parallel branches, timeouts and retries, and a direct integration with API Gateway. You can fan out to several APIs in parallel, aggregate the responses and return them synchronously, or accept the request asynchronously and answer right away.

His example is a travel booking saga: hotel, flight and car hire booked as one trip, with a compensating cancel step for each so a failure rolls back what already succeeded.

"If I can't book a car, probably I'm not interested in going to Grand Canyon," Roman Boiko said at Conf42 JavaScript 2022.

## Who should watch

Frontend and full-stack developers who own (or are about to own) the layer between their UI and a crowd of microservices, especially TypeScript teams on AWS. It is AWS-specific and stays at the architecture level. He closes with pointers to Serverless Land patterns, the Well-Architected serverless lens and a TypeScript Lambda sample repo, and notes the same approach works as a backend for micro frontends.

## Related Conf42 talks

- Gareth McCumskey on [how serverless changes the developer's job](https://www.conf42.com/JavaScript_2022_Gareth_McCumskey_serverless_changing_world), from the same event.
- Dmitry Khorev on [the saga pattern for distributed transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions) at Conf42 Cloud Native 2023.
- Oskar Neumann on [modern application architecture with AWS Step Functions](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions) at Conf42 Cloud Native 2023.

[Watch Roman Boiko's talk](https://www.conf42.com/JavaScript_2022_Roman_Boiko_serverless_backend_frontend_aws)

[Watch the talk on YouTube](https://youtu.be/T2aoaFLbUqQ).

## Watch the talk

[Serverless Backend for Frontend on AWS](https://www.conf42.com/JavaScript_2022_Roman_Boiko_serverless_backend_frontend_aws) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
