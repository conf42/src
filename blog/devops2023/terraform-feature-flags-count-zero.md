# Terraform feature flags are just count, a ternary and a YAML file

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/terraform-feature-flags-count-zero

In short: Prabesh Thapa at Conf42 DevOps 2023 on building feature flags in Terraform with count, conditional expressions and a config.yaml of toggles

Terraform has no feature-flag keyword, and it doesn't need one. Prabesh Thapa, an SRE and DevOps engineer, showed at Conf42 DevOps 2023 that the whole pattern comes down to the count meta-argument, a conditional expression, and a place to keep your flags, ideally a config.yaml that describes the whole environment at a glance.

It is a short, beginner-friendly talk with a DigitalOcean demo, and the code is on GitHub.

## Why flags in infrastructure code?

Feature flags, also called toggles or switches, have long been used in application code to turn features on and off without new code, fed from config files, environment variables or platforms like LaunchDarkly. Thapa's argument is that the same benefits carry over to infrastructure: provision resources selectively per environment (a small instance on dev, a bigger one on prod), scale up or down without code changes, control rollouts with blue-green or canary patterns, and debug more easily because you know which change was switched on when.

## The trick is count = 0

The count meta-argument creates a given number of identical resources, and works on every resource type and on modules. The detail that makes flags possible: "if we set count to zero, then the resource will not be created at all." Combine that with Terraform's conditional expression, `condition ? true_val : false_val`, and you have a toggle. Count plus conditional expression equals feature flags.

## Three kinds of toggle

**Environment toggles.** A variable called env defaults to dev. One DigitalOcean droplet resource, the puny VM (s-1vcpu-1gb), gets a count of 1 when env is dev and 0 otherwise. Another, the beefy VM (s-4vcpu-8gb), gets a count of 3 when env is prod and 0 otherwise. Run plan with the default and you get one small droplet; override env to prod and you get three big ones.

**Resource toggles.** Same mechanism, but keyed on a dedicated flag rather than the environment: a load balancer with `count = var.provision_lb ? 1 : 0`, the flag living in a locals block.

**Module toggles.** Pass count to a module and the whole module becomes optional, which Terraform has supported since version 0.13. His demo gates a load balancer module and a database module this way.

He also points to further uses: blue-green deployments with DigitalOcean floating IPs, and canary releases with AWS ALB target groups.

## Where should the flags live?

Two options. Flags in a locals block in main.tf are simple, and you reference them as `local.feature_flags.provision_lb`. His favourite is a config.yaml loaded with `yamldecode(file("config.yaml"))`, holding the environment name, the feature flags (provision_lb, provision_db) and the network layout of regions, VPCs, availability zones and subnets. His reason: you get a complete picture of the infrastructure without digging through variables and Terraform files. In the demo, flipping provision_lb and then provision_db to true in the YAML is all it takes for the next plan to add the load balancer and the database.

## Who should watch

Terraform users who copy whole directories per environment, or who comment out resources to disable them. Experienced HashiCorp users will know the pattern; this is a tidy refresher with a config-file layout worth borrowing.

## Related Conf42 talks

- Travis Gosselin on [deploy velocity with feature flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags) at Conf42 SRE 2022.
- Ran Isenberg on [smarter CI/CD with AWS feature flags](https://www.conf42.com/DevSecOps_2022_Ran_Isenberg_level_up_cicd_smart_aws_feature_flags) at Conf42 DevSecOps 2022.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes), from the same event.

[Watch Prabesh Thapa's talk](https://www.conf42.com/DevOps_2023_Prabesh_Thapa_feature_flags_terraform)

[Watch the talk on YouTube](https://youtu.be/9mkNEazCtfY).

## Watch the talk

[Feature flags in terraform](https://www.conf42.com/DevOps_2023_Prabesh_Thapa_feature_flags_terraform) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
