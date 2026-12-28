# Moving Terraform Ownership to API Teams With a Generated Provider

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Efraim Globus](https://www.conf42.com/speaker_Efraim_Globus) (Senior Software Engineer @ Google (Wiz)), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Efraim_Globus_terraform_generated_provider

## Abstract

At Wiz, more than 20 teams ship GraphQL API changes every day, and customers manage Wiz through Terraform. A central team hand-writing the provider couldn't keep up: new fields waited in line, and about ten new resources shipped in a year.

So the provider is now generated from the GraphQL schema. A team that adds a field to its API gets it in Terraform on the next build, inside its own pull request, with no provider team in the loop. More than 140 engineers have changed the provider this way in the past year.

Removing the human reviewer meant the platform had to take over the review. This talk covers the contract that makes it work: schema directives teams use to shape their resources, escape hatches for APIs that don't fit, and automated checks that stop a change that passes every GraphQL check from breaking a customer's Terraform. Attendees leave with a model for turning a central infrastructure-as-code bottleneck into self-service.

## How to cite this talk

Efraim Globus, "Moving Terraform Ownership to API Teams With a Generated Provider", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Efraim_Globus_terraform_generated_provider
