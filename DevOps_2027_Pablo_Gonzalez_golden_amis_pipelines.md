# Building and Validating Golden AMIs: From Manual Tasks to Automated Pipelines

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Pablo Gonzalez](https://www.conf42.com/speaker_Pablo_Gonzalez) (Security Architect @ Wazuh), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Pablo_Gonzalez_golden_amis_pipelines

## Abstract

Building and maintaining golden Amazon Machine Images (AMIs) can involve several hours of manual work, including software installation, configuration, security checks, and component validation. These repetitive tasks can introduce inconsistencies, human errors, and unnecessary operational overhead.

In this talk, we will explore how to transform a partially manual AMI creation process into a reproducible, automated pipeline using open source tools and AWS services.

Through a practical demonstration, we will walk through the different stages of the process:

- Building a golden AMI from a defined configuration.
- Launching a temporary EC2 instance from the resulting image.
- Automatically validating installed components, software versions, configurations, and service availability.
- Handling validation failures and cleaning up temporary resources.
- Promoting successfully validated images for subsequent deployments.

We will also discuss security considerations, failure handling, execution visibility, and how this approach can be extended to automated instance replacement using AWS Auto Scaling Groups.

The goal is not simply to automate image creation, but to establish a reliable and repeatable process that reduces manual intervention while improving consistency and confidence in infrastructure deployments.

Attendees will leave with a practical approach they can adapt to their own AWS environments and image-building workflows.

## How to cite this talk

Pablo Gonzalez, "Building and Validating Golden AMIs: From Manual Tasks to Automated Pipelines", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Pablo_Gonzalez_golden_amis_pipelines
