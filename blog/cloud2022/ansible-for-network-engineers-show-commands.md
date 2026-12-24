# Start network automation with Ansible by automating your show commands

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/ansible-for-network-engineers-show-commands

In short: Jason Belk (Cisco) at Conf42 Cloud Native 2022 on Ansible for network engineers, from inventory and Jinja2 templates to pre and post change checks

You don't have to hand your next change window to a robot to get value from automation. At Conf42 Cloud Native 2022, Jason Belk, Senior Technical Advocate in Cisco's learning and certifications organisation, makes the case that network engineers should start with Ansible by scripting what they already do (pushing a few config lines, running verification commands) and then demos it against a Cisco IOS XE sandbox router.

## Why Ansible, for network people?

Ansible is a free, open source command line tool for runbook-style automation, owned by Red Hat and used for more than ten years across compute, cloud and storage. It keeps no state database: each run loads your inventory and variables, connects to the devices and does the work. Your compute and storage colleagues are probably using it already, which can mean existing licences and in-house help.

His real argument is about adoption. Playbooks are easy to read and share, so you can borrow other people's. You can begin with the exact lines from your change request, let it run your verification commands on 30 devices at once and save the output, and still make the change by hand. "So that way you can start having automation trickle into your existing workflows," Jason Belk said at Conf42 Cloud Native 2022. Templating comes later, once you trust it.

## The building blocks

- **Inventory**: INI or YAML, listing devices and groups (for example an IOS XE group) with connection details. He uses plain-text credentials for the demo and points out you would not in production.
- **Playbooks**: ordered tasks run against hosts or groups. Each task checks whether the configuration is present and only pushes it if not.
- **Modules**: the workhorses inside tasks, over 750 of them, from IOS configuration to Webex Teams, Slack and ServiceNow.
- **ansible.cfg**: defaults such as the inventory location, custom module paths or turning off host key checking in a lab.
- **Templates and variables**: copy a running config, swap the values that change (interface name, IP, subnet, description) for Jinja2 variables kept in YAML per device, group or region, and loop over lists. This is where he says productivity takes off.
- **Facts**: unless you switch them off, Ansible parses the running config and operational data into standard variables at runtime, such as OS version or serial number, for reports and decisions.

## What do the three demos do?

All run from VS Code against a Cisco DevNet sandbox IOS XE router.

1. **Configure interfaces**: the cli_config module renders a Jinja2 template with loopbacks 100 to 104, their descriptions and IPv4 addresses, and pushes them. He previews the render in TD4A, the Template Designer for Automation, a tool built by someone at Red Hat. Run it a second time and Ansible reports changed=false: the config is already there, nothing sent.
2. **Build a report**: the ios_facts module gathers facts, prints the hostname and OS version, creates an outputs directory and fills a template with model, version, serial number and every interface.
3. **Pre and post checks**: before the change it runs show ip interface brief, show interfaces and show ip route and saves the output into a timestamped per-device directory. It makes the change, runs the same commands again, then a Linux diff shows exactly that loopbacks 100 to 104 appeared and came up. He resets the shared sandbox first with what he calls a good citizen playbook that removes the loopbacks again, which is a polite habit worth copying.

The abstract sums up the low-risk entry point well: start "even if it is just grabbing “show” commands to put into a file and view the differences between the state before and after your change."

## Who should watch

Network engineers who keep meaning to start with automation and don't know which tool to learn first. It is a 101 with working examples; if you already template your configs with Ansible, skip it. The code is on GitHub.

## Related Conf42 talks

- Tim Szigeti on [application networking security](https://www.conf42.com/Cloud_Native_2022_Tim_Szigeti_application_networking_security), from the same event.
- Imran Abdul on [SD-WAN networking automation](https://www.conf42.com/DevOps_2026_Imran_Abdul_sdwan_networking_automation) at Conf42 DevOps 2026.
- Jeleel Muibi on [Terraform and Ansible](https://www.conf42.com/Platform_Engineering_2026_Jeleel_Muibi_terraform_ansible_architecture) at Conf42 Platform Engineering 2026.

[Watch Jason Belk's talk](https://www.conf42.com/Cloud_Native_2022_Jason_Belk_ansible_network_engineers)

[Watch the talk on YouTube](https://youtu.be/AnX7sC01ut4).

## Watch the talk

[Introduction to Ansible for Network Engineers](https://www.conf42.com/Cloud_Native_2022_Jason_Belk_ansible_network_engineers) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
