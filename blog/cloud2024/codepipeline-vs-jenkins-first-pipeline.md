# Retiring the Jenkins box? A first AWS CodePipeline, click by click

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/codepipeline-vs-jenkins-first-pipeline

In short: Prithvish Kovelamudi (Marqeta) at Conf42 Cloud Native 2024 on why AWS-heavy teams can swap Jenkins for CodePipeline, with a live S3-to-EC2 pipeline

Somewhere in most AWS shops there is a Jenkins server that someone has to patch, back up and keep its plugins compatible. At Conf42 Cloud Native 2024, Prithvish Kovelamudi, Software Engineer at Marqeta, makes the case that teams already invested in AWS can hand that job to AWS CodePipeline, and then builds a working pipeline from an S3 artifact to EC2 instances in the console.

This is a short, beginner-friendly session: about half comparison, half demo. If you have never opened CodePipeline, it gets you from an empty console to a running pipeline with no detours.

## What do you stop doing if you leave Jenkins?

Prithvish compares the two on five axes, Jenkins as the incumbent throughout:

- **Integration.** CodePipeline talks natively to Lambda, EC2, S3 and CloudFormation. Jenkins can reach the same services, but usually through third-party plugins and extra setup, which he counts as more points of failure.
- **Scaling.** CodePipeline scales with the demand on the pipeline. Jenkins needs someone to add agent nodes or reallocate resources.
- **Maintenance.** "Jenkins, on the other hand, requires periodic manual updates, backups and patching," Prithvish Kovelamudi said at Conf42 Cloud Native 2024, and plugins can bring compatibility issues and vulnerabilities with them. With a managed service, AWS handles updates, patches and backups.
- **Security.** IAM roles, service roles, AWS Secrets Manager and fine-grained access controls tie directly into the pipeline; matching that on Jenkins takes more plugins and configuration.
- **Cost.** Pay as you go suits variable workloads. Jenkins is free software, but the servers, patching and people's time keep costing money.

The comparison is one-sided by design, and the honest framing is in his own pitch: this is for organisations already heavily invested in the AWS ecosystem. Multi-cloud teams or those with deep Jenkins pipelines will want to weigh portability, which the talk doesn't cover.

## Three stages, one of them optional

The model is the one every CI/CD tool shares. A **source** stage supplies the code or artifact (S3, AWS CodeCommit or Amazon ECR). An optional **build** stage compiles and packages, typically with AWS CodeBuild. A **deploy** stage ships the result through AWS CodeDeploy, Amazon ECS, or ECS blue/green deployments. The sample architecture he shows pushes a CodeCommit repository to ECS through a CodeDeploy blue/green action.

## The demo: S3 to EC2 via CodeDeploy

The live part skips the build stage, since the artifact needs no compilation, and spends its time on CodeDeploy, which is where newcomers get stuck:

1. Create a CodeDeploy application (a sample Java app, compute platform EC2).
2. Create a deployment group, the piece that decides which EC2 instances receive the deployment. Instances are picked by tag, for example every host tagged as prod, and advanced settings control how many instances update at once and what counts as failure.
3. Give it a service role with CodeDeploy access, tightened to your own security needs.
4. Create the pipeline with S3 as the source (bucket plus object key), skip build, and point deploy at the application and deployment group.

One real-world snag shows up on camera: pipeline creation clashes with a service role left over from an earlier run, and he deletes it in IAM before retrying. Then the pipeline triggers from the source artifact and deploys.

## Who should watch

Engineers on AWS who have only used Jenkins or GitHub Actions and want to see CodePipeline's moving parts once, end to end. If you already run CodePipeline in production, this is a refresher at most; the session stops before blue/green, approvals or multi-account setups.

## Related Conf42 talks

- Valera Bronshtein (Memphis{dev}) on [building a low-cost CI/CD solution on top of AWS](https://www.conf42.com/Incident_Management_2022_Valera_Bronshtein_build_lowcost_cicd_solution_aws).
- Lerna Ekmekcioglu (AWS) on [multi-region Terraform deployments with CI/CD on AWS](https://www.conf42.com/Chaos_Engineering_2022_Lerna_Ekmekcioglu_Jack_Iu_multi_region_terraform_deployments_with_terraform_b).
- Ricardo Castro (FanDuel/Blip.pt) on why [CI/CD is more than build and deploy automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation).

[Watch Prithvish Kovelamudi's talk](https://www.conf42.com/Cloud_Native_2024_Prithvish_Kovelamudi_scalable_secure_deployments)

[Watch the talk on YouTube](https://youtu.be/f3zDC0JSm3Y).

## Watch the talk

[Scalable and Secure Deployments with Cloud-Native AWS CodePipeline](https://www.conf42.com/Cloud_Native_2024_Prithvish_Kovelamudi_scalable_secure_deployments) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
