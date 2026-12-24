# Modernize legacy apps from a portfolio analysis, not a hunch

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/legacy-modernization-portfolio-first

In short: Rajkumar Chindanuru of Tailored Brands at Conf42 Golang 2025 surveys cloud, containers, AI code analysis, low-code and microservices for legacy modernization.

The old system nobody wants to touch is usually the one paying the bills, which is exactly why nobody touches it. At Conf42 Golang 2025, Rajkumar Chindanuru, Senior Software Engineer at Tailored Brands, surveyed the main routes out of that trap for teams running IBM i, mainframe and similar legacy platforms, and his first rule was to analyse the whole application portfolio before choosing any of them.

This is a broad, research-driven overview with many statistics and no code. It is best treated as a map of the options and the questions to ask, rather than a playbook for any one migration.

## Why the legacy system survives

Rajkumar is sympathetic to the people keeping old systems alive. These applications still run critical day-to-day operations, and the fear of disrupting today's business is a perfectly rational reason to leave them alone. The cost shows up elsewhere: monolithic architectures and dated stacks that are hard to maintain and scale, security concerns, and a budget where most of the money goes to keeping things running rather than improving them.

He adds an industry lens that is easy to skip: healthcare, for example, has regulatory compliance and interoperability requirements that shape what modernization even has to deliver, and API-first integration is often the real goal.

## Route one: cloud and containers, after the assessment

For cloud migration and containerization, the message is to start with a thorough portfolio analysis; ad hoc migrations, he argues, rarely return their investment. From there the talk covers Kubernetes as the default orchestration layer, multi-cloud for disaster recovery and vendor leverage, container security as the top management concern, and the growing share of stateful workloads now run on Kubernetes, with data protection as the worry that follows.

## Route two: AI on the old code

The AI section is about understanding legacy code, not rewriting it with a chatbot. Rajkumar groups it into AI-driven code analysis to find technical debt, cognitive computing and NLP to extract business rules and turn unstructured legacy documentation into a knowledge base, performance prediction under different loads, test generation, and pattern recognition that spots redundant workflows. Decision support rounds it out: models that estimate which modernization pattern is likely to succeed for a given system.

He attributes the many percentages in this part to published research. They are useful for sizing the opportunity in a business case; your own pilot is the number to trust.

## Route three: low-code where it fits

Low-code and no-code platforms get a fair hearing: faster delivery for workflow automation and internal apps, adoption across financial services, healthcare, retail and manufacturing, and a reduced IT backlog. He is clear that governance, security frameworks and training decide whether these platforms help or create a new generation of shadow legacy.

## Route four: microservices and the service mesh

The final strategy is strategic decomposition: precise service boundaries guided by domain-driven design, a service mesh to manage inter-service communication, fault-tolerant patterns, and event sourcing for data consistency. Incremental transformation of the monolith, rather than a big-bang rewrite, is the pattern he favours.

## The balance at the end

His closing thought is the most useful line in the talk: you do not have to abandon a legacy system. Ask whether it still meets today's business needs, keep the stability it gives you, and modernize the parts that are holding you back, with the organization's culture and the people who work on the platform in mind.

## Who should watch

Engineering managers and architects building a modernization business case, and teams on IBM i or mainframe platforms looking for a structured list of options. Engineers who want migration mechanics, such as strangler patterns or data cutover, will need a more hands-on talk afterwards.

## Related talks

- [Rajkumar Chindanuru on AI-powered retail transformation of legacy systems](https://www.conf42.com/Machine_Learning_2025_Rajkumar_Chindanuru_modernization_legacy_decisions) at Conf42 Machine Learning 2025.
- [Richard Lees and Jorge Alvarez on monolith to microservices with AWS App2Container](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization) at Conf42 Cloud Native 2024.
- [Gil Zilberfeld on how to TDD in legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) at Conf42 Python 2022.

[Watch Rajkumar Chindanuru's talk](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/8EIfi3k5Ib0).

## Watch the talk

[Modernizing Legacy Applications: Cutting-Edge Strategies, Trends, and Practical Insights for the Future](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
