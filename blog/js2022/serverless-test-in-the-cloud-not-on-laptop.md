# Serverless means you test in the cloud, not on your laptop

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/serverless-test-in-the-cloud-not-on-laptop

In short: Gareth McCumskey (Serverless) at Conf42 JavaScript 2022 on why serverless teams should develop in the cloud, write less code and ship continuously

Everyone knows the brochure version of serverless: no servers to patch, pay per use, autoscaling for free. At Conf42 JavaScript 2022, Gareth McCumskey, Developer Advocate and Customer Success Engineer at Serverless Inc. (the makers of the Serverless Framework), skips quickly past those and spends his time on the benefits you only notice after years of building with Lambda: you stop pretending your laptop is production, bad code hurts less, and you write a lot less of it.

He has been building serverless apps since 2016, and the talk reads like the lessons of a team that has shipped a lot of them, for themselves and for customers.

## What does he mean by serverless?

Not lifting your Express monolith and dropping it into a Lambda. His definition is architectural: break the application up so that cloud services do the work your code used to do. On AWS that means S3 and CloudFront for the static front end, API Gateway receiving HTTP requests and routing them with no web server or routing code of yours, Lambda running the handlers, and DynamoDB as the fully managed data store. Cloud native, in the sense that the app is built around the services rather than merely hosted on them.

A framework ties it together. His example is a short Serverless Framework config that, with one `serverless deploy`, creates the API Gateway endpoint, uploads the handler, and wires up the IAM policies. Anyone on the team can deploy the same file into their own AWS account. You could click it all together in the console, he concedes, but then you can't share it or debug it sensibly.

## Why stop emulating the cloud locally?

This is the sharpest part of the talk. The classic flow (build locally, bundle a release every two weeks, toss it over the wall, watch it break in production) comes from the gap between two environments. Serverless makes that gap wider, because cloud services are hard to run on a laptop, and he treats that as a feature rather than a problem.

"So a better development model is to push the changes to the cloud and rather test there," Gareth McCumskey said at Conf42 JavaScript 2022.

What you can't reproduce locally is the list that bites: IAM permissions between services, the latency between services (IAM adds some of its own), concurrency, API validation. His loop is `serverless deploy function` to push a single function in seconds, then invoke it or curl it, tail the logs in the cloud, and repeat. Your dev stage differs from production only in configuration.

## Is bad code really less dangerous on Lambda?

His argument: on a shared server, one user hitting a terrible loop eats CPU for every other user on that box, and autoscaling just spreads the pain across more swamped machines. Each Lambda runs in its own tightly constrained Firecracker micro-VM, has a timeout even if you never set one, and is ephemeral, so a slow execution doesn't linger for weeks. He cites research showing noisy-neighbour effects on Lambda are barely detectable.

He is careful not to say optimisation is dead, only that it stops being the thing that eats your sprint.

"I've never met a single MD of a company that is going to be happy to hear that you need to spend two to four weeks on optimizing code," he said.

## Less code, fewer bugs

The single largest cause of platform failures, in his view, is code written by developers. Serverless lets you delete whole categories of it: API Gateway handles paths, CORS and responses; DynamoDB tables are designed around your query patterns instead of hand-written SQL; S3 replaces the scary file-system code. And the Serverless Framework adds no code of its own to what ships, it only packages and configures.

"When you have a bug, it's usually not the framework that you installed three weeks ago, it's the chunk of code that was released last week," Gareth McCumskey said at Conf42 JavaScript 2022.

## Continuous delivery falls out of it

Because the infrastructure is part of the service, a schema change or a new endpoint isn't a ticket for another team and a maintenance window. Deploy is a command (or a merge to GitHub that a CI/CD tool turns into that command), and small microservices keep each deploy's blast radius small. Big-bang releases built up over two to four weeks go away.

## Who should watch

JavaScript developers who have used Lambda a bit and still develop against a pile of local emulators, and leads trying to explain to a team why serverless is more than a billing model. It is a concepts talk with AWS examples, not a coding session, and it comes from the framework vendor, so read the framework parts with that in mind.

## Related Conf42 talks

- Roman Boiko on a [serverless backend for frontend on AWS](https://www.conf42.com/JavaScript_2022_Roman_Boiko_serverless_backend_frontend_aws), from the same event.
- Domenico Musto on [development productivity in a post-serverless world](https://www.conf42.com/JavaScript_2022_Domenico_Musto_development_productivity_post_serverless_world), also at Conf42 JavaScript 2022.
- Yan Cui on [patterns for efficient serverless](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless) at Conf42 Cloud Native 2024.

[Watch Gareth McCumskey's talk](https://www.conf42.com/JavaScript_2022_Gareth_McCumskey_serverless_changing_world)

[Watch the talk on YouTube](https://youtu.be/LpJon-mx-nI).

## Watch the talk

[How Serverless Is Changing the World for Developers](https://www.conf42.com/JavaScript_2022_Gareth_McCumskey_serverless_changing_world) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
