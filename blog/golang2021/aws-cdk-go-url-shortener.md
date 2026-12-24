# A few lines of Go, 829 lines of CloudFormation, thanks to the AWS CDK

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/aws-cdk-go-url-shortener

In short: Vincent Lesierse (AWS) at Conf42 Golang 2021 on defining AWS infrastructure in Go with the CDK, from construct levels to a Lambda URL shortener

If your infrastructure is a pile of YAML templates that only one person dares to edit, the AWS CDK offers to turn it into Go you can autocomplete. At Conf42 Golang 2021, Vincent Lesierse, Solutions Architect at AWS, explained [what the Cloud Development Kit is and how it works with Go](https://www.conf42.com/Golang_2021_Vincent_Lesierse_building_applications_cloud_AWS_CDK), which was in preview at the time, and then deployed a URL shortener written in Go as a Lambda function, behind API Gateway, backed by DynamoDB, all defined in one Go file.

## How did we get from wikis to classes?

He sketches the history of infrastructure in five stages. Manual: wikis, playbooks and someone clicking through the console. Scripted: Bash, fine until it grew and the advice became don't touch it. Declarative: CloudFormation and Terraform, with state management, rollbacks and drift detection, whose success produced templates too big to maintain. Generators: Troposphere and GoFormation, code that emits the JSON or YAML. And abstractions: the AWS CDK and Pulumi, frameworks for building your own reusable infrastructure components.

The CDK's pitch is your language (Python, TypeScript, Java, C#, JavaScript and Go), your IDE with autocomplete, inline docs, testing, linting and a debugger, and sane defaults so you can start safely without reading every page of documentation.

## What are L1, L2 and L3 constructs?

The CDK has three parts: the core framework (an app holding stacks, each mapped one to one to a CloudFormation stack, ideally split by lifecycle, network apart from cluster apart from application), the AWS Construct Library, and the CLI. Constructs come in three levels:

- **L1**: generated straight from the CloudFormation resource specification, prefixed Cfn (`CfnBucket`, `CfnInstance`). Full control, and you need to know every property.
- **L2**: higher-level constructs scoped to one service. A single `NewVpc` line gives you a VPC across two availability zones with 65,536 IPs split equally between four subnets, an internet gateway and route tables, per AWS security best practices. Vincent Lesierse said at Conf42 Golang 2021: "Anyone who actually build a VPC for scratch and cloudformation, I think you can relate."
- **L3**: opinionated compositions across services. His example takes two parameters, an ECS cluster and a Docker Hub image name, and produces a VPC, application load balancer, security groups, Fargate service, task definition, IAM roles and policies and log groups, which the slides put at an 829-line CloudFormation template, 37 resources by his count.

L3 is also where your platform team publishes its own abstractions, publicly or inside the organisation.

## What does the Go workflow look like?

Install the CLI with npm, then `cdk init app --language=go`, which scaffolds a `go.mod`, `cdk.json`, a git repo and a sample stack with an SNS topic. Build with `go build`, `cdk synth` to produce CloudFormation templates and assets (a cloud assembly), `cdk diff` to see what will be created, updated or deleted, and `cdk deploy` to push it.

The URL shortener stack replaces the sample topic with:

- A DynamoDB table with a string partition key named slug. Strings go through `jsii.String` because the generated Go bindings take pointers, the one Go-specific wrinkle he points out.
- A `GoFunction` from the Lambda Go construct package, with its entry pointing at the plain Go application in the project and the table name injected as an environment variable, so a renamed table follows automatically.
- `table.GrantReadWriteData(handler)`, which creates the IAM role and least-privilege policy for you.
- A Lambda proxy integration on an API Gateway v2 HTTP API, using payload format version 1.0 because the Lambda Go library had not yet moved to v2.
- A `CfnOutput` with the generated API URL.

`cdk deploy` stops to ask before applying IAM changes, then creates the change set. A curl POST returns a slug, and visiting it returns a 301 redirect to the original URL.

## Where to go next?

He points at AWS Solutions Constructs, open source architecture patterns built on L3 constructs; the public CDK roadmap; awesome-cdk and CDK Patterns for community constructs; the CDK Workshop and the examples repo; and cdk8s, which applies the same idea to Kubernetes manifests.

## Who should watch

Go developers on AWS who maintain CloudFormation or Terraform by hand and want to see how much of it the CDK writes for them, and platform teams thinking about publishing their own L3 constructs. If you are already on the TypeScript CDK, the Go-specific parts are pointers and the GoFunction bundling.

## Related Conf42 talks

- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.
- Roy Tal on [infrastructure as code with the CDK](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac) at Conf42 Cloud Native 2022.
- Savas Ziplies on [serverless Go](https://www.conf42.com/Golang_2022_Savas_Ziplies_serverless) at Conf42 Golang 2022.

[Watch Vincent Lesierse's talk](https://www.conf42.com/Golang_2021_Vincent_Lesierse_building_applications_cloud_AWS_CDK)

[Watch the talk on YouTube](https://youtu.be/Y8EbPFNdwxU).

## Watch the talk

[Building applications in the Cloud using Go and the AWS CDK](https://www.conf42.com/Golang_2021_Vincent_Lesierse_building_applications_cloud_AWS_CDK) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
