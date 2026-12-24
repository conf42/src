# Wrap the secret scanner, then send its findings to the backlog

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/wrap-the-scanner-ship-findings-to-backlog

In short: Audrey Long (Microsoft) at Conf42 DevSecOps 2022 on wrapping Yelp's detect-secrets for Azure DevOps and turning scan results into backlog bugs

When security engineers make up around 1% of an organisation, the only security that scales is the kind developers can drop into a pipeline without reading a manual. At Conf42 DevSecOps 2022, Audrey Long, Senior Security Software Engineer in Microsoft's Commercial Software Engineering group, shows how her team wrapped Yelp's open source detect-secrets scanner as an Azure DevOps extension, with simple inputs, an allow list for false positives and findings that land in the backlog as bugs.

She is clear that the tool is an example, not the product. As Long said at Conf42 DevSecOps 2022, "I'm not trying to sell you a tool here. Instead I'm trying to sell you an idea".

## What goes wrong without it?

Her list of common missteps is the usual rogues' gallery, each with a reason it matters. Stored test passwords teach an attacker your password structure. Secrets in open source repos show how the code works and where it breaks. Default and reused passwords are rampant in IoT configuration files. And security tacked on at the end, rather than shifted left into requirements, is still the norm.

Her fix is an adversarial mindset: threat modelling to find the entry points, then countermeasures built into the DevSecOps pipeline, and above all tooling that is easy enough that developers actually use it.

## Is there one tool that covers it all?

No, and she says so plainly. Static analysis, dynamic analysis, infrastructure as code, credential scanning, container scanning and open source scanning each need their own tools, and new ones appear seemingly every week. So her team built a reusable, plug-and-play foundation for command-line scanners rather than betting on one.

The pipeline is the same for each tool: research which scanner fits the job, read the inputs from a configuration file, run the scanner CLI with a deliberately chosen configuration, convert its report into something the Azure DevOps dashboard can display, generate a readable report, and push findings into the Azure DevOps backlog. The configuration step gets her sharpest criticism of her own field: too many security engineers unbox a tool and let the default configuration do the job.

The backlog step is the one she calls novel, and it's the most useful idea in the talk. Pipelines break and nobody fixes them; a work item with a line-level finding attached is something a team actually schedules.

## What does the demo show?

The target is OWASP WebGoat, the deliberately vulnerable application she recommends to anyone evaluating security tools. It contains about 150 secrets, which makes it a good way to see what a scanner really catches. The extension's inputs are intentionally few: what to scan (the whole repo by default), a word list as an allow list to skip known false positives, and an option to report findings as warnings instead of failing the build. She makes a point of the naming too: allow list and disallow list, not the older terms.

The results show up in the Azure DevOps dashboard line by line, and from there one click creates a bug that appears in the backlog linked to the finding. At the time of the talk the extension was not yet publicly downloadable, with release promised soon.

## What's next for secret scanning?

Her forward look: better entropy engines that recognise strings resembling secrets, machine learning models to cut false positives, and secure-by-default pipelines, because she still meets strong engineering teams whose pipelines run no security checks at all. She also wants security research to be less siloed, with teams sharing the tooling and vulnerabilities they find.

## Who should watch

Security engineers supporting many development teams, and Azure DevOps shops that want credential scanning in the pipeline. The abstract mentions pre-commit hooks; the talk itself focuses on the pipeline extension and its architecture, so look elsewhere for hook setup.

## Related Conf42 talks

- Tanya Janca on [DAST in CI/CD](https://www.conf42.com/DevSecOps_2022_Tanya_Janca_dast_cicd) at the same event.
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at the same event.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions) at Conf42 DevOps 2023.

[Watch Audrey Long's talk](https://www.conf42.com/DevSecOps_2022_Audrey_Long_enemies_close_secrets_closer)

[Watch the talk on YouTube](https://youtu.be/4Beo1mTmFpA).

## Watch the talk

[Keep Your Enemies Close and Your Secrets Closer](https://www.conf42.com/DevSecOps_2022_Audrey_Long_enemies_close_secrets_closer) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
