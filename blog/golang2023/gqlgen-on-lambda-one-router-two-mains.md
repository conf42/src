# One Gin router, two main.go files, a gqlgen API on AWS Lambda

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/gqlgen-on-lambda-one-router-two-mains

In short: Durgaprasad Budhwani (Tech9) at Conf42 Golang 2023 on running one Go GraphQL codebase locally and on AWS Lambda with gqlgen, Gin and SAM

The annoying part of serverless Go is rarely the handler. It is testing it without deploying it every five minutes. At Conf42 Golang 2023, Durgaprasad Budhwani, Chief Technologist at Tech9, shows a small trick that fixes most of that: put your routes in one shared file, then give the app two entry points, one that listens on port 8080 on your laptop and one that hands the same router to AWS Lambda. On top of that he builds a GraphQL to-do API with gqlgen and DynamoDB and deploys it with AWS SAM.

## What changes when a Gin app moves to Lambda?

Less than you would think. He starts with the canonical Gin hello world, a router with one GET route that runs on `:8080`. The Lambda version imports `aws-lambda-go` and the `awslabs/aws-lambda-go-api-proxy` adapter for Gin (it also supports Fiber and Gorilla), wraps the router with `ginadapter.New`, and calls `lambda.Start` with a handler that takes an API Gateway proxy request and returns `ginLambda.ProxyWithContext(ctx, req)`.

As Durgaprasad Budhwani said at Conf42 Golang 2023: "Only a small kind of a wrapper is required when we are running this code for the AWS lambda."

The one Lambda-specific habit he stresses is where to put the setup. Router construction goes in `init`, so it runs once per execution environment instead of on every invocation, which trims cold start cost for the calls that follow.

## How do you test it without deploying?

He mentions LocalStack as the heavyweight option, then shows the lighter one, which follows AWS's own advice to keep initialisation separate from business logic. The routes live in `router.go`. A `local` main calls the router and runs Gin on 8080, so `go run` gives you a normal HTTP server. A `lambda` main builds the same router and passes it to the proxy adapter. Same code, two front doors.

## Which deploy tool?

For a proof of concept he picks AWS SAM over Terraform, CloudFormation, Pulumi or the CDK. `sam init` scaffolds a project, and the `template.yaml` (a CloudFormation template with SAM shortcuts) names the code path, the handler, the `go1.x` runtime and the architecture. He picks Arm over x86_64. A catch-all API event creates the API Gateway, and `sam build` plus `sam deploy` print the endpoint URL with its default `Prod` stage.

## Where does gqlgen fit?

He gives the GraphQL background briefly: built at Facebook in 2012, open-sourced in 2015, one schema that defines your models, queries for reads and mutations for writes, and resolvers in place of REST controllers. gqlgen is the schema-first Go library that generates type-safe server code from that schema.

`go run github.com/99designs/gqlgen init` scaffolds the project. The useful details are all in `gqlgen.yml`: where the `.graphqls` schema files live, where generated code and models go, and `autobind`, which tells gqlgen to reuse your existing model structs instead of generating duplicates. The generated resolvers come as stubs to fill in.

His demo stores to-dos in DynamoDB through the `dynamo` wrapper library, behind a small to-do service that adds and lists items per user. That service is injected into gqlgen's base `Resolver` struct, which is the dependency injection point gqlgen gives you. Gin serves two routes, a GET for the GraphQL playground and a POST for the query endpoint. Asking for only `text` and getting only `text` back is the GraphQL selling point in one screenshot.

## What changes for the GraphQL deploy?

Very little. The router moves into the shared file again, the local and Lambda mains stay thin, and the SAM template gains an IAM role allowing get, put, query and update on the DynamoDB table. Two events are needed, GET for the playground and POST for everything else, since "in graphql everything is mostly a post operation." He then queries the deployed API Gateway URL from a GraphQL client extension in Chrome.

## Who should watch?

Go developers about to put their first HTTP service on Lambda, and anyone curious about gqlgen's workflow. The code-sharing layout is the part to steal. The closing minutes are a pitch for Tech9, and the serverless benefits section covers ground most viewers already know.

## Related Conf42 talks

- Savas Ziplies on [serverless with Go](https://www.conf42.com/Golang_2022_Savas_Ziplies_serverless) at Conf42 Golang 2022.
- Thorsten Hans on [serverless WebAssembly](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at Conf42 Golang 2024.
- Akshay Bhat on [GraphQL efficiency and flexibility](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility) at Conf42 Kube Native 2023.

[Watch Durgaprasad Budhwani's talk](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda)

[Watch the talk on YouTube](https://youtu.be/w31oh7ulXwI).

## Watch the talk

[Unleashing the Power of Serverless: Building Scalable and Cost-Effective Applications with GQLGen and AWS Lambda](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
