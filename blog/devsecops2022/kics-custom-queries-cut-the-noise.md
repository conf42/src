# Exclude, customise, create - taming IaC scanner noise with KICS

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/kics-custom-queries-cut-the-noise

In short: Gabriel Manor-Liechtman (Jit.io) at Conf42 DevSecOps 2022 on cutting IaC scanner noise by customising and writing your own KICS queries in Rego

An IaC scanner with 1,600 built-in checks will find problems on its first run. It will also flag things your organisation does on purpose, and that noise is what makes developers stop reading the findings. At Conf42 DevSecOps 2022, Gabriel Manor-Liechtman, Technical Leader at Jit.io, shows how to fix that with KICS, the open source IaC scanner from Checkmarx: exclude the checks you don't need, customise the ones you only half need, and write your own Rego queries for the rules nobody else knows about.

The whole talk is told through Breaking Bad. Gus Fring runs his laundromat and chicken empire as code, and his problems are your problems with better production values.

## What does KICS actually catch?

Gus's first incident traces back to one character: an asterisk in the actions of an IAM policy in his Terraform. KICS flags exactly that. "You should never put wildcard in the actions portion," Manor-Liechtman said at Conf42 DevSecOps 2022.

KICS runs as a GitHub Action, locally, or in any CI system as a Docker image and one command. It ships more than 1,600 security and misconfiguration tests across Ansible, Azure Resource Manager, CloudFormation, Dockerfile, Docker Compose, Kubernetes, OpenAPI, Google Deployment Manager, gRPC and Terraform. He shares the most common findings in Jit's metrics, led by missing global security definitions in OpenAPI v2, EC2 instances with public IPs, Azure instances using basic authentication and Kubernetes containers with privilege escalation allowed.

## When do you exclude a check, and when do you rewrite it?

That fourth one is Gus's next problem. The privilege escalation check is correct in general, but some of his containers legitimately need different treatment. Excluding the query entirely is the easy fix, and he regrets it, because now nothing checks privilege escalation at all.

The better move is to customise. Every KICS query is two files: `metadata.json` (query name, ID, severity, category, description and a docs URL) and `query.rego`, the policy itself. KICS is built on Open Policy Agent, which treats any config as a JSON tree and evaluates Rego rules against it; KICS supplies libraries that convert YAML, Terraform, Pulumi and others into that tree first. The built-in privilege escalation rule walks the Kubernetes document, iterates over the containers, and returns a result when `allowPrivilegeEscalation` is true. A returned result is a failure; no result is a pass.

His custom version adds one condition: only fail when the container name starts with a given prefix (in the story, the Regalo trucks). Copy the original query from the KICS repo, edit it, mount it over the original path in the KICS container, and the scanner uses your version. The same pattern works for, say, allowing a few named S3 buckets to be public while still catching the rest.

## How do you write a query from scratch?

For Gus's new head of security, Mike, every API endpoint must carry a specific inspection header, which no built-in check knows about. Manor-Liechtman's advice is to treat a new query like a unit test: before writing any Rego, list every configuration that could be harmful (no headers, headers without the right one, the right one with the wrong schema).

The KICS repo has a template query to start from, including a test folder for positive and negative cases: an OpenAPI path with no header that should produce a finding, and one with the header that shouldn't. You fill in the metadata, generating the ID with the KICS CLI, and pick the platform. His first policy checks that the document is OpenAPI 3, collects every path, and returns a missing-attribute result for any endpoint without a `parameters` key. KICS also ships test tooling you can run with `go run` instead of a full scan.

To ship custom queries, copy your assets folder over the KICS image's own assets in a Dockerfile, or have a CI pre-step clone your queries repository and mount it at runtime. Your queries override the built-ins with the same path and add the new ones.

## Gus's protocol

The closing rule is one line: exclude, customise, create. Find what developers complain about and exclude what you don't need; customise what's almost right so developers know exactly what to fix; then create the rules specific to your organisation. He points out the same three moves apply to almost every security automation tool, not only KICS.

## Who should watch

Platform and DevSecOps engineers running IaC scanning who are drowning in findings, and anyone curious how OPA and Rego work in practice. You'll get the most from it if you've seen a Terraform plan and a Kubernetes manifest; Breaking Bad knowledge is optional but rewarded.

## Related Conf42 talks

- Noaa Barki and Shimon Tolts on [centralized policy management at scale](https://www.conf42.com/DevSecOps_2021_Noaa_Barki_Shimon_Tolts_centralized_policy_management_at_scale) at Conf42 DevSecOps 2021.
- Pawel Piwosz on [security testing Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates).
- Joshua Arvin Lat on [IaC security best practices](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.

[Watch Gabriel Manor-Liechtman's talk](https://www.conf42.com/DevSecOps_2022_Gabriel_ManorLiechtman_security_custom_queries)

[Watch the talk on YouTube](https://youtu.be/z9FJgndJ8AQ).

## Watch the talk

[Kick Your Security Up a Notch with Custom Queries](https://www.conf42.com/DevSecOps_2022_Gabriel_ManorLiechtman_security_custom_queries) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
