# A TACO gives security, compliance and devs one language for pipelines

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/taco-common-language-for-pipeline-governance

In short: Peter Maddison (Xodiac) at Conf42 DevSecOps 2021 on TACO, a control model that turns regulated-bank governance into automated pipeline checks

In a bank, the thing slowing your delivery down is rarely the tooling; it is five departments using five vocabularies for the word safe. At Conf42 DevSecOps 2021, Peter Maddison, Managing Partner at Xodiac, presented TACO (Traceability, Access, Compliance, Operations), a set of pipeline controls he has used at several banks to give architecture, security, compliance and developers a shared definition of a good pipeline, and then automate it.

This is a people-and-process talk. There is no demo, and the main artefact is a spreadsheet of controls, which he offers to send to anyone who fills in his feedback form.

## Why do DevSecOps efforts stall?

His opening claim, backed by McKinsey and Boston Consulting Group research on failed transformations, is that efforts fail from a lack of clarity, not a lack of tools. Developers, testing, operations, security, compliance and architecture all want a safe delivery system, and all describe it differently. "You can have the best security team and the best delivery team and still fail at being able to deliver securely," Peter Maddison said at Conf42 DevSecOps 2021.

The symptoms will be familiar to anyone who has worked in a regulated shop. A delivery team asks which standard applies and gets pointed at a 300-page book that references 200 more. A technical review board leads to an architecture review board, and a decision on whether you may even try something takes three, six, nine or twelve months. His goal for security is to move "from this idea of being the department of no to the department of yes."

## Controls belong all along the pipe, not at the end

Using a generic pipeline from an IT Revolution white paper (source repository, build, dependency management, package, artifact repository, non-production and production deploy), he argues that controls only at the production gate cannot tell you how secure anything is. Linting and SCA at the repository, open source scanning in dependency management, SAST and DAST through the build: each stage feeds information back to the team.

Small batches matter for controls too. Peer review is a good control only if the change is small; a developer who submits every two weeks hands reviewers a few thousand lines and gets a rubber stamp.

Automated pipelines also make governance visible. At one bank his team started with the Hygieia dashboard, found that keeping it in step with every upgraded tool was a job in itself, and switched to pulling logs from each tool into their own dashboards. Those showed deployment frequency going from once every six months to once a month within six months, a number that helped adoption more than any audit report.

## What goes in the TACO?

The four groups, each with its own short list of controls:

- **Traceability**, identify what happens in the pipe: chain of custody (he has tagged everything back to a Jira ticket), test results visible to all, deployed version tracked, every change recorded.
- **Access**, secure the delivery process: source code managed, creator tracked and code signed, build once and deploy many with immutable artifacts, deployments by pipelines only.
- **Compliance**, validate the payload: peer review, code scanning, artifact scanning, data management.
- **Operations**, record and monitor: validate the target, validate quality, check it works, watch it live.

The model maps onto existing compliance frameworks as a straw man the organisation can adapt. His spreadsheet records, for every control, why it exists, what the control is, where its evidence is stored, what happens on pass and on fail, and who owns it. When a control fails, the build breaks and the result goes back to the team. He points to Capital One's published pipeline gates and Nationwide's lean controls, where control tickets land in the delivery team's backlog, as similar real-world sets.

## The paved road is an invitation

A standard pipeline with TACO built in becomes the easy button for teams that are struggling. Faster teams get the guidelines instead and can build their own, as long as the controls are there. In a company with 20,000 developers and every version of every tool, he notes, nobody reaches uniform compliance, so frameworks have to bend.

His advice for getting started: it is not about keeping audit off your back, start with one team or one value stream, and engage leaders on the conversation rather than the tooling. A new scanner that floods teams with false positives and never feeds back into their work adds reports, not safety. "Safety is about behavior, not just tools," Peter Maddison said at Conf42 DevSecOps 2021, adding that teams need to be able to admit mistakes without 300 approvals.

## Who should watch

Engineering leaders, platform teams and security people in banks, insurers or anywhere with an audit function, especially if you are the one translating regulation into pipeline steps. Hands-on engineers looking for tool configs can skip it.

## Related Conf42 talks

- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022.
- Chris Nesbitt-Smith on [policy as versioned code](https://www.conf42.com/Incident_Management_2022_Chris_NesbittSmith_policy_as_versioned_code) at Conf42 Incident Management 2022.
- Matt Jarvis on [continuous security in pipelines](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines) at Conf42 Cloud Native 2021.

[Watch Peter Maddison's talk](https://www.conf42.com/DevSecOps_2021_Peter_Maddison_securing_your_pipes_TACO)

[Watch the talk on YouTube](https://youtu.be/fAZy8Y5z1ec).

## Watch the talk

[Securing Your Pipes with a TACO](https://www.conf42.com/DevSecOps_2021_Peter_Maddison_securing_your_pipes_TACO) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
