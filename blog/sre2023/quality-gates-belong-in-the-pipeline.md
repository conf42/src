# Quality gates are a speed feature, not a checklist

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/quality-gates-belong-in-the-pipeline

In short: Craig Risi (REPL Group, Part of Accenture) at Conf42 Site Reliability Engineering 2023 on automated quality gates that let CI pipelines say no fast

Most teams treat quality control as the slow bit at the end of a sprint, where testers get two days to do two weeks of work. At Conf42 Site Reliability Engineering 2023, Craig Risi, QA Architect and Senior Manager at REPL Group, Part of Accenture, argued the opposite: move those checks into the CI/CD pipeline as automated quality gates, and they stop slowing you down and start speeding you up.

Risi, who also wrote the book Quality by Design, spends a good third of the talk on software design before he touches a pipeline. That is deliberate, and it is the part most CI talks skip.

## What is a quality gate, in pipeline terms?

He describes it as a change control with entry and exit criteria: a stage is not allowed to pass the ball to the next stage until certain measures are met. The twist is that nobody signs it off by hand. "What I want to talk about now is really something that can actually be driven by your CI CD pipelines," Craig Risi said at Conf42 Site Reliability Engineering 2023.

His reasons for bothering: acceptance criteria get measured automatically, the shift-left mindset gets enforced rather than preached, and the late-cycle crunch shrinks because fewer defects reach the testers in the first place. He also likes gates for the boring human failure: a known major bug forgotten on release day.

## Why does he start with architecture?

Because you cannot gate what you cannot test. His building blocks come before any YAML: clear completion criteria, a testable architecture, a strong unit test base, automated integration tests, and small, frequent releases. His rule of thumb for testability is pointed. If you can't write unit tests that get a part of the system to 90 to 100% code coverage, there's a good chance the design needs rethinking.

He also pushes testers away from the instinct to test everything end to end. Long cross-service tests are slow and flaky, which is exactly what you don't want in a pipeline. Instead, isolate one system (its service, its database) and mock the dependencies, so teams working on system one and system two get fast feedback independently.

## What should the gates actually check?

His list of checks: build health, infrastructure health, test results, code coverage, security scans, service performance, and incident and issue management. The gate types follow the pipeline: setup and checkout, build, unit and CI tests, static analysis, environment readiness, pre- and post-deployment checks, automated integration tests, dynamic code analysis and non-functional tests.

A few of his concrete targets and opinions:

- **100% unit test pass rate with 90% code coverage**, counting statement, branch and decision coverage, not just one of them. Coverage is a poor metric only when used alone, he argues.
- **Security scans from the first commit.** He describes projects that added scanning three or four months in and found big failures in code written at the very start.
- **Service performance in unit tests.** A test that used to finish in milliseconds and now takes 10 to 20 seconds is a gate failure, not a curiosity.
- **Smoke tests right after deployment.** If the basic checks fail, don't run the rest; downstream results will be noisy anyway.
- **Load tests rarely.** He would not run load tests on every pipeline run, because loading a shared system disrupts other teams; run them for big changes.
- **Issue tracker as a gate.** With traceability in place, a major open bug against code in the release can stop the deployment.

## What does it look like in code?

The examples are in Azure DevOps YAML, though he says the same works in GitLab or Jenkins. Pre-deploy jobs run shell scripts that check the server and database are up; post-deploy jobs run smoke tests. A coverage task uses Cobertura with a target of 90 and a required pass rate of 100, and a scan step reads the critical, high, medium and low findings and stops the build if anything severe appears. His point is that the YAML is the easy bit; getting the processes and test design right is the work.

## And after the gate fails?

The closing section is about observability for the pipeline itself. Unit test output, integration results, scan reports and performance data usually land in different places. Collect them into one location through APIs, add alerting and dashboards, and you can ask useful questions, such as which gate failed most often across a thousand pipeline runs this month, and whether the gate is too strict or the team is doing something wrong. Keep a data retention policy too; years of CI data are rarely worth keeping.

## Who should watch

QA leads and developers building their first serious pipeline, and SREs who inherit pipelines that pass everything. It is a broad overview rather than a close study of any one tool, and it is honest about legacy systems: gates still work on big applications, they just look different.

## Related Conf42 talks

- Tanya Janca on [DAST in CI/CD](https://www.conf42.com/DevSecOps_2022_Tanya_Janca_dast_cicd) at Conf42 DevSecOps 2022.
- Rafa Leszko on [mutation testing with PIT](https://www.conf42.com/Enterprise_Software_2021_Rafa_Leszko_mutation_testing_pit) at Conf42 Enterprise Software 2021.
- Joe Skeen on [learning to love unit testing](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing) at Conf42 DevOps 2024.

[Watch Craig Risi's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Craig_Risi_automated_quality_gates_ci_pipelines)

[Watch the talk on YouTube](https://youtu.be/cBcmk1sn0vw).

## Watch the talk

[Building Automated Quality Gates into your CI pipelines](https://www.conf42.com/Site_Reliability_Engineering_2023_Craig_Risi_automated_quality_gates_ci_pipelines) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
