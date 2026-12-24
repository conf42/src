# From one engineer to ten, with DevOps and 24/7 support in one team

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/devopssup-one-team-dev-ops-support

In short: Grzegorz Sztandera (MakoLab) at Conf42 DevSecOps 2023 on growing one ops team that covers DevOps, operations and 24/7 support by hiring for personality

Grzegorz Sztandera's first month running MakoLab's operations team went like this: he inherited three people, two resigned, and he was left with one engineer and a production system on 24/7 support. At Conf42 DevSecOps 2023, [Grzegorz Sztandera](https://www.conf42.com/DevSecOps_2023_Grzegorz_Sztandera_devopssup_extended_devops_one_team), Operations Manager at MakoLab, tells how that team grew to ten people in two years by combining DevOps, operations and ITIL-style support in one unit he calls DevOpsSup, and why he hired juniors for attitude rather than seniors for skills.

This is a management case study, not a security talk: no tooling deep dives, plenty of hard-won lessons for anyone building an ops team.

## What is DevOpsSup?

He splits the work into three parts. Dev is building: CI/CD, infrastructure as code, Python and Bash, service architecture. Ops is running what was built, or what the customer hands over, with monitoring, hypercare after deployments and predictive maintenance. Sup is ITIL processes: incidents, problems, change requests, log analysis and reports, around the clock on call.

The team sits between developers, QA and project management on one side and customers, third parties and end users on the other. On top of full engagements it offers a plug-in mode: join a project, do one job, switch off. His example is a customer with a hand-built AWS environment; the team optimised it, rewrote it in Terraform, deployed the new infrastructure and left.

## How do you grow a team from one to ten?

Mostly juniors and regular engineers, each with a different specialty (databases, IT processes, AWS, CI/CD), sharing common daily tasks. The database person is the ITIL person's expert and the other way round, so everyone learns from someone. The first year cost 1,162 overtime hours across the team, and he did over 100 a quarter himself.

The practices that made it work:

- **Onboarding by the newest joiner**: onboarding took three months, and the best guide turned out to be whoever joined last, since they remember what was confusing.
- **A DevOps bootcamp**: three months of AWS, Terraform, Jenkins and ITIL for people new to DevOps, then straight onto real production work.
- **Remote integration**: cameras on for every call, with no excuse, one-to-ones outside the office, and weekend trips to Polish cities.
- **Risk management**: of the risks he tracked, 20% were about people, 50% about quality and 30% about the customer or missing skills.

The reasoning behind hiring for personality: "we can learn everything, but we are not able to change our attitude as fast as we can learn the new technologies," Sztandera said at Conf42 DevSecOps 2023. Need it done today? Hire a senior. Building something to last? Give people room to learn.

## What did it deliver?

From one customer and one project in 2021 to seven customers and twelve projects by the end of 2022, eight of them running. Revenue from the first project more than doubled within a year, and the team's revenue grew more than 300% in two years.

For one product over two years: more than 200,000 processes a week, over 500 deployments, more than 400 defects found in logs before end users noticed, and over 1,000 incidents handled with an SLA above 99.5%. The team raised more than 600 incidents with other vendors, who managed about 95%. Their own monitoring spots problems after about a minute, against 10 to 15 minutes for the customer's alerts. On a health sector project, cloud cost optimisation cut bills by over 50%.

## The manager's calendar is a warning

The funniest slide is his calendar from a year or so earlier: six or seven meetings in parallel, one on the laptop and one on the phone, fine until someone asked him to speak. The fix was delegating the technical lead to the engineers and acting as a people leader first, business leader second. His summary: for the customer the team can be a one man army, "but inside we are not one man but one team army."

## Who should watch

Engineering managers building a combined DevOps and support team, especially with juniors and remote staff. Skip it if you came for security tooling.

## Related Conf42 talks

- Roman Zhukov on [fitting security into DevOps teams](https://www.conf42.com/DevSecOps_2022_Roman_Zhukov_fit_sec_into_devops_security_team) at Conf42 DevSecOps 2022.
- Stefania Chaplin on [people, processes and technologies](https://www.conf42.com/DevSecOps_2022_Stefania_Chaplin_people_processes_technologies).
- Kalyan Dhokte on [the role of SRE](https://www.conf42.com/DevSecOps_2022_Kalyan_Dhokte_role_of_sre).

[Watch the talk on YouTube](https://youtu.be/4wPq5EtcYE8).

## Watch the talk

[DevOpsSup - Extended DevOps approach within one, competency-diverse team](https://www.conf42.com/DevSecOps_2023_Grzegorz_Sztandera_devopssup_extended_devops_one_team) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
