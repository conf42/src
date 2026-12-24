# Every cloud, every boot mode, fully tested in three hours worst case

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/multi-cloud-images-in-three-hours

In short: Ederson Brilhante (Cisco) at Conf42 SRE 2024 on a staged GitHub Actions, Packer, Terraform and Ansible pipeline that builds multi-cloud, multi-boot images

Shipping one VM image is easy. Shipping it to AWS, Azure, Google Cloud, VMware and OpenStack, with and without Secure Boot, from a hardened base nobody wants to copy-paste, is where pipelines go to die. Ederson Brilhante, SRE Technical Leader at Cisco, shows at Conf42 SRE 2024 how his team builds images for Cisco's Resource Connector this way, and why a change to the hardened base image is fully tested across every cloud and boot mode within three hours.

Ederson Brilhante said at Conf42 SRE 2024: "The worst case scenario that we identified was 3 hours."

## What is being built, and why is it hard?

The Resource Connector is part of Cisco's zero trust network access suite: a tunnel-like component deployed in the customer's subnet, next to the private app users want to reach. Customers live in different clouds and data centers, so the image has to be wherever they are. Some clouds support TPM and Secure Boot, and the product should use them; internally, the team also needs images with Secure Boot disabled for troubleshooting and debugging.

The images come out of three stages. A hardened image starts from Canonical's Ubuntu and adds the security checks and mandatory configuration; the team uses it for internal runners and services too. A product base image adds partitions, OS upgrades and current CVE fixes. The product image installs Cisco's proprietary software and selects the boot mode.

The trap is shared code. One build script per cloud with common logic is easy to maintain until a one-line change for AWS breaks Azure. Every new cloud or boot mode adds to that pain.

## One repo per stage, GitHub Actions as functions

The fix is structural. Each stage gets its own repo, plus a fourth tester repo with integration, performance and vulnerability tests. All repos share the same folder layout, so knowing one means knowing them all.

The building blocks:

- **GitHub Actions composite actions, one per cloud**, treated as functions with a contract: these inputs, these outputs, and cloud-specific details (VPCs and subnets on AWS, resource groups on Azure, the lab on VMware) stay inside.
- **Reusable workflows** that call those actions.
- **Packer** to build images in parallel across clouds and boot modes.
- **Terraform** to deploy test environments. Its state file is the reason it was chosen: build, test and teardown run as separate jobs, sometimes days apart for longevity tests, and teardown needs to know exactly what was created, including after a half-failed deploy.
- **Ansible**, agentless over SSH, both for building and for tests. Test tasks ignore errors so every check runs, then a callback plugin tallies results and fails the pipeline if anything failed.
- **A pinned-versions file** in every repo, so each change is reviewed in a PR and any bug can be traced to the commit that pulled in a new version.

Reproducibility is a hard requirement: the same commit must produce the same image, over and over.

## How does a change to the hardened image get tested?

Say someone changes a shared Ansible task in the hardened suite. The PR builds a temporary hardened image for every cloud, then temporary base images from it, then temporary product images per boot mode, deploys VMs, runs sanity tests and tears down. Only if all of that passes does it merge.

Merging triggers a chain of PRs: a final hardened image, then a PR bumping it in the base repo, which runs regression again because the base stage does OS upgrades that can't be pinned. The product stage pins everything, so its PRs skip full regression. A script diffs the dependency file against main and builds a matrix of only the affected clouds and boot modes. Merged images then go through vulnerability scans, performance and soak tests, and a few days in staging before they are ready for GA and the marketplaces.

A detail practitioners will appreciate: GitHub's dynamic matrix doesn't render chained pipelines well in the graph view, so the team hard-codes those blocks to keep the flow visible.

## The developer experience bits

Two workflow-dispatch pipelines remove most of the toil. Dev builds let an engineer pass custom versions and get an image without merging anything. The debug VM pipeline deploys a chosen image with ephemeral SSH access for as long as requested, say one hour, using GitHub environment rules to wait before an automatic teardown. In between, the engineer runs Ansible playbooks from their laptop: fix the typo, rerun, no commit-push-wait loop.

Because clouds build in parallel and differences are self-contained, adding a cloud doesn't lengthen the build or the test time.

## Who should watch

Platform and SRE teams who ship VM images or appliances to more than one cloud, and anyone whose GitHub Actions setup has grown into one enormous YAML file. The repo layouts and composite action samples are the reusable part.

## Related Conf42 talks

- Rob Earlam on [multi-cloud deployments with GitHub Actions](https://www.conf42.com/Cloud_Native_2023_Rob_Earlam_multicloud_deployments_github_actions) at Conf42 Cloud Native 2023.
- Ranjan Mohan on [managing GitHub Actions across multiple projects](https://www.conf42.com/DevSecOps_2022_Ranjan_Mohan_setting_up_managing_github_actions_multiple_projects) at Conf42 DevSecOps 2022.
- Chris Ayers on [CI/CD with GitHub Actions](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions) at Conf42 DevSecOps 2022.

[Watch Ederson Brilhante's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Ederson_Brilhante_building_secure_flexible)

[Watch the talk on YouTube](https://youtu.be/anVYWRi7JL8).

## Watch the talk

[Building Secure and Flexible Multi-Cloud Images with Multi-Boot Mode: A Comprehensive CI/CD Approach](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Ederson_Brilhante_building_secure_flexible) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
