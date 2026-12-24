# Developers are the root cause, so build tools for the scary changes

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/turn-scary-changes-into-tools

In short: Elliott Clark (Batteries Included) at Conf42 Platform Engineering 2024 on turning incidents into platform tools and UI that keeps developers safe

The hardware will add one plus one more or less forever; it is the humans changing the software who cause the outages. At Conf42 Platform Engineering 2024, Elliott Clark, founder and CEO of Batteries Included, argues that when a change type keeps biting you, the platform answer is a tool that makes that change hard to get wrong, not one more unit test.

Clark has spent his career building systems for other engineers: C# tools and WPF at Microsoft, Apache HBase as an open source committer at Cloudera, then ads, developer efficiency and distributed data stores at Facebook. The talk distils what that taught him about where platforms let failures through.

## Who causes the incidents?

Platform goals pull against each other. You want software that stays maintainable, a short path from idea to production, reliability, and fast recovery when things break, and every metric or check you add to protect reliability feels like it slows the idea-to-production clock. Clark suggests settling the argument by looking at what actually goes wrong. "Developers are the root cause," Elliott Clark said at Conf42 Platform Engineering 2024. We are the ones who change the software.

He sorts what slips through into two buckets. Not understanding: you never fully grasped the business problem, the distributed system or the edge cases, or that an easier path existed ten choices ago. Not testing: no integration test, no proof that backups restore, no recent failover drill. The two feed each other, but he warns against reaching for "one more test" by reflex. If you are holding the tool upside down, unit tests written after the fact will not help.

## Anatomy of a green-checkmark outage

His worked example will feel familiar to anyone who has read a postmortem. A product team needs to write new data to an existing database. A junior-to-mid DevOps engineer helpfully adds a user to the database permissions and, thinking ahead, bumps production storage too, with the wrong units: a few trillion gigabytes instead of a few million bytes. Every test environment passes, because only production has that size setting. A reviewer sees green checks and approves. The deploy either jams the pipeline for everyone until someone reverts, or takes pods down.

Clark lists what went wrong, and almost none of it is the engineer's fault:

- Two unrelated changes rode in one PR, because paying the test-and-deploy toll once is easier than twice.
- The schema's units were not obvious: when one is needed, which one, when it applies.
- CI tested production-like environments, not production.
- Green checks were trusted over reading the diff, and reviewers were not YAML or platform experts, nor should they be.
- After the failure, nobody could tell which change to roll back.

## Build the tool, not the test

His fix: both changes were hard and scary, so make them neither. Build a UI that loads the YAML, knows the schema, validates the input and tests size changes in the right environment, and that class of incident cannot recur. Repeat for each scary change and you accumulate a set of tools shaped by real failures.

Not everything deserves a guardrail, and his mental model for where to draw the line is rock climbing. Bouldering a metre or three over a padded floor needs no harness; it would only slow you down. On a mountain face, which is to say in production, you want the harness even though every move gets more controlled.

## Four UI patterns that make platforms safer

He closes with patterns he has seen work:

1. **No modals where accuracy matters.** "When you see a pop up, your initial reaction is to try and make it go away." An "are you sure you want to delete this database?" dialog trains people to click through it. Use a full page and make them read and scroll.
2. **Move validation earlier.** A linter at edit time gets heeded; an error after the commit hook gets skipped, and skipped errors become tech debt.
3. **Show who changed what, when.** A combined change history speeds up debugging and teaches new developers how the platform behaves.
4. **Expose enough of the inner workings** that users trust the abstraction and never need to break through it.

## Who should watch

Platform teams deciding what to build next. Clark's habit of mining incidents for tool ideas is a ready-made backlog method. The talk ends with a short note that Batteries Included, a source-available infrastructure platform on Kubernetes, was about to come out of stealth; the rest is product-neutral. The abstract's promise of deployment pipelines and orchestration frameworks is covered mostly through this one incident story rather than a tour of tools.

## Related Conf42 talks

- Adam Furmanek on [database guardrails for developers](https://www.conf42.com/JavaScript_2023_Adam_Furmanek_database_guardrails) at Conf42 JavaScript 2023.
- George Hantzaras and Dan Mckean on [a self-service DBaaS for your internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform) at Conf42 Cloud Native 2023.
- Edidiong Asikpo on [closing the developer experience gap in Kubernetes](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap) at Conf42 Kube Native 2023.

[Watch Elliott Clark's talk](https://www.conf42.com/Platform_Engineering_2024_Elliott_Clark_automation_ui_excellence)

[Watch the talk on YouTube](https://youtu.be/7Q41zlz_8Io).

## Watch the talk

[Building Developer-Driven Platforms: Automation and UI Excellence](https://www.conf42.com/Platform_Engineering_2024_Elliott_Clark_automation_ui_excellence) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
