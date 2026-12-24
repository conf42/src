# Moving Java to the cloud needs a flight plan, with stops

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/java-architect-cloud-flight-plan

In short: Otavio Santana (Zup Innovation) at Conf42 Cloud Native 2022 on a staged flight plan for Java teams moving to the cloud, from first MVP to GitOps

Nobody flies from São Paulo to Japan without stops, and Otavio Santana thinks your Java estate shouldn't move to the cloud in one hop either. At Conf42 Cloud Native 2022, the Distinguished Software Engineer at Zup Innovation, Java Champion and Apache and Eclipse committer, laid out a survival guide for Java architects: a staged flight plan that takes a team from no cloud at all to an optimised, hybrid setup, one level at a time.

It's an architect's talk, not a coding one. Expect trade-offs, a maturity model and a reading list, not a demo.

## Why move at all?

He starts with the history: the Agile Manifesto in 2001, DevOps around 2010 putting operations into the loop, then security moving from reaction to prevention. The cloud fits that arc as delegation. His definition is short. Otavio Santana said at Conf42 Cloud Native 2022: "But to me cloud is basically somebody else's problem." The pizza-as-a-service analogy follows: on-premises is baking at home, IaaS hands off the hardware, PaaS (Heroku, Platform.sh) the operations too, and SaaS hands off everything.

What you want from all that delegation, in his framing, is faster innovation without hurting stability. He's candid that it rarely goes to plan: aim for Apollo, end up as Icarus.

## Cloud native means whatever your book says

The funniest section is his tour of definitions. Pivotal, the CNCF and several books all define cloud native differently, some as infrastructure, some as a whole philosophy of software development. His conclusion is that nobody agrees, and that is fine. His own working definition: "So to me cloud native is a set of good practice to optimize an application in the cloud through three steps, containers, orchestration and finally automation."

Every choice along the way is a trade-off between complexity, risk, cost and knowledge. SaaS costs more and carries less risk; IaaS is cheaper and leaves you with more details to handle. He leans on Fundamentals of Software Architecture here: everything is a trade-off.

## The flight plan, level by level

The core of the talk borrows from the Richardson maturity model for REST and applies it to cloud adoption. Each level answers three questions: where are we, where should we go next, how do we get there?

- **None**: no cloud yet. Learn the method first: build a small MVP, prepare it, take it to production, expand, optimise, then make it self-sustaining.
- **Initial**: measure risk and complexity before moving more. He recommends A Philosophy of Software Design, because complexity is where the risk hides.
- **Automation**: move the applications and make CI/CD the normal way of shipping, on whichever provider you use.
- **Observable and modifiable**: infrastructure as code, then GitOps, with Git as the single source of truth for developers and operations. His example: upgrading from Java 11 to Java 17 is a pull request; CI runs, the merge deploys, and if production disagrees, a git revert takes you back. The old works-on-my-machine joke stops working once the machine is code.
- **Optimisation**: hybrid cloud, managed services where your team lacks the depth, and simplicity everywhere else.

## Don't copy Netflix

His microservices advice is the part to tape to the wall. Read the microservices books, he says, and notice that every one of them warns you that a monolith is sometimes the right call: "just because Netflix and Amazon are using it does not mean that you are Netflix and Amazon." Conway's law gets a mention too: the software follows the shape of the organisation. Beyond that, the classics: Effective Java by Joshua Bloch, domain-driven design, Clean Code and Clean Architecture by Robert C. Martin. Read them once, then read them twice.

## Who should watch

Java architects and tech leads planning a migration who want a framework for sequencing it. If you came for the DevSecOps material in the abstract, note that the recording is the Java cloud survival guide its title promises; security appears as one stop on the history tour rather than the topic.

## Related Conf42 talks

- Elder Moraes on [making Java code cloud native ready](https://www.conf42.com/Cloud_Native_2021_Elder_Moraes_java_code_cloud_native_ready) at Conf42 Cloud Native 2021.
- Lerna Ekmekcioglu on [moving from a monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws), at the same event.
- Jim Sheldon on [Terraform, GitOps and Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac).

[Watch Otavio Santana's talk](https://www.conf42.com/Cloud_Native_2022_Otavio_Santana_responsible_security_disaster)

[Watch the talk on YouTube](https://youtu.be/slHFc0RKSVk).

## Watch the talk

[Survival Guide for Java Architect in the Cloud Era](https://www.conf42.com/Cloud_Native_2022_Otavio_Santana_responsible_security_disaster) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
