# Azure Virtual Desktop in Terraform, with no public IP and two roles

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/avd-terraform-least-privilege-no-public-ip

In short: Carlos Solis Salazar (OZ) at Conf42 DevSecOps 2024 on deploying a secure, repeatable Azure Virtual Desktop with Terraform, from init to destroy

The terminal server is back, and this time it lives in a Terraform module. At [Conf42 DevSecOps 2024](https://www.conf42.com/DevSecOps_2024_Carlos_Solis_Salazar_azure_management_security), Carlos Solis Salazar, Senior Azure Solutions Architect at OZ and a Microsoft MVP, builds an Azure Virtual Desktop (AVD) environment from code, live: two session hosts, no public IPs, users who get exactly two roles, and a host failure that the user barely notices. The takeaway: once the whole environment is one codebase, the claim that QA doesn't match production stops being an argument anyone can win.

He opens with the question that started the talk: is there a way to build a secure, replicable infrastructure that meets specific standards? The rest of the session is his answer, half architecture tour, half demo.

## What does Microsoft run, and what's left for you?

AVD is Microsoft's virtual desktop infrastructure on Azure. He suggests it for users who must work from a controlled environment because of where they are, for reaching IoT environments through a terminal, and for teams spread across the world that need one secure place to work.

The split of duties matters for security. Microsoft runs the gateway, the web access, the connection broker, diagnostics and the licensing. You run the session hosts (Windows images, custom ones if you like), the applications on them, and the users, through a domain controller or Entra ID. Users connect from a browser on any HTML5 device, or from the Windows and Mac clients, and everything travels over HTTPS through the Microsoft-managed gateway. No firewall rules to write, no RDP port open to the internet.

## Where do the security layers sit?

He stacks them in order. First, identity: Entra ID authentication with conditional access that weighs the user's location, the device (known or new, phone or laptop), the application and the real-time risk, then lets the user in, demands MFA, or blocks. If you can't authenticate, you never see a desktop.

Then the hosts: Microsoft Defender for Endpoint on every session host for malware protection and behaviour monitoring, and either Active Directory Domain Services group policies or Microsoft Intune to manage them. Last, disaster recovery: replicate the session hosts to another Azure region, and in a regional outage users reconnect there with a bit more latency and little lost work.

## Why Terraform, in his case?

The motivation is refreshingly unglamorous. He was working with developers on Azure DevOps deployments, and the arguments kept coming: no access here, the QA configuration isn't the same as production. Once every environment came from the same code, that complaint stopped being possible. Drift detection does the rest: when someone edits a resource by hand in the portal, Terraform compares the state file, the live environment and the configuration, and shows exactly what changed and to which value. He could then fold a developer's manual fix in dev into the code for QA and production instead of guessing.

He walks the lifecycle: `init` reads the providers and modules (his own AVD module on top of the AzureRM provider) and downloads them; `plan` shows what would change; `apply` runs a plan and waits for an answer, where only yes counts; `destroy` tears the whole thing down in minutes. He builds complex test environments, uses them, and deletes them again within the hour.

"That is a cheaper way to, to have a complex environment," Carlos Solis Salazar said at Conf42 DevSecOps 2024.

## What's in the code?

The apply creates 25 blocks' worth of resources. A resource group, a virtual network and a network security group with fixed name suffixes so the naming convention never drifts. No public IP anywhere: every session goes through AVD. A workspace, a host pool with custom RDP properties (in the demo the clipboard is blocked both ways; microphone, camera and printer redirection are the same kind of switch) and an application group. A registration token, which must be valid for more than a day and less than a month. Then the session hosts: a count variable sets how many, and changing the number grows or shrinks the pool.

To skip building a domain, the VMs join Entra ID directly and register with the host pool through an extension. The security part is the one to copy: the code creates a security group for the users and grants only Desktop Virtualization User on the application group and Virtual Machine User Login on the hosts. No ticket asking which role a user is missing, ever again.

"I don't give them any other roles," Carlos Solis Salazar said at Conf42 DevSecOps 2024.

## Does it survive a dead host?

He stops one session host mid-session. The connection drops; he refreshes, logs in again and lands on host number two, with the portal flagging the stopped machine as unavailable. After restarting the VM he runs `terraform destroy`, which removes the VMs, network interfaces and the Entra ID join extension with one approval. The demo keeps its state file locally, which is fine for one architect; a team would want remote state before sharing that module.

## Who should watch

Azure administrators meeting AVD or Terraform for the first time, and anyone who wants a worked example of least-privilege role assignment in infrastructure code. It's an introductory, demo-driven talk, not a production hardening guide. He points to the AZ-140 learning path for AVD and the Terraform Associate certification as next steps.

## Related Conf42 talks

- Madhu Kumar Yeluri on [infrastructure as code best practices with Terraform](https://www.conf42.com/DevSecOps_2024_Madhu_Kumar_Yeluri_infrastructure_code_terraform) at the same event.
- Hila Fish on [Terraform practices, the good, the bad and the ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices).
- Pawel Piwosz on [security testing for Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates).

[Watch the talk on YouTube](https://youtu.be/Ka4E6WrjTTw).

## Watch the talk

[Azure Virtual Desktop with Terraform: Infrastructure as Code for a Secure Experience](https://www.conf42.com/DevSecOps_2024_Carlos_Solis_Salazar_azure_management_security) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
