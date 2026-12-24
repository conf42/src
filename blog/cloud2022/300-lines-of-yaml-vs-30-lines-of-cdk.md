# 300 lines of CloudFormation YAML, or under 30 lines of CDK

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/300-lines-of-yaml-vs-30-lines-of-cdk

In short: Robert Hoffmann (AWS) at Conf42 Cloud Native 2022 on replacing hand-written infrastructure templates with code, using AWS CDK and its level 2 constructs

A load balancer in front of an auto scaling group of EC2 instances sounds like a whiteboard sketch. At Conf42 Cloud Native 2022, Robert Hoffmann, Senior Solutions Architect at AWS, showed that it took him more than 300 lines of CloudFormation YAML, and under 30 lines with the AWS Cloud Development Kit. His argument: general-purpose languages beat configuration languages because of the abstractions that come with them, not because of the syntax.

## Where did 300 lines of YAML come from?

The architecture fits on a slide: internet, load balancer, several VMs for resilience. Robert Hoffmann said at Conf42 Cloud Native 2022: "But the thing that stuck out to me most was that I had to write over 300 lines of yaml."

The hidden cost is everything around the boxes on the diagram. A VPC needs subnets, routing and internet connectivity. The load balancer needs a security group and a target. The auto scaling group needs a launch template, a scaling policy and an IAM role for its instances. Each of those is its own resource, wired to the others by hand. He frames the history as a career path: the lucky engineer who did it manually, the bash engineer, the YAML engineer, and finally the software engineer who models infrastructure in code. As a former web developer working in JavaScript and TypeScript, he knew which one he wanted to be.

## How does CDK turn code into a deployment?

You write a CDK app in TypeScript, JavaScript, Python, Java or C# (Go was in developer preview at the time). The app contains stacks, and the stacks contain constructs: classes that represent resources, such as an S3 bucket. `cdk synth` runs your program and produces a CloudFormation template, which the CloudFormation service then deploys. It is one more step than writing the template yourself, but you only ever touch the code. Pulumi takes a similar approach, and he says most of the talk applies to it too.

## Level 2 constructs do the busy work

Constructs come in three layers:

- **Level 1**: generated one-to-one from CloudFormation resources. No savings, just types.
- **Level 2**: hand-written representations of AWS services with sane defaults and best practices built in.
- **Level 3**: opinionated patterns that cover a whole architecture, such as load balancer plus auto scaling group in one class.

The demo stays on level 2. One line creates a VPC with public and private subnets, routing and internet connectivity, spread over two availability zones. The auto scaling group takes the VPC, an instance type picked from an enum (so no typo-driven failed deployment), a machine image and the subnets. The load balancer gets `addListener` on a port, `addTargets` pointing at the auto scaling group, and a convenience call that opens the default port to any IPv4 address and configures the security groups to match.

## Infrastructure code that reads like a story

The best part of the talk is a small detour into Robert C. Martin's Clean Code: code that is easy to read is easy for someone else to extend. The listener and target calls read as one sentence: the load balancer takes traffic on port 80 and sends it to the instances, while CDK writes the wiring underneath. Robert Hoffmann said at Conf42 Cloud Native 2022: "You can really tell a story by code if you write good code."

His celebration got a mixed review at home. Robert Hoffmann said at Conf42 Cloud Native 2022: "So you can come home from work earlier today and do the dishes."

## When should you not use it?

He is honest about the trade-off: if your team is fluent in CloudFormation or Terraform and not keen on debugging code, CDK may not be your thing. You do not have to choose, though. A platform team can stay on Terraform while a product team builds its new application in CDK. And CDK is not only for AWS: cdk8s generates Kubernetes manifests and CDK for Terraform writes Terraform in your language of choice, with shared constructs on Construct Hub at constructs.dev. For a hands-on start he points to cdkworkshop.com.

## Who should watch

Developers who have been handed infrastructure work and dread the YAML, and teams weighing CDK or Pulumi against Terraform. It is an introduction with one worked example, which is exactly right for that audience.

## Related Conf42 talks

- Roy Tal on [infrastructure as code with CDK](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac) at the same event.
- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.
- Robert Hoffmann on [cdk8s for Kubernetes YAML](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s) at Conf42 Kube Native 2023.

[Watch Robert Hoffmann's talk](https://www.conf42.com/Cloud_Native_2022_Robert_Hoffmann_configuring_infrastructure_coding)

[Watch the talk on YouTube](https://youtu.be/sEsapRQRx0A).

## Watch the talk

[Stop configuring infrastructure, start coding it!](https://www.conf42.com/Cloud_Native_2022_Robert_Hoffmann_configuring_infrastructure_coding) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
