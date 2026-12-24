# Five ways to stop mashing retry on flaky tests

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/flaky-tests-five-strategies-buildkite

In short: Mike Morgan of Buildkite at Conf42 DevOps 2025 on finding, fixing and quarantining flaky tests, from atomic test design to clean CI environments.

If a test result can be changed by spamming the retry button, what is the test for? At Conf42 DevOps 2025, [Mike Morgan](https://www.conf42.com/DevOps_2025_Mike_Morgan_testing_flaky_strategies) of Buildkite, who heads its technical account management team, drew on four years of working with Buildkite's enterprise customers to lay out five strategies for flaky tests: identify them, design them out, stabilise the environment, use proper test tooling, and build a culture that fixes them.

It's a vendor talk in the honest sense. Morgan mentions Buildkite's ephemeral runners and its Test Engine product where they fit, says plainly that it isn't meant as a sales pitch, and keeps the advice tool-agnostic.

## Flaky costs confidence, time and money

His definition is the classic one: a test that sometimes passes and sometimes fails with no change to the code. In his anecdotal experience, order dependency, environment issues and resource constraints are the most common causes. The cost comes in three flavours. Developers stop trusting results, and the worst case is shipping something broken because a real failure looked like noise. Retries slow CI, and since he sees most build time spent running tests, flakiness makes the biggest time sink bigger. And every retry burns compute and engineer salary.

## Strategy one and two: find them, then design them out

To find flaky tests, look for intermittent failures without code changes, tests that pass locally and fail in CI, and results that depend on something non-deterministic like time of day. Rerun suspects many times on purpose. At scale, use tooling that aggregates results across builds, because your own CI runs give a blinkered view.

Design is where most flakiness is fixed. Morgan's atomic test has four properties: independent of other tests, tightly scoped, deterministic with static inputs and clean state, and fast. Integration and end-to-end tests can't be fully atomic but can borrow the principles: one integration point or one user journey each, clean state, mocks for third-party APIs. Respect the test pyramid, so that when something flaps there's little noise around it.

## Strategy three: a clean environment every time

A polluted workspace from a previous job, half-managed dependencies and under-resourced hosts all produce flaky behaviour. Ephemeral runners that are torn down after each job remove contamination, though they are only as good as their original configuration. His aside on Macs will resonate with anyone who has babysat a closet of Mac minis: great desktops, hard work as long-running headless CI runners.

Docker helps everywhere. He describes a well-known grocery delivery customer that runs every job in a fresh container built from the same base image it uses in production, and scans failed-job logs for known infrastructure error strings to route the failure either to the developer experience team or back to the app team. Tag infrastructure metrics by job ID so spikes can be correlated with failures.

## Strategy four and five: tooling and culture

Good test tooling integrates with CI so you can click from a failed build log to the test's history, shows reliability and duration trends, detects flaky tests, assigns them to an owner, and quarantines them so they stop blocking builds.

Culture closes the loop. Make unblocking others a priority: if you see a flaky test, say something. Treat quarantine as temporary, because a quarantined test leaves its feature untested. Swarm when everything goes red, but only as a break-glass move. And avoid knowledge silos by writing up and mobbing on hard debugging sessions. He admits Buildkite has flaky tests too, which is the most reassuring line in the talk.

## Who should watch

Developer experience and platform teams, CI owners, and any engineer who has configured an auto-retry and felt bad about it.

## Related Conf42 talks

- [Joe Skeen on falling in love with unit testing](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing) at Conf42 DevOps 2024
- [Ram Mohan Rao Chukka on using Kuttl to improve E2E testing](https://www.conf42.com/Kube_Native_2023_Ram_Mohan_Rao_Chukka_kuttl_improve_e2e_testing) at Conf42 Kube Native 2023
- [Tal Doron on "only tests left"](https://www.conf42.com/JavaScript_2021_Tal_Doron_only_tests_left) at Conf42 JavaScript 2021

[Watch Mike Morgan's talk](https://www.conf42.com/DevOps_2025_Mike_Morgan_testing_flaky_strategies)

[Watch the talk on YouTube](https://youtu.be/gO0KPdrT-eE).

## Watch the talk

[Tackling Flaky Tests: Strategies for Reliability in Continuous Testing](https://www.conf42.com/DevOps_2025_Mike_Morgan_testing_flaky_strategies) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
