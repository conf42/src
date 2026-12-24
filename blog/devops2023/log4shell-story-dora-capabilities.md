# One Log4Shell weekend, two teams, and what DORA says about the gap

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/log4shell-story-dora-capabilities

In short: Nathen Harvey and Amanda Lewis (Google Cloud) at Conf42 DevOps 2023 on why capabilities like CI and loose coupling decide how a CVE weekend goes

The same CVE can cost one team a day and another team three weeks, and the difference is rarely heroics. At Conf42 DevOps 2023, Nathen Harvey and Amanda Lewis, both Developer Advocates at Google Cloud working on the DORA research program, skip the usual tour of the 2022 Accelerate State of DevOps report and act it out instead: a fictional Log4Shell incident, two teams in the same company, and the capabilities that separated them.

The framing is the report's own headline finding: context matters. So they tell a story, disclaimer for the lawyers included.

## What happened when Log4Shell landed?

It starts on Friday 10 December 2021, with a calendar full of coffee chats and holiday shopping. Harvey plays the incident commander who goes through all five stages of grief, from hearing about it on Twitter to declaring an incident, then reaches for an OODA loop: observe, orient, decide, act.

The orient step is where the first lesson lands. About 400 production applications were potentially affected. The punchline that SBOMs answered the question in two minutes is quickly withdrawn: they only had a good SBOM for one application, and it wasn't in production yet. Everything else meant calling in subject matter experts for the weekend, and it took until Monday morning to settle on the two most critical systems: the order management system (OMS) and the e-commerce front end.

## Why did the modern microservices site take the longest?

The website was the newer system, 27 microservices in 27 repositories, built by a vendor that was no longer engaged. "Ultimately, we paid for functionality, not knowledge or documentation," Nathen Harvey said at Conf42 DevOps 2023.

There was no automated build and no automated test suite. The team upgraded Log4j in one service, deployed to staging, and everything broke, because the services were tightly coupled. The feedback mechanism was refreshing the page: "500 was not the number of orders we received. Instead, it was the server error code that we got," Harvey said.

Then came the process. The fixes were ready on a Friday, which ran into the no-deploy-Fridays rule; the change approval board met only on Tuesdays and Thursdays, convened an emergency session on Monday, asked for more manual testing, and finally chose to hold everything until the Log4j releases settled. There were four of them, the last on 28 December. The slides put the website's numbers bluntly: lead time of one to two months, deployments once or twice a year, a change failure rate of about 50%, and 20+ days stuck at the CAB. The team ended up, in Harvey's word, crispy.

## And the legacy system?

The OMS was older, bigger and closer to a macroservice, but its team had spent two years going from quarterly to weekly releases. The components were loosely coupled, with automated builds and tests. On Monday the team upgraded Log4j in the first of three affected components, CI built the JAR, ran tests, deployed to a test environment, and the CAB rubber-stamped it. A test failed on the second component; the team swarmed the broken build, found a well-hidden bug, and shipped by Wednesday. The third component went out on Thursday. Slide figures: one-week lead time, 15% change failure rate, restore in under a day, four days at the CAB.

Both teams had a change approval board. Only one of them experienced it as an obstacle. Lewis mentions hearing of a team that took the CAB off the critical path, leaving it to handle only the unusual changes, and saw deployment frequency rise 800x.

## What does the DORA research add?

Lewis and Harvey then map the story onto the 2022 findings:

- **Delivery performance drives organisational performance only when operational performance is also high.** Reliability practices (targets, reviews, toil reduction, re-prioritising when targets are missed) follow a J-curve: early adopters may see setbacks before the gains arrive.
- **Technical capabilities build on one another.** Teams strong in practices like version control and loosely coupled architecture show 3.8 times higher organisational performance.
- **Supply chain security hinges on continuous integration.** Teams above average on both CI and security practices had the best organisational performance, and generative, high-trust cultures (per Westrum's typology) were more likely to adopt the security practices in the first place. Better security practices also lowered burnout.

The advice that follows is the opposite of a maturity model. "And in fact, there is no one size fits all roadmap or maturity model for you to follow," Harvey said at Conf42 DevOps 2023. Start from the outcome you want to improve, work back to the capability that's holding you back, invest there, and don't try to boil the ocean.

## Who should watch

Anyone who has to argue for CI, decoupling or a lighter change process with someone who controls the budget. The story makes the case better than a scatter plot does, and the OMS team's week is a useful target to point at. If you've already read the 2022 report closely, the new material is the narrative, not the data.

## Related Conf42 talks

- Christopher Harrison on why you need to [change culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools), also at Conf42 DevOps 2023.
- Ricardo Castro on [baking in reliability](https://www.conf42.com/DevOps_2023_Ricardo_Castro_baking_in_reliability).
- Julie Gunderson and Ana Margarita Medina on [not forgetting the humans](https://www.conf42.com/DevOps_2023_Julie_Gunderson_Ana_Margarita_Medina_dont_forget_humans).

[Watch Nathen Harvey and Amanda Lewis's talk](https://www.conf42.com/DevOps_2023_Nathen_Harvey_Amanda_Lewis_building_highperforming_teams)

[Watch the talk on YouTube](https://youtu.be/SDaTIFjgbCE).

## Watch the talk

[The State of DevOps - Capabilities for Building High-performing Technology Teams](https://www.conf42.com/DevOps_2023_Nathen_Harvey_Amanda_Lewis_building_highperforming_teams) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
