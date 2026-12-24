# A DevSecOps program where the dashboards do the arguing

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/devsecops-program-show-dont-tell

In short: Evan Gertis (Inner Growth Training & Services) at Conf42 DevSecOps 2022 on building a DevSecOps program on scans, reports and weekly security reviews

Most security programs fail in the meeting, not the scanner. At Conf42 DevSecOps 2022, Evan Gertis, founder and CEO of Inner Growth Training & Services, describes how he took a mid-sized organisation from no security program to automated scanning, weekly security reviews and a SIEM, and his thesis is that reports, not arguments, are what move developers and managers.

His refrain, repeated at the end of nearly every section: "Real leaders show they don't tell," Gertis said at Conf42 DevSecOps 2022.

Fair warning on scope: the title promises a zero-trust pipeline, and zero trust gets a brief demo at the very end, where the pipeline is taken off the public internet behind a zero-trust client. The bulk of the talk is the program around it, delivered with a lot of motivational-speaker energy (you will be asked to clap and pound your chest).

## What are the five takeaways?

He opens with them, which is helpful:

1. Automated scanning removes manual labour.
2. Application security reviews increase accountability, but they need a security champion.
3. Vulnerability reports land better when backed by easy-to-read metrics, here from Veracode dashboards and JFrog Xray reports.
4. Penetration tests fill the gaps automated scanning misses.
5. Pen test results need systematic logging behind them.

His framing of the problem is the human one: "The weakest element in any process is the human," he says, so the process has to give people structure and a reason to own their fixes.

## Which tools did the pipeline use?

The stack is commercial and specific:

- **Veracode** for SAST, DAST, software composition analysis and container scanning, with a fix button that shows developers how to remediate each finding. One line in a bash script kicks off container scanning; at the end of his demo, 19 microservices were being monitored.
- **Burp Suite** for a manual pen-testing workflow that targets what SAST and DAST miss: proxy for reconnaissance, scanner for crawling and scoping, repeater for modified requests, intruder for automated attacks. He demonstrates SQL injection, repeatedly.
- **JFrog Xray** with Artifactory and a Jenkins pipeline: configure build info, publish it to Artifactory, scan, and stop vulnerable builds before production. Reports download as PDFs for the people who need them.
- **Elastic as a SIEM**, fed by CloudTrail and the Filebeat AWS module, with ALB access logs in S3, all deployed with Terraform. Compliance follows the free CIS Foundations Benchmark, which he recommends as a first project for a new security engineer building a program from scratch.

The logging closes a loop he likes: the SQL injection he pops with Burp shows up in the SIEM dashboards, so the pen test report has evidence behind it.

## What did the numbers look like?

He shows before-and-after figures from the organisation. A repository with over 254 Jackson Databind vulnerabilities had cleared them, and the others alongside them, after six months of the program. The organisation's Veracode score went from 58 to 94. One dashboard showed 1,675 vulnerabilities remaining with over 1,547 closed, and all the high-severity ones removed. The end state, in his telling, was a Veracode level three certification with automated remediation and full SIEM monitoring.

## How do the weekly reviews work?

This is the part worth stealing regardless of tooling. Application security reviews run weekly over Teams, Zoom or Hangouts, are recorded, and have minutes distributed before and after. Everyone reads the previous minutes and comes ready to answer the questions they own; there are five questions every member answers, drawn from leadership research he offers to share. Remediation work goes into a ticketing system automatically, so tickets carry enough detail for a developer to fix the issue without another meeting. His advice for the review itself: show the scan results and say nothing, and let the silence do the work.

## Who should watch

Security engineers asked to stand up a program from nothing at a mid-sized company, who want a concrete tool list and a meeting cadence to copy. If you came for zero-trust network architecture, this isn't that talk, and if motivational asides grate, keep a finger near the skip button.

## Related Conf42 talks

- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments), from the same event.
- Tanya Janca on [adding DAST to CI/CD](https://www.conf42.com/DevSecOps_2022_Tanya_Janca_dast_cicd) without slowing the pipeline down.
- Jon Peck on [securing the software factory](https://www.conf42.com/DevSecOps_2022_Jon_Peck_securing_software_factory).

[Watch Evan Gertis's talk](https://www.conf42.com/DevSecOps_2022_Evan_Gertis_implement_devsecops_pipeline_zerotrust)

[Watch the talk on YouTube](https://youtu.be/si5IgdpJy-U).

## Watch the talk

[How to implement a DevSecOps pipeline with zero-trust](https://www.conf42.com/DevSecOps_2022_Evan_Gertis_implement_devsecops_pipeline_zerotrust) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
