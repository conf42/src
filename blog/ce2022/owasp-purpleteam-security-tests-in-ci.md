# Red teaming finds 35 bugs, fixes five, and bills you $64,000

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/owasp-purpleteam-security-tests-in-ci

In short: Kim Carter (BinaryMist) at Conf42 Chaos Engineering 2022 on OWASP PurpleTeam, security regression tests that run in your build pipeline

Security defects are cheapest when you find them the day you write them, and most teams find them months later in a two-week pentest. At Conf42 Chaos Engineering 2022, Kim Carter, Lead Security Engineer at BinaryMist, shows OWASP PurpleTeam, a developer-focused security regression testing CLI and backend that sits in your build pipeline and tests web applications and APIs as you build them.

It's the creator's own tour: the architecture, the setup, and a full test run against a deliberately vulnerable app.

## What does late security testing really cost?

The economics carry the talk, and he attributes the figures to statistics collected in his book series, Holistic Info-Sec for Web Developers. A typical six-month project for a small to medium web app or API gets a red teaming engagement of about two weeks at roughly $20,000 a week, so about $40,000. It typically finds five critical, ten high, ten medium and ten low severity bugs. The business fixes only the five criticals, and by now each costs more than 15 times what it would have when introduced: five bugs, times 15, times $320 (about two developer hours) is $24,000.

Kim Carter said at Conf42 Chaos Engineering 2022 that "this is too expensive, it's too late, and too many bugs are left unfixed". PurpleTeam's pitch is to move that discovery into the pipeline, with reports that show how to reproduce each attack and tips on not introducing the same class of bug again.

## How is it built?

The CLI is the front end. Headless in a pipeline, or with a terminal UI when run by hand, it sends a job file to the backend. The job file is where the build user configures test sessions without writing tests, including alert thresholds per tester that decide whether a run passes.

Behind it, a Node.js orchestrator dispatches work to three testers: an application tester, a TLS tester (in production for months by then) and a server tester that was not yet implemented, with Nikto planned. The app tester spins up one set of OWASP ZAP and Selenium containers per test session, launched by Lambda functions (SAM CLI locally, Lambda and ECS in the cloud), and tears them down afterwards. Testers groom their feedback and publish it to Redis; the orchestrator relays it to the CLI by long polling or server-sent events, configurable, with little practical difference between them.

Locally you set up the Docker network, the Lambda functions, the stage-two containers, the orchestrator, the testers and firewall rules. In the cloud you install the CLI, configure it and write a job file.

## Watching a run fail, on purpose

The demo runs against OWASP NodeGoat, brought up with clean state by the PurpleTeam infrastructure-as-code system-under-test project. Two app test sessions (a low-privilege user hitting the profile route, an admin user hitting profile then memos) and one TLS session run in parallel. Donut meters show progress per tester, a running statistics panel shows bug counts against thresholds, and a new bugs counter shows anything above the threshold.

All three sessions fail because defect counts exceed their alert thresholds, which is exactly what the tool is for. The outcomes archive holds HTML and Markdown reports from ZAP, CSV, JSON and HTML from the TLS emissary testssl.sh, and NDJSON results from Cucumber. Alert thresholds are the brownfield trick: an app with known defects can still pass while new ones fail the build.

## A four-year side project, given away

The backstory is honest. PurpleTeam grew from a proof of concept in the book, mostly built seven days a week as a second full-time job. He donated the local version to OWASP in Q1 2021, launched the cloud version commercially in Q4 2021, couldn't get the publicity to make it viable, and donated the cloud SaaS to OWASP in Q1 2022. He invites contributors and offers mentoring for those who want to learn security by building it.

## Who should watch

Developers and DevSecOps engineers who want automated security regression tests in CI, especially Node.js shops. It's a dense walkthrough of one open-source tool rather than a general security talk.

## Related Conf42 talks

- Aaron Rinehart and David Lavezzo on [cyber chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering) at Conf42 Chaos Engineering 2021.
- Swapnil Deshmukh on [shifting up the security feedback loop](https://www.conf42.com/Chaos_Engineering_2021_Swapnil_Deshmukh_shift_up_security_feedback_loop) at Conf42 Chaos Engineering 2021.
- Feross Aboukhadijeh on [what's in your node_modules folder](https://www.conf42.com/Chaos_Engineering_2022_Feross_Aboukhadijeh_your_node_modules_folder), from the same event.

[Watch Kim Carter's talk](https://www.conf42.com/Chaos_Engineering_2022_Kim_Carter_owasp_purpleteam)

[Watch the talk on YouTube](https://youtu.be/ELSwfpQ6o48).

## Watch the talk

[Purple Teaming with OWASP PurpleTeam](https://www.conf42.com/Chaos_Engineering_2022_Kim_Carter_owasp_purpleteam) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
