# Hexagonal Lambdas, where adding a cache means touching one adapter

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/js2021/hexagonal-lambda-swap-one-adapter

In short: Luca Mezzalira (AWS) at Conf42 JavaScript 2021 on structuring AWS Lambda code as ports and adapters so it can evolve one file at a time

Most Lambda handlers in the wild cram the entry point, the DynamoDB call and the domain object into one file, and then everyone wonders why a small change breaks three things. Luca Mezzalira, Principal Solutions Architect at AWS, used his Conf42 JavaScript 2021 talk, [Embracing Hexagonal Architecture with Serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless), to show the fix: structure each function as ports and adapters, so the business logic never knows which database or API it talks to, and every later change lands in one small file.

## Why do serverless codebases rot?

He starts from the definition of evolutionary architecture (guided, incremental change across multiple dimensions) and two familiar failures. In three-tier apps, the presentation and data layers leak into the application layer until the lines blur. And in one migration he describes, moving workloads from containers and VMs to Lambda was hard because the code was tightly coupled to the infrastructure it ran on. The typical handler he shows mixes a submit function that is really a DynamoDB write with a value object, all in the file that is also the Lambda entry point.

## Domain, ports, adapters, in plain JavaScript

The hexagon has three parts:

- **Domain logic**: what the function is actually for, where the value lives.
- **Ports**: the only way in or out of the domain. In Java or TypeScript they are interfaces; in Node.js with ES6 they are simply functions.
- **Adapters**: the classic adapter pattern, mapping external contracts to internal ones and acting as an anti-corruption layer.

Primary actors (a frontend, another service, a queue) trigger the function; secondary actors (a database, a third-party API, a queue it writes to) are the ones the function calls. Why a hexagon and not layers? Per Alistair Cockburn, who created the pattern, the shape was mostly a visual device: more sides to draw more interactions on.

The trade-offs are honest: you build more layers up front, and the pattern gives you no opinion on how to structure the business logic itself.

## The demo: one requirement, one file

The demo is a stock converter Lambda. An HTTP request hits an adapter, which pulls out the stock ID and passes it through a port to the domain. The domain fetches the stock value from DynamoDB via one port and adapter, live currency rates from a third-party API via another, applies the rates and returns. The project has three folders (adapters, domain, ports) plus an `app.js` entry point that does nothing but hand the stock ID to an adapter.

Then traffic grows and the third-party service starts throttling. The fix is a cache-aside pattern on Amazon ElastiCache for Redis: check the cache, otherwise call the API and store the response with a 20-second expiry. The domain does not change. The port changes one import to point at a new adapter, and Mezzalira keeps the old adapter around so he can revert quickly. The same structure in a container on Amazon ECS has the same entry point, which is what makes extracting pieces into Lambda later straightforward.

## Where else it pays off

He walks through the use cases he has found:

- **Testing**: separate tests for adapters and business logic, so CI and local runs can focus on the part that changes most.
- **Changing the trigger**: going from API Gateway calling Lambda synchronously to API Gateway feeding Amazon SQS, with the client polling for results.
- **Service migration**: from self-managed MongoDB on EC2 to Amazon DocumentDB, with the adapter querying the new database first and falling back to the old one, branch by abstraction style.
- **Modernisation**: carving bounded contexts out of a modular monolith into microservices, then out of a container into Lambdas. Be pragmatic: if a service is mostly reads, move the reads into one Lambda and everything else into a second.
- **Hybrid**: the same business logic on Lambda and on Knative on premises, with only the adapters swapped.

Hexagonal architecture dates from 2005, and onion and clean architecture both build on it to add the opinionated business-logic structure it lacks. His view is that a well-divided Lambda keeps cognitive load so small that you rarely need that extra structure.

## Is this the official AWS way to write Lambdas?

No, and he says so. Mezzalira said at Conf42 JavaScript 2021: "As usually in architecture, the context is king, and based on the context you take these kinds of decisions." Use it for workloads that will evolve and change often; for a proof of concept or a function that just fetches some JSON, it is overkill.

## Who should watch

Node.js developers writing their tenth Lambda and dreading the first refactor, and teams planning a container-to-serverless move. The code walkthrough is short and readable.

## Related Conf42 talks

- Yan Cui on [patterns for efficient serverless development](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless) at Conf42 Cloud Native 2024.
- Rafal Leszko on [architectural caching patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes), for more on cache-aside and friends.
- Mihaela-Roxana Ghidersa on [the many faces of architecture](https://www.conf42.com/JavaScript_2021_MihaelaRoxana_Ghidersa_many_faces_architecture), from the same event.

[Watch Luca Mezzalira's talk](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless)

[Watch the talk on YouTube](https://youtu.be/V6v6nnD1qZE).

## Watch the talk

[Embracing Hexagonal Architecture with Serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
