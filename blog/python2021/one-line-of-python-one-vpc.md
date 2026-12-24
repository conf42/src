# 270 lines of CloudFormation YAML, or one line of Python

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/one-line-of-python-one-vpc

In short: Sohan Maheshwar (AWS) at Conf42 Python 2021 on infrastructure as code with the AWS CDK, from hand-clicked consoles to L3 constructs

Sohan Maheshwar, Developer Advocate at AWS, gave a beginner-to-intermediate introduction to infrastructure as code at Conf42 Python 2021, built around one number: a VPC with subnets, NAT gateways and route tables takes 270 lines of CloudFormation YAML, and one line of Python with the AWS Cloud Development Kit (CDK). The point is less the line count than what comes with it: loops, conditionals, your own IDE and your existing code review all apply to infrastructure.

He says up front that the talk is aimed at people new to the cloud, and it is pitched that way. It is also an AWS advocate showing an AWS tool, so expect AWS.

## Why not just click it together in the console?

He climbs a ladder of IaC maturity. Level 0 is one heroic engineer building everything by hand in the console: manual, error prone, hard to audit, and not reproducible, the infrastructure equivalent of ask Alice, she knows. Level 1 is imperative IaC, a deploy script full of if-the-resource-exists branches. It automates the clicking but leaves you stuck when a step fails halfway, and it races when two people run it at once.

Level 2 is declarative IaC: a YAML or JSON file describing every resource, handed to AWS CloudFormation or HashiCorp Terraform. Reproducible, auditable, safe for teams, and in his view tedious, because you describe every CIDR block and availability zone yourself.

> "I find writing cloud infrastructure using Yaml or JSON fairly tedious. It's a lot of lines of code, but I know Python or JavaScript programming and I can get started straight away."

Sohan Maheshwar said that at Conf42 Python 2021, and the CDK is his level 3: infrastructure written in a general-purpose language. CDK supported TypeScript, JavaScript, Java, C# and Python, with Go in preview at the time.

## What does the CDK actually do?

Your app.py talks to the CDK, which synthesises CloudFormation and lets CloudFormation do the provisioning. Resources make up stacks, and stacks make up an app. Around that sit a construct library covering AWS's 200-plus services and the cdk CLI. The workflow is four commands: cdk init (optionally from a sample app), cdk synth to generate the template, cdk diff to see what would change, git-style, and cdk deploy.

## The demo: a VPC in one line

The prerecorded demo (CloudFormation takes a few minutes, and nobody needs to watch that live) starts with cdk init in Python, activates the virtualenv and installs requirements. Each service's construct is its own pip package, so you install only what you need, here the EC2 one. Then a single ec2.Vpc call with a name. cdk diff lists the VPC, subnets, route tables and NAT gateway that line implies. The slides spell out the default: 65,536 IPs split equally between four subnets. After cdk bootstrap (a staging S3 bucket) and cdk deploy, the CloudFormation console shows the change set marching to CREATE_COMPLETE.

## L1, L2, L3: how much opinion do you want?

The most useful part for anyone past hello world is the construct levels:

- **L1** constructs map one to one onto CloudFormation resources (CfnBucket and friends), generated automatically.
- **L2** constructs are the higher-level service classes used in the demo, with sensible defaults. His example wires an S3 read, a Lambda function and a DynamoDB table, with read and write grants, in 10 to 15 lines.
- **L3** patterns are opinionated, purpose-built stacks. A load-balanced Fargate service with its VPC and ECS task definition is 829 lines of YAML and four lines with an existing pattern.

He also points at CDK Patterns and the CDK Day community conference for constructs other people have already debugged.

## Who should watch

Python developers who have never provisioned anything and assume infrastructure means YAML. If you already write CDK daily, the construct-levels section is the only part you will find new.

## Related Conf42 talks

- Vincent Lesierse on [building cloud applications with the AWS CDK](https://www.conf42.com/Golang_2021_Vincent_Lesierse_building_applications_cloud_AWS_CDK) at Conf42 Golang 2021.
- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.
- Tim Davis on [the pitfalls of infrastructure as code](https://www.conf42.com/Site_Reliability_Engineering_2021_Tim_Davis_pitfalls_Infrastructure_as_Code) at Conf42 SRE 2021.

[Watch Sohan Maheshwar's talk](https://www.conf42.com/Python_2021_Sohan_Maheshwar_cloud_infrastructure_IaC)

[Watch the talk on YouTube](https://youtu.be/qSd7hhao3vk).

## Watch the talk

[Build Cloud Infrastructure using Python](https://www.conf42.com/Python_2021_Sohan_Maheshwar_cloud_infrastructure_IaC) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
