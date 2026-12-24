# Containerize the monolith first, let Amazon Q refactor it second

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/app2container-then-amazon-q-refactor

In short: Richard Lees and Jorge Alvarez (AWS) at Conf42 Cloud Native 2024 on moving a Tomcat monolith to ECS with App2Container, then upgrading it with Amazon Q

Every company has one: the Java app on a server nobody remembers configuring, with zero documentation and a team that would rather ship features than touch it. At Conf42 Cloud Native 2024, Richard Lees, who runs application modernization go-to-market for AWS in EMEA, and Jorge Alvarez, a Senior Specialist Modernization Architect at AWS, showed a two-step way out: lift it into containers on Amazon ECS with AWS App2Container, then use Amazon Q to start refactoring the code once it lives on AWS.

It is an AWS talk showing AWS tools, and it says so. The value is in watching both tools run end to end on a real Tomcat app rather than on marketing slides.

## Why containerize before you refactor?

Richard sets up the scenario as one many teams will recognise: an application "developed years ago with zero proper documentation", a team not comfortable with containers or AWS deployment practices, and new business requirements waiting in the queue. Rewriting it into microservices on day one is the expensive path. Instead, step one is to get the monolith into a container for quick wins in cost, resilience and a standard deployment process. Step two is the refactor, because, in his words, applications are easier to refactor once they're already on AWS.

He walks through the familiar trade-off first. Monoliths are simple to start, deploy and test; they get painful as the app and team grow, when a small change means redeploying everything and a memory leak in one module can take down the whole application. Microservices fix independent deployment and scaling, at the cost of a distributed system.

He frames all of it inside four AWS modernization pathways: move to cloud native, move to managed, move to managed databases and move to open source.

## App2Container works without the source code

The detail that makes App2Container interesting is what it does not need. Jorge explains that it is a command-line tool for Java and .NET applications that runs on the server itself, on premises or on EC2, and scans what is running there. "One important caveat is Appto container doesn't need the source code," Jorge Alvarez said at Conf42 Cloud Native 2024. It finds the processes, dependencies and web root, then generates the Dockerfile, the image and the deployment artifacts.

The demo follows the CLI's own sequence:

- `init` configures the instance profile, the region (us-west-2 in the demo) and an S3 bucket for artifacts and logs.
- `inventory` detects the Java application running in Tomcat and gives it an ID.
- `analyze` writes an `analysis.json` with container parameters. Jorge bumps the base image from Ubuntu 18 to Ubuntu 20 there, and App2Container warns him about the change during containerization.
- `containerize` builds the Dockerfile and image and validates them.
- A `deployment.json` picks the target: ECS on Fargate in the demo, with a switch for EKS artifacts if you prefer Kubernetes. The one thing you have to give it is the target VPC ID.
- `generate app-deployment` produces the CloudFormation that stands up the ECS cluster and a load balancer, and the app answers on its public DNS name.

Richard's estimate afterwards: containerized and deployed on ECS in less than 45 minutes, even the first time.

## What Amazon Q did with the Java 11 code

Part two runs inside VS Code with the AWS Toolkit and Amazon Q. The headline is Amazon Q Code Transformation upgrading the project from Java 11 to Java 17 (Maven only at the time of recording). It needs the current version and the path to the JDK, builds a transformation plan, and returns the proposed changes plus a log, which flags the Maven version changes to watch.

While that runs, Jorge uses the chat to explain an unfamiliar `OrderManager` class, suggest refactors and optimisations for a long method (pull the authorization logic into its own method, consider parallel streams, tighten validation and error handling), and answer how to add Amazon Cognito. In the dev tab he asks for security issues in the POM file, which he seeded on purpose, and in `OrderManager`, then has Q generate the fix as a diff with a unit test.

The case for the effort comes from a figure Jorge quotes: developers spend 73% of their time running and maintaining applications, and about 27% on the work they actually want to do.

## Who should watch

Teams sitting on Java or .NET apps on VMs who want a concrete first move, and anyone curious what an AI assistant does with a real version upgrade. The abstract mentions the Strangler Fig pattern, but the session itself spends its time on the two demos rather than on decomposition patterns, so pair it with a talk that covers how to carve the services out.

## Related Conf42 talks

- Hareesh Iyer (AWS) on [transforming monoliths to microservices in a phased approach](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices), from the same event.
- Lerna Ekmekcioglu (AWS) on the [journey from monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws).
- JJ Asghar (IBM) on [the stumbling blocks of migrating a monolith to cloud native](https://www.conf42.com/Site_Reliability_Engineering_2021_JJ_Asghar_migrating_monolith_cloudnative_stumbling_blocks).

[Watch Richard Lees and Jorge Alvarez's talk](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization)

[Watch the talk on YouTube](https://youtu.be/RGBemy3cs6A).

## Watch the talk

[Monolith to Microservices - Accelerate your Modernization with AWS App2Container and Amazon Q](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
