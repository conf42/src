# Many clients, many IPs, one GitHub Actions matrix of Gatling runs

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/gatling-load-tests-from-parallel-github-runners

In short: Kaye Alvarado (Asurion) at Conf42 DevOps 2024 on load testing from many client IPs by running Gatling in parallel GitHub Actions runners

A load test from one machine tells you how your platform treats one very enthusiastic client. Real traffic comes from many clients with many IP addresses. At Conf42 DevOps 2024, Kaye Alvarado, DevOps Engineer at Asurion, showed [the low-ceremony fix her team used](https://www.conf42.com/DevOps_2024_Kaye_Alvarado_loadtesting_pipeline): write the load test as code in Gatling, then trigger the same workflow in parallel on several GitHub Actions runners, each with its own IP.

It's a short talk, and that's the point. The closing advice is to keep things simple, and the talk takes its own medicine.

## Why load test at all here?

Her team had migrated their platform to a more modern architecture and needed proof that the new sizing kept the availability of the old one. So they simulated real production traffic against an isolated non-production environment, pushing towards the system's upper limits.

## Why Gatling?

The selection criteria are the ones any DevOps team would write down: open source, ease of use and community, programming language, triggering from the command line, and reports. JMeter, Locust and Gatling all tick most boxes, so she's candid that it often comes down to what your developers already know. For them it was Gatling.

## What goes into the Gatling code?

A quick walk through the project layout:

- **`gatling.conf`** in the `conf` directory, where you point Gatling at your simulations and resources directories.
- **Resources**: feeder files with the values your scenarios use, such as credentials or sample data.
- **Simulations**: the tests themselves, traditionally Scala and now also Java. Variables fed from a map, an HTTP protocol config with common headers like `Accept` and `Content-Type`, a scenario that feeds credentials, calls the API and asserts the expected result, and a setup that injects users with open or closed injection profiles.

A shell script launches the Java program, and the run ends in Gatling's HTML report: successes versus failures, per-request response times, users over time against responses per second. Enough to tell whether the infrastructure needs tweaking.

## How do you get many IPs?

Put it in a pipeline. The code lives in GitHub; triggering the workflow in parallel spins up multiple GitHub runners, each with its own server IP, all sending traffic to the platform at once. "And that's it. That's the solution," Kaye Alvarado said at Conf42 DevOps 2024.

Four small problems needed solving to make it reusable:

1. **Pick a simulation without the interactive prompt**: set it in the Gatling config file, replaced in a workflow step.
2. **Reuse across environments**: the environment lives in the API domain, so a `sed` command rewrites it in the simulation code.
3. **Override auth headers** and 4. **override injection rates**: both become workflow inputs written into the load test code.

The workflow installs Java, runs the shell script, and uploads the HTML report as a GitHub artifact. Push it to a server, an email or a Slack message if you prefer.

## What should you watch out for?

Design tests to reach the breaking point, or close to it; start from a baseline scenario built on production data and adjust load between runs. Consider scheduled runs, with heavier traffic at peak times of day and lighter traffic off hours. And her personal preference: serverless wherever possible, to skip maintaining your own load generators.

## Who should watch

Teams who want a believable multi-client load test without standing up a distributed load-testing cluster, and anyone already on GitHub Actions. If you need tens of thousands of distinct source IPs or coordinated ramp-ups across runners, this approach won't stretch that far, and the talk doesn't claim it does. Her blog post on load test as code for non-coders, on Asurion's dev community, fills in the Gatling details.

## Related Conf42 talks

- Samir Akarioh on [load testing optimisation with Gatling](https://www.conf42.com/JavaScript_2024_Samir_Akarioh_61_loadtesting_optimization_gatling) at Conf42 JavaScript 2024.
- Adelina Simion and Andy Kuszyk on [load testing with F1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) at Conf42 Golang 2022.
- Hari Krishnan on [shift-left performance testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing) at Conf42 SRE 2021.

[Watch the talk on YouTube](https://youtu.be/Hm1Ygav56zw).

## Watch the talk

[Load Testing from Multiple Clients with a Pipeline](https://www.conf42.com/DevOps_2024_Kaye_Alvarado_loadtesting_pipeline) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
