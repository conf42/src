# Debugging is broken by people and process before it is broken by tools

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/debugging-people-processes-tools

In short: Elinor Sapir (Rookout) at Conf42 Cloud Native 2023 on why classroom debugging fails in the cloud and how people, process and tools fix it

If a study is right that 75% of developer time goes on solving bugs, your team has a day and a quarter a week for new code. At Conf42 Cloud Native 2023, Elinor Sapir, Director of Solution Architecture and Partnerships at Rookout, uses that figure (credited to Coralogix) to argue that debugging deserves the attention we give to features, and that most of what holds it back is human, not technical. Her fix comes in three pillars: people, processes and tools.

It is a short talk, aimed more at engineering managers and team leads than at the person holding the debugger, and she says so by framing everything as what managers should focus on.

## Why is debugging so painful?

Sapir names three problems, drawn from working with teams from small startups to Fortune 500 companies.

**It is less fun.** Ask a room whether they would rather work on a bug or a feature and features win. "Our engineers often get less satisfaction from fixing broken things rather than creating new, shiny features," Elinor Sapir said at Conf42 Cloud Native 2023. Lower motivation means a slower workflow. People like new clothes more than getting old ones mended, too.

**It is stressful.** Serious bugs come with stakeholders, customer complaints and real consequences. She uses an XKCD strip where one developer asks another to look at a bug and gets back panic that it might be one of the ones proving the whole project is broken. Debugging can feel like Jenga.

**The tools do not fit.** She shows a debugging exercise that a top US engineering school gives first-year computer science students: confirm the input, step over, check the output. Fine for a local app you control. Useless for a cloud native production system you cannot recreate locally, or for code that behaves differently once it runs as a serverless function.

## People: market the bug

Her first suggestion is almost marketing. Do not hand out a bug with a defeated look; sell what is interesting about it, whether that is the challenge or the users it affects. A friend of hers prefers bugs to features because they are usually well defined, the challenge excites him, and he knows the fix matters to someone. Make the whole team own a bug rather than one unlucky developer. And create a safe space: managers should build trust with stakeholders and, when needed, keep product and business people from nagging the engineers doing the fix.

## Processes: adjust the backlog for real

When bugs come in, actually adjust the sprint commitment and the backlog, and tell everyone. Agree with the rest of the company on how bugs get prioritised; not everything needs fixing right away, and some things need not be fixed at all. And do the groundwork before a developer starts, just as nobody builds a house before the land has been surveyed: hand them all the information you have about the bug.

## Tools: a cloud native toolbox

Tools are the easiest place to see results. If your team ships serverless functions, give them a way to debug serverless functions. If a deployment takes two weeks, adding a log line and waiting two weeks for data is not a debugging strategy, so give them a way to debug live environments. Integrate the tools into daily work and train people with shared use cases, because nobody should be learning a tool at 3am while everything is on fire. Her closing rule: "Data is gold, but too much will weigh you down." Collect it where it makes sense and keep it accessible.

## Who should watch

Engineering managers and team leads whose bug backlog keeps losing to the roadmap. If you want a technical walkthrough of production debugging, pair it with the hands-on talks below.

## Related Conf42 talks

- Shai Almog on [debugging Kubernetes in production with kubectl debug](https://www.conf42.com/Cloud_Native_2023_Shai_Almog_debugging_containers_kubectl_debug_observabilit) at the same event.
- Finbar Fleming on [debugging errors in production](https://www.conf42.com/JavaScript_2022_Finbar_Fleming_debugging_errors_in_production).
- Pravar Agrawal on [debugging a cluster while on call](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pravar_Agrawal_debugging_cluster_oncall).

[Watch Elinor Sapir's talk](https://www.conf42.com/Cloud_Native_2023_Elinor_Sapir_debugging_debugging_differently)

[Watch the talk on YouTube](https://youtu.be/LldJx1tQfsA).

## Watch the talk

[Debugging debugging; why we must approach debugging differently](https://www.conf42.com/Cloud_Native_2023_Elinor_Sapir_debugging_debugging_differently) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
