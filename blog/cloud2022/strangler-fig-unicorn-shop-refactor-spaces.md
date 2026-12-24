# Strangling a monolith one URI path at a time with Refactor Spaces

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/strangler-fig-unicorn-shop-refactor-spaces

In short: Lerna Ekmekcioglu (AWS) at Conf42 Cloud Native 2022 on the strangler fig pattern, moving a Spring Boot shop's basket to Lambda with Refactor Spaces

Nobody gets to rewrite the monolith in one go, so the question is which piece leaves first and how its callers never notice. At Conf42 Cloud Native 2022, Lerna Ekmekcioglu, Senior Solutions Architect at AWS, answered with the strangler fig pattern: put a reverse proxy in front of a Spring Boot monolith, then route one URI path at a time to new services. The demo moves a shopping basket to AWS Lambda and DynamoDB using AWS Migration Hub Refactor Spaces, which builds the proxy and networking for you.

## What does an overgrown monolith cost?

The speaker, who brings 18 years in technology and financial services, lists the symptoms from personal experience. Many developers push through one shared release pipeline, so upgrading a shared library means convincing everyone to upgrade at once, and an urgent fix ships alongside everybody else's changes. Feature requests pile up. Releases happen a couple of times a year, so each one is huge, risky to deploy and risky to roll back. Lerna Ekmekcioglu said at Conf42 Cloud Native 2022: "So you may typically see in this scenario teams prefer to fix forward, which is pretty high risk as well, but it's easier."

The fix is not a big bang. Refactor incrementally, and only where it buys the business something: speed, agility, or independent scaling.

## Why move the basket first?

Lerna Ekmekcioglu said at Conf42 Cloud Native 2022: "Independent deployment is the heart of microservices." That brings a smaller blast radius per deployment, teams that choose their own stack, and the chance to scale the busy functions without scaling the whole app.

The sample is the Unicorn Shop: Spring Boot, MySQL and a Bootstrap front end, on EC2 in its own VPC. It has controllers for inventory, basket, users and health, and three tables: unicorns, users, and an association table for basket contents. The basket is the business-critical part that has to survive Black Friday, so it goes first.

Before cutting, the speaker lists the questions to answer: which stack suits the new service, how existing MySQL data moves to the new store, what extra network chatter between monolith and microservice does to performance, and how to switch over without breaking the existing REST contract.

## A proxy keeps the API contract

The contract is the monolith's REST API: POST to a user path to register, POST to a login path, GET on unicorns for the home page, and the basket actions all hanging off one basket path. Step one is a reverse proxy that sends everything to the monolith. Step two is the new service behind the same proxy, with only the basket path routed to it. Clients see the same URLs throughout.

You could build that with Amazon API Gateway by hand, defining every resource and method. Refactor Spaces does the plumbing instead:

1. Create an environment in an account that becomes the environment owner; it gets a Transit Gateway in your own account, which you can customise.
2. Add the accounts that hold the monolith and the new services.
3. Create an application, which provisions the proxy: API Gateway, a VPC link and a Network Load Balancer.
4. Add services; Transit Gateway bridges their VPCs across accounts.
5. Add routes: a default route to the monolith, then specific paths to the new service.

## Routes are path plus HTTP verb

The new basket is three Lambda functions (add, remove, get) on DynamoDB, serverless so it scales for spiky sales days and you pay for what you use. Routing matches the basket URI path combined with the verb: GET goes to the get-cart function, DELETE to remove-cart, and additions to add-to-cart. Everything else falls through to the monolith on EC2. In the shop, basket actions now hit Lambda while browsing and login still hit Spring Boot, and users cannot tell.

The demo runs everything in one account for simplicity, but the recommendation is one account per application per environment: a contained blast radius, isolation by security and data profile, and separate service quotas per workload. Adding the next microservice later means sharing the environment with its account, defining the service and adding its routes.

## Who should watch

Teams that have lifted and shifted a monolith to AWS and now need a safe first cut, especially in regulated industries. It is a clear walkthrough of an AWS service with a workshop you can follow in your own account (and clean up afterwards), not a discussion of domain boundaries or data migration in depth.

## Related Conf42 talks

- JJ Asghar on [the stumbling blocks of migrating a monolith to cloud native](https://www.conf42.com/Site_Reliability_Engineering_2021_JJ_Asghar_migrating_monolith_cloudnative_stumbling_blocks) at Conf42 SRE 2021.
- Hareesh Iyer on [modernizing monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices) at Conf42 Cloud Native 2024.
- Rajani Jayantha on [deciding between monolith and microservices](https://www.conf42.com/Platform_Engineering_2025_Rajani_Jayantha_monolith_microservices_decision) at Conf42 Platform Engineering 2025.

[Watch Lerna Ekmekcioglu's talk](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws)

[Watch the talk on YouTube](https://youtu.be/gLOLcVQasYQ).

## Watch the talk

[Journey from monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
