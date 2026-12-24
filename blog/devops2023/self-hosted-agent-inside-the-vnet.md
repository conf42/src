# When security bans your temporary IP allow-list, move the build agent into the VNet

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/self-hosted-agent-inside-the-vnet

In short: Hong Bu (Microsoft) at Conf42 DevOps 2023 on why a customer forced a self-hosted Azure DevOps agent inside the VNet and how to build one

A Microsoft-hosted Azure DevOps agent lives on the public internet, and a customer's zero-trust security team will eventually notice. Hong Bu, Senior Program Manager at Microsoft, told that story at Conf42 DevOps 2023: a mid-project ban on her team's deployment workaround, a week of building a self-hosted agent pool inside the customer's virtual network, and a recorded demo of both the workaround and the fix.

Her first takeaway: security is the first thing to consider in a project, not the last.

## Why the hosted agent couldn't deploy

The customer ran an Azure web app in front of resources inside a VNet. Deployments to an App Service go through its SCM site, the engine behind App Service deployments, and the customer had locked the SCM site so only requests from their virtual network were allowed. The Microsoft-hosted agent running the team's pipelines sits on the public network by design, so deployments failed with an IP-forbidden error.

The team had picked the hosted agent for good reasons: many ready-made VM images, pre-installed tools and runtime dependencies, and Microsoft maintains and patches it for you.

## The workaround that got a high-severity ticket

The first fix was simple. Every hosted agent run gets an IP address, so the pipeline added that IP to the SCM site's access rules for the deployment window and removed it afterwards. In the demo she does it by hand, then shows the practical version: a PowerShell script that fetches the agent's runtime IP, adds the rule and removes it after the deployment.

It worked, until the customer's security team, running regular scans, raised a high-severity ticket. Even a temporary allow rule for a public IP broke their zero-trust policy. She explained the short window and Microsoft's own protections; they answered that nobody could guarantee the agent wouldn't be attacked during that window. As she put it, "I know this is something that I cannot further negotiate."

## Building the self-hosted agent pool

The replacement was a self-hosted agent pool on a virtual machine scale set inside the same VNet, which the SCM site allows by default. The cost is that you own everything the hosted agent gave you for free, and you discover missing tools the slow way, when the pipeline fails on the new agent. The team split in two for a week: one half kept developing in their own subscription, the other built and tested the agent until every pipeline ran cleanly. They held the project timeline.

The demo walks through the steps:

1. Build a custom VM image with the tools your pipelines need (hers was about 8 GB). She recommends the GitHub actions/runner-images repository for step-by-step guidance.
2. Publish the image to an image gallery in Azure.
3. Create a virtual machine scale set from that image, inside the VNet that the SCM site allows.
4. In Azure DevOps project settings, add a new agent pool linked to the scale set. Its agents show up once the VMs are running.
5. Change the pool name in the pipeline YAML from the default hosted agent to the new pool, and rerun.

The scale set lets the pool scale in and out with the pipeline workload, which takes some of the sting out of running your own agents.

## Talk to the security team on day one

Her takeaways: cloud security is a shared responsibility, every organisation has its own requirements, and their security teams are busy, so start the conversation early. A self-hosted agent is more work than a hosted one, but it avoids big losses later. Her summary: "No pains no gains."

## Who should watch

Anyone running Azure DevOps against locked-down customer or enterprise networks, and program managers who want a concrete example of security requirements arriving late. If you already run self-hosted agents in a VNet, the demo will be familiar; the story is the useful part.

## Related Conf42 talks

- Karol Pieciukiewicz on [Azure DevOps private agents](https://www.conf42.com/DevOps_2024_Karol_Pieciukiewicz_azure_devops_private_agents) at Conf42 DevOps 2024.
- Greta Jocyte, also from Microsoft, on [why to put Sec in DevOps](https://www.conf42.com/DevOps_2023_Greta_Jocyte_put_sec_in_devops) at Conf42 DevOps 2023.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions), from the same event.

[Watch Hong Bu's talk](https://www.conf42.com/DevOps_2023_Hong_Bu_vnet_public_network)

[Watch the talk on YouTube](https://youtu.be/jSWvsZt0qNA).

## Watch the talk

[V-Net Vs. Public Network: How to Choose What's Right For You](https://www.conf42.com/DevOps_2023_Hong_Bu_vnet_public_network) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
