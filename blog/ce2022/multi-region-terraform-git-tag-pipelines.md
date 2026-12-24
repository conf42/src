# One git tag decides the account, region and Terraform state

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/multi-region-terraform-git-tag-pipelines

In short: Lerna Ekmekcioglu and Jack Iu (AWS) at Conf42 Chaos Engineering 2022 on multi-region Terraform pipelines split into cells by region and environment

Deploying the same infrastructure to one AWS region is easy. Doing it across several regions, several business units and dev, QA, staging and prod without drift is where teams get hurt. At Conf42 Chaos Engineering 2022, Lerna Ekmekcioglu, Senior Solutions Architect at AWS, and Jack Iu, Solutions Architect at AWS, show a Terraform-built CI/CD pipeline where a single git tag tells the pipeline which account, which region and which Terraform state to touch, and every boundary is a cell that contains failure.

Both work with financial services customers, and it shows: the design leans on multi-account isolation, early security scanning and the pipeline as the only way to change anything.

## Why go multi-region at all?

Jack Iu sets the scene: at the time AWS had 84 availability zones in 26 regions, and a well-built multi-AZ deployment is the right answer for most workloads (it's how Amazon.com runs). Customers go multi-region for three reasons: to put compute closer to users in a global expansion, to give mission-critical applications extreme resilience, and to meet business continuity, disaster recovery and regulatory requirements. The price is complexity: consistent infrastructure across many regions, business units and SDLC environments, plus a delivery strategy that holds it all together.

## How does a git tag drive the deployment?

The workflow has four steps: infrastructure as code, a git tag, a pipeline trigger, and the deploy into the target account. A central tooling account holds the Git repository (AWS CodeCommit) and the pipelines (AWS CodePipeline and CodeBuild). Target workload accounts exist per business unit and per environment; the examples are a research unit publishing to external clients and a risk unit with internal-only data.

Engineers work trunk-based with short-lived branches and merge requests. To release, they tag main with a convention of environment and deployment scope, team, then version, such as `dev_eu-central-1/research/1.0`, or `dev_global/research/1.0` for account-wide resources like IAM roles. A CodeBuild job captures the tag plus a full clone, drops them into a versioned S3 bucket per environment, and that bucket is the pipeline's source stage. The version number matters because you always want to know what's deployed in an account.

## Lint, scan, plan, approve, apply

The pipeline stages are deliberately boring in the best way:

- **IaC lint** with TFLint: static analysis for errors such as illegal instance types, deprecated syntax and unused declarations. Failures stop the pipeline.
- **IaC security scan** with Checkov, which ships thousands of ready-made policies and produces a JUnit XML report. A public S3 bucket or a security group open to the world stops the run here, rather than at the traditional late security gate just before production.
- **Build**: `terraform plan`, a manual approval where a DevOps lead reviews the plan, then `terraform apply`.

The last security rule is that the pipeline is the authoritative source for deployment. IAM roles and policies let the pipeline deploy into target accounts and stop individuals from making changes there by hand.

## Bulkheads, from twelfth-century ships to Terraform state

The idea that ties it together is cell architecture. Lerna Ekmekcioglu compares it to bulkheads, the vertical partitions used in shipbuilding since the twelfth century and on the International Space Station: group what belongs together and keep the blast radius small. It's applied at every level:

- **Accounts** per business unit and environment, each with its own security and access profile.
- **Pipelines per region**: each region's pipeline deploys only to its own region, so trouble in region one doesn't stop deployments to regions two through n.
- **Pipelines per environment**: dev pipelines only take dev-prefixed tags and dev buckets, so a broken dev pipeline can't touch production.
- **State**: Terraform state in S3 with DynamoDB locks, one set per environment, and the S3 key built from the git tag's environment, team and region. Doing state surgery on research dev in eu-central-1 can't affect research dev in us-east-1, and adding ap-southeast-1 writes a brand-new state file.

In Terraform the provider is parameterized by region and assumes an IAM role in the target account, and two module namespaces separate global resources (scoped to the account) from regional ones (scoped to account and region). The sample workload is a VPC from versioned modules up to an external application load balancer, and the demo walks a tag through lint, the Checkov report, plan approval and apply into eu-central-1 until the load balancer answers.

## What's the takeaway?

Lerna Ekmekcioglu said at Conf42 Chaos Engineering 2022 that "the most important takeaway about multi region deployments is that we should be making sure that we are consistent with our deployments". Pipeline as the single source of truth, code structured for reuse, and security shifted left.

## Who should watch

Platform and cloud teams running Terraform on AWS across several accounts and regions, particularly in regulated industries. It's a reference architecture with a working demo, not a chaos engineering talk, though every design choice is about containing failure.

## Related Conf42 talks

- Hila Fish on [Terraform best practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Ana Van Straaten on [going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region) at Conf42 Cloud Native 2022.
- Kyle Shelton on [disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness), from the same event.

[Watch Lerna Ekmekcioglu and Jack Iu's talk](https://www.conf42.com/Chaos_Engineering_2022_Lerna_Ekmekcioglu_Jack_Iu_multi_region_terraform_deployments_with_terraform_b)

[Watch the talk on YouTube](https://youtu.be/l3gvFLi-4FA).

## Watch the talk

[Multi Region Terraform Deployments with Terraform Built CI/CD on AWS](https://www.conf42.com/Chaos_Engineering_2022_Lerna_Ekmekcioglu_Jack_Iu_multi_region_terraform_deployments_with_terraform_b) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
