# AWS CDK lets you do anything, which is exactly the problem

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/aws-cdk-one-stack-least-privilege

In short: Ran Isenberg (CyberArk) at Conf42 Cloud Native 2023 on AWS CDK best practices from three years in production, from one stack per app to cdk-nag

AWS CDK turns infrastructure into real code, and real code can do anything, including delete your production table during a refactor. At Conf42 Cloud Native 2023, Ran Isenberg, Principal Software Architect in CyberArk's platform engineering group and an AWS Community Builder, shares the CDK practices he collected over almost three years of taking services from development to production: one stack per application, constructs split by business domain, environment-aware configuration, cdk-nag security tests, and unit tests that guard logical IDs.

His opening story explains the enthusiasm. For the first AWS CDK Day, he and two colleagues built an audit-service proof of concept wiring IoT, Kinesis, Lambda, API Gateway, Elasticsearch and S3 together, in three days, with little prior experience of those services. Then comes the Spider-Man line, credited to "AWS Uncle Ben": with great power comes great responsibility.

## Why one stack, not several?

His default: one CDK app per business domain, one repository, one CI/CD pipeline, one owning team, and one stack. The reason is blast radius. With two stacks, a critical fix in the second one can be blocked because the first stack fails to deploy.

Split into a new app and repository only when another team will maintain it or it has become its own business domain, and do not over-split. Cross-repo features then need feature flags, and deploy-time values like an API Gateway URL have to travel through SSM or Cloud Map. Project layout is three folders, `cdk`, `service` and `tests`, because he wants infrastructure and business code owned by the same developers.

At CyberArk, the platform team turned this into a self-service CDK template project with internal training, which he says reduced the cognitive load on developers and sped up development. The open-source version is his AWS Lambda Handler Cookbook, a complete API Gateway, Lambda and DynamoDB service with its pipeline and tests.

## Constructs are your microservices

Do not define every resource in the stack, just as you would not write a 10,000-line function. Constructs are his micro or nanoservices, with one exception: a Lambda layer shared by several constructs can live at stack level. Platform teams can publish organisation-approved constructs as a versioned library (a Python one at CyberArk): WAF rules for API Gateway or CloudFront, SNS to SQS with encryption at rest, an AppConfig construct, a Datadog log shipper, a PII sanitizer. The catch is versioning, since an upgrade that changes a logical ID can delete a stateful resource.

How to split an app into constructs? By business domain. In his CRUD example, the API Gateway and Lambda functions own the Aurora Serverless database, while the SNS, SQS and Lambda messaging path is its own construct. Aurora still gets its own construct because it is complicated and worth sharing across the organisation.

## Configuration that knows where it is running

Jenkins injects a profile (dev, test, production) as an environment variable, and the CDK code adapts: point-in-time recovery off for an ephemeral dev DynamoDB table and on in production, removal policy destroy in dev and retain in production. Separate AWS accounts per environment shrink the blast radius of a breach.

## Least privilege, by hand

Never hard-code secrets in CDK code or config files. Keep them in your CI secret store, pass them into the stack, deploy them to Secrets Manager or SSM Parameter Store as encrypted strings, and let Lambda fetch them by name. Do not put secrets in Lambda environment variables.

Security defaults vary by service: new S3 objects are encrypted by default, but SNS encryption at rest is off until you turn it on. He runs cdk-nag before every deploy, synthesising the CloudFormation template and checking it against the AWS Solutions and HIPAA rule packs, so an overly permissive role or a public bucket fails the build.

His favourite example: `table.grant_read_write_data(role)` is readable, but when he only needed `GetItem` and `PutItem` it granted something like eight or ten permissions he did not need. Write inline policies against the specific table ARN instead. "I think it's going to make you a better developer since you understand Im policies better," Ran Isenberg said at Conf42 Cloud Native 2023.

## Tests that catch the deletion before CloudFormation does

Renaming a construct or moving a resource changes its logical ID, so CloudFormation deletes and recreates it: fine for a Lambda, terrible for a table full of production data or a cross-account trust role. He has also seen an exception in CDK code that did not fail the deployment and quietly removed resources from the stack. His fix is CDK infrastructure unit tests that synthesise the template and assert that critical resources (the REST API, the DynamoDB table) exist with unchanged logical IDs, plus a cdk diff step in the pipeline to make changes visible, retain policies, and backups via point-in-time recovery or AWS Backup.

The closing tips: explore a new service in the console first, drop to L1 `Cfn` constructs when the higher-level ones hide a setting, tag at stack level, and resist clever abstractions in infrastructure code. He prefers more duplication if it reads more easily.

## Who should watch

Teams already shipping with CDK, especially in Python, and platform engineers building templates or shared construct libraries. It assumes you know what a construct is.

## Related Conf42 talks

- Roy Tal on [infrastructure as code with CDK](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac).
- Vincent Lesierse on [building applications on AWS with CDK](https://www.conf42.com/Golang_2021_Vincent_Lesierse_building_applications_cloud_AWS_CDK).
- Ala Shiban on [infrastructure-from-code](https://www.conf42.com/Cloud_Native_2023_Ala_Shiban_infrastructurefromcode) at the same event.

[Watch Ran Isenberg's talk](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices)

[Watch the talk on YouTube](https://youtu.be/OILWd9inkf0).

## Watch the talk

[AWS CDK - Best Practices From The Trenches](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
