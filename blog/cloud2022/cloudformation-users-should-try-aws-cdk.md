# If you write CloudFormation by hand, AWS CDK is the easy upgrade

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/cloudformation-users-should-try-aws-cdk

In short: Roy Tal (Firefly) at Conf42 Cloud Native 2022 on why CloudFormation users should move to AWS CDK, and how importing an existing template works

Anyone who has maintained a few thousand lines of CloudFormation YAML knows the feeling Roy Tal describes. At Conf42 Cloud Native 2022, Tal, Engineering Team Lead at Firefly, made a short, enthusiastic case for the AWS Cloud Development Kit: write AWS infrastructure in a real programming language, keep CloudFormation as the engine underneath, and bring existing templates along with a single import.

It is a compact talk aimed squarely at CloudFormation users, with a small demo. Teams on Terraform or Pulumi will get less out of it than the abstract suggests.

## What is a CDK, and what is the AWS one?

Tal treats CDK as a concept first: any infrastructure-as-code tool where you write the infrastructure in code (TypeScript, Python, Go, Java, .NET) instead of a configuration language like YAML or JSON. The AWS CDK is AWS's implementation, built natively for AWS and set to succeed CloudFormation there. CDK for Terraform and cdk8s for Kubernetes are other implementations of the same idea, and he says those fit better if AWS isn't your target.

He came to it from the re:Invent show floor, where visitors to Firefly's booth kept asking about CDK, and Firefly's own product tracks a cloud footprint across Terraform, Pulumi, CloudFormation, CDK and Helm, so drift between code and cloud is his day job.

## How does it work under the hood?

The AWS CDK sits on top of CloudFormation. You define constructs, the AWS resources, in code; anything CloudFormation can create, CDK can. Then two commands: cdk synth turns the code into what will be deployed, and cdk deploy creates CloudFormation stacks that create the resources. A bootstrap stack, CDKToolkit, sets up supporting resources such as the S3 bucket CDK uses. Tal calls the synthesised output a state file; strictly, synth emits CloudFormation templates, and CloudFormation keeps track of what is deployed.

## Who should use it, and when?

His answer is direct. Every CloudFormation user, because migration is easy and the experience stays AWS-native. AWS-focused DevOps and SRE teams, even if they are on Terraform or Pulumi today. And curious infrastructure people in general. The moments to switch: now, if you have CloudFormation projects, and at the start of any new AWS infrastructure project.

The pros he lists:

- **Languages.** TypeScript (the original), JavaScript, Python, Java, .NET and Go.
- **No DSL.** Big CloudFormation projects get painful as dependencies and cross-references between resources pile up; code handles that structure better.
- **Multi-region.** Instead of reaching for StackSets, which he calls a patch over CloudFormation, you write reusable code and deploy it per region.
- **AWS-native.** On AWS, the best-integrated option.

The con is the flip side: it is AWS-only, so multi-cloud teams should look at the other CDKs.

## The demo: import a template, deploy it as CDK

The demo stack defines an S3 bucket and an SQS queue in code, plus an import of an existing CloudFormation template that defines an EC2 instance. After synth and deploy, the AWS console shows two stacks: CDKToolkit, and the app's stack containing the bucket, the queue and the imported EC2 instance, now managed from CDK code. That import is the strongest argument in the talk: you do not have to rewrite a template before you can start working in CDK.

The abstract also promises a migration story from Terraform and Pulumi and Go code samples; the talk does not get to those.

## Is it worth adopting early?

Tal's closing takeaway is about timing. "I absolutely recommend you to use the CDK now instead of later on," Roy Tal said at Conf42 Cloud Native 2022, calling CDK a technology still in its first steps. For CloudFormation shops he pushes even harder.

## Who should watch

Engineers maintaining CloudFormation who want a short, opinionated nudge and a look at the import path. Those already comparing CDK with Terraform in depth will want a longer talk.

## Related Conf42 talks

- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.
- Robert Hoffmann on [cdk8s and leaving YAML behind](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s) at Conf42 Kube Native 2023.
- Naor Paz on [ghost assets and infrastructure drift](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift) at the same event.

[Watch Roy Tal's talk](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac)

[Watch the talk on YouTube](https://youtu.be/Uf1uns6EP2U).

## Watch the talk

[Go CDK! What this Means for the World of IaC](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
