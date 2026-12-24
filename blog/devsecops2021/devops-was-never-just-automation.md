# DevOps was never just automation, and cloud engineering says so again

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/devops-was-never-just-automation

In short: Matty Stratton (Pulumi) at Conf42 DevSecOps 2021 on cloud engineering as DevOps' CALMS principles applied to build, deploy and manage

DevOps got shrunk to one letter of its own acronym. At Conf42 DevSecOps 2021, Matty Stratton, Staff Developer Advocate at Pulumi and global chair of DevOpsDays, argues that cloud engineering is not a new movement but a way to take DevOps back: apply software engineering practice to infrastructure, applications and compliance alike, and keep all five CALMS principles in play instead of only the A.

## How did we get here?

He opens with a short history lesson. Paul Hammond and John Allspaw's Flickr talk at Velocity 2009 on ten deploys a day, the tweet from Andrew Clay Shafer that is the first known use of the word DevOps, and the birds-of-a-feather session on agile system administration that exactly one person attended: Patrick Debois, who went on to start DevOpsDays in Ghent. The name DevOps exists because agile system administration was too long for a conference. By the 10th-anniversary event in Ghent in 2019, the organiser-only day zero had more people in the room than the entire first DevOpsDays.

His point is that the talks from that first event could run at a conference today. We have been discussing the same ideas for over a decade.

## What is CALMS, and which part got lost?

CALMS is culture, automation, lean, measurement and sharing (John Willis and Damon Edwards proposed CAMS in 2010; Jez Humble added the L). Stratton insists the letters carry equal weight. Then he lists what the industry did with it instead: DevOps as automation, DevOps as Kubernetes, DevOps without culture (one enterprise voice once claimed culture was for yoghurt), and DevOps as something you can buy.

He is pragmatic about job titles, though. Matty Stratton said at Conf42 DevSecOps 2021: "most of the people who have the title DevOps engineer didn't give that title themselves."

His second reason for not fighting the title is better. Matty Stratton said at Conf42 DevSecOps 2021: "the title DevOps engineer gets you 20% to 30% more money. So go get paid."

The portmanteau problem gets its own slide of escalating names, from DevSecOps and BizDevOps to DevSecDBOpsOps and DevOpsDevOps. Words are hard, he concludes, and then offers more words.

## Build, deploy, manage, each through CALMS

Cloud engineering, as he defines it, means standard software engineering practices and tools across infrastructure, application development and compliance, to tame the complexity of the modern cloud. He splits the work into build, deploy and manage, and walks each one through all five CALMS letters.

**Build** is about shared services platforms and reusable infrastructure components written in ordinary programming languages, so teams inherit the whole ecosystem of IDEs and test tools. Culture here means focusing on your differentiator: unless you are a CI vendor, building pipelines is not what makes you special. He used to ask public sector customers whether they were the US Department of Continuous Delivery.

**Deploy** means the same way every time, and he means every time. If your process has a break-glass path for emergencies, that tells you two things: the process is too slow, and everything will become an emergency. Security is just another aspect of quality, so it belongs in the pipeline. And his favourite line on checklists: humans should define them, software should tick the boxes.

**Manage** is where DevSecOps lands. Treat policy like infrastructure, as code rather than prose in a PDF on a SharePoint you can't open, and check it both before and after deployment. Automated gates also beat audits that rely on a sysadmin remembering whether they did x, y and z every time. Matty Stratton said at Conf42 DevSecOps 2021: "policy as code is executable documentation of your policy."

## Who should watch

Anyone tired of arguing about what DevOps means, team leads trying to explain why a platform and a pipeline are not a culture, and security engineers who want policy treated like code. It is a principles talk with no product demo, despite the Pulumi badge. Pair it with your next reorganisation meeting.

## Related Conf42 talks

- Christopher Harrison on why to [change culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) at Conf42 DevOps 2023.
- Mike Guthrie on [the dark side of DevOps tooling](https://www.conf42.com/DevSecOps_2022_Mike_Guthrie_devops_tooling_dark_side) at Conf42 DevSecOps 2022.
- Adarsh Shah on [moving from IaC to environment as code](https://www.conf42.com/DevSecOps_2021_Adarsh_Shah_From_IaC_to_Environment_as_Code) at the same event.

[Watch Matty Stratton's talk](https://www.conf42.com/DevSecOps_2021_Matty_Stratton_From_DevOps_to_Cloud_Engineering)

[Watch the talk on YouTube](https://youtu.be/rqQdFKMYa8Y).

## Watch the talk

[The Journey From DevOps to Cloud Engineering](https://www.conf42.com/DevSecOps_2021_Matty_Stratton_From_DevOps_to_Cloud_Engineering) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
