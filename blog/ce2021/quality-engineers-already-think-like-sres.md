# Your QA team is already half an SRE team

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/quality-engineers-already-think-like-sres

In short: Reuben Rajan George (Accenture) at Conf42 Chaos Engineering 2021 on why quality engineers make natural SREs, from test observability to chaos tests

The people who spend all day asking what happens when this breaks already exist in most companies, and they sit in the QA team. Reuben Rajan George, Cloud Reliability Architect at Accenture with more than ten years in performance engineering, used a short lightning talk at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Reuben_Rajan_George_sre_quality_engineers) to argue that quality engineers are a ready-made SRE talent pool, and to map out the four areas where their work is heading.

He aims it at three audiences: quality engineers who want to move into SRE, quality engineers who have just been told they are doing SRE now, and product managers who want to point their existing QE people at operations work.

## Why do testers make good SREs?

His starting point is that the job title of tester undersells what the role became. "Modern day sdets, or in other words, software development engineers in testing, or in other words, quality engineers, are actually highly skilled automation engineers," George said at Conf42 Chaos Engineering 2021. They cover functional, performance, security, usability and accessibility validation, they write code, and they understand the system end to end from the user's side.

He sums up the mindset in three words: curiosity, adaptability and exploratory. Curiosity is the one that maps straight onto SRE. Someone who keeps asking why a task is done by hand every sprint is, in SRE vocabulary, hunting toil. The what-if scenarios testers are trained to write are, he points out, the basis of any hypothesis-based testing technique, which is a polite way of saying chaos experiments.

## Four places the work is going

The core of the talk is a list of four areas where testers "today and tomorrow" will spend their time.

**Autonomous functional validation.** Test frameworks that notice a new deployment, pick up changed environment variables and update their own test code. Testing the deployment templates themselves: spin up the CloudFormation or Terraform stack through the SDK, check the stack outputs, and fail the deployment if the integration test fails. Then tear the environment down after the run, so the whole thing stays automated.

**Test session observability.** Wire APM into lower environments so functional test runs also report performance regressions between builds: the number of database calls, calls between services, how long reads take. He admits the cost and licensing trade-off and notes that open source tools cover a lot of it. The payoff is that testers can trace latent failure chains through logs before they turn into outages.

**Test optimisation with analytics.** Statistics, NLP and machine learning to prune redundant scenarios, merge duplicate defects, prioritise and sequence test cases and improve coverage. The stated goal is to cut as much toil as possible.

**Continuous performance optimisation.** This is his own field, and where the talk gets most specific. Instead of a big performance test before release, frameworks keep tuning the configuration of applications, runtimes, databases and cloud environments, and study how those parameters interact. The skill set grows accordingly: JMeter and NeoLoad, monitoring with Prometheus and Splunk, plus Ansible, bash, APIs and dashboards as code.

## Where chaos engineering comes in

The last area, reliability evaluation, is the one closest to the conference theme. Quality engineers write scripts that verify resilience patterns actually work: circuit breaking, rate limiting, bulkheading, timeout handling and result caching, using libraries such as Hystrix or Resilience4j. They use FMEA to find single points of failure, test failover for multi-region deployments, check recovery playbooks end to end and run dry runs of failure scenarios.

Chaos testing itself gets two jobs: automating how failure scenarios are picked, created and injected in pre-production and production, and checking that the results match the expected behaviour. The failures he lists include network brownouts and instance failures, across every component and external dependency.

## Who should watch

It is a short talk, closer to a career map than a tutorial: no demo and no code. Watch it if you lead a QA team and wonder how to pitch them for SRE work, or if you are a performance engineer wondering which skills to learn next. Experienced chaos engineers will recognise most of the list, but it is a handy checklist to give a manager who still thinks testing ends at the UI.

## Related Conf42 talks

- Pablo Chacin on [shifting chaos testing left](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) at Conf42 Chaos Engineering 2023.
- Uma Mukkara on [continuous resilience](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience) at Conf42 Chaos Engineering 2023.
- Mikolaj Pawlikowski on [why chaos engineering should become boring](https://www.conf42.com/Chaos_Engineering_2021_Mikolaj_Pawlikowski_chaos_engineering_2021) at the same event.

[Watch Reuben Rajan George's talk](https://www.conf42.com/Chaos_Engineering_2021_Reuben_Rajan_George_sre_quality_engineers)

[Watch the talk on YouTube](https://youtu.be/urCJ53iqGSM).

## Watch the talk

[Role of Quality Engineers in SRE](https://www.conf42.com/Chaos_Engineering_2021_Reuben_Rajan_George_sre_quality_engineers) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
