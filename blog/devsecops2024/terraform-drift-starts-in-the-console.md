# Terraform drift starts with someone clicking in the console

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/terraform-drift-starts-in-the-console

In short: Madhu Kumar Yeluri (Fortune Technologies) at Conf42 DevSecOps 2024 on Terraform basics that hold up, from modules and remote state to secrets and drift checks

Most Terraform pain is not Terraform's fault: it is a developer who fixed something by clicking in the cloud console and never told the code. Madhu Kumar Yeluri, Director at Fortune Technologies and an AWS Hero, spent his Conf42 DevSecOps 2024 talk on the habits that stop that drift and the other usual messes: clear module boundaries, remote and locked state, isolated environments, no secrets in code, and drift checks in the pipeline.

It is a short best-practices talk, high level by design, and a good checklist for a team writing its first shared Terraform repo.

## Structure before cleverness

Madhu's first rule is boring on purpose. Split code by service or component (network, database, application layers) and keep file names standard: main.tf for configuration, variables.tf for inputs, outputs.tf for outputs. Then wrap common patterns such as a landing zone or a VPC in modules with clear inputs and outputs and a single purpose each.

He is clear that provider-agnostic does not mean write once, run anywhere: Terraform works across AWS, Azure and GCP, but you still write separate modules per hyperscaler.

## State is the crown jewels

The state file tracks everything you created, which makes it both a collaboration problem and a security one. His recipe for AWS: store state remotely in S3, lock it with DynamoDB, encrypt it because it holds sensitive data, and turn on versioning so you can trace changes.

Environments get the same treatment. Dev is the sandbox where you play; production is live and touches customers. Separate them with workspaces or directories so a change in one cannot leak into another.

## Secrets do not belong in .tf files

"Security, security is ground zero, so definitely prioritize security," Madhu Kumar Yeluri said at Conf42 DevSecOps 2024. The most common mistake he sees is API keys and passwords hardcoded into Terraform code. Move them into AWS Secrets Manager, Parameter Store or HashiCorp Vault, grant least-privilege access, and enable auditing so changes are traceable.

## Catch drift in the pipeline, not in production

Run Terraform from CI/CD (GitLab, Jenkins or AWS CodePipeline), test with Terratest or Checkov, and run terraform plan regularly to spot changes made outside Terraform. Better still, make the drift check an automated stage, so the console fix shows up as a diff long before it becomes a surprise. His worked example is a VPC with multiple subnets built from a reusable module with remote state, where the same code creates more environments by changing input parameters.

For bigger teams he points at Terraform Cloud or Enterprise for collaboration and policy management, and Terragrunt to simplify workflows. And one warning on the Terraform Registry and GitHub examples: "don't just blindly copy them and just directly use in your production". Read them, strip anything sensitive, adapt them.

## Who should watch

Teams moving from console clicks to code, and leads who need a short list to agree on before the repo grows. Experienced Terraform users will know most of it; the value is in having it in one place.

## Related Conf42 talks

- Hila Fish on [Terraform best practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Pawel Piwosz on [security testing Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates) at Conf42 DevSecOps 2021.
- Joshua Arvin Lat on [IaC security best practices](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.

[Watch Madhu Kumar Yeluri's talk](https://www.conf42.com/DevSecOps_2024_Madhu_Kumar_Yeluri_infrastructure_code_terraform)

[Watch the talk on YouTube](https://youtu.be/1KHQuaiR0iI).

## Watch the talk

[Code your Cloud: Infrastructure as a Code Best Practices with Terraform](https://www.conf42.com/DevSecOps_2024_Madhu_Kumar_Yeluri_infrastructure_code_terraform) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
