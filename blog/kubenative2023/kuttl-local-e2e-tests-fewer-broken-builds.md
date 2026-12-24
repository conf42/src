# Run the end-to-end tests before CI does, with KUTTL and a kind cluster

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/kuttl-local-e2e-tests-fewer-broken-builds

In short: Ram Mohan Rao Chukka (JFrog) at Conf42 Kube Native 2023 on moving Kubernetes end-to-end tests to the laptop with KUTTL to cut broken builds

Ram Mohan Rao Chukka, Senior Software Engineer R&D at JFrog, answered the question every team lead eventually shouts across the office, who broke the build, at Conf42 Kube Native 2023. His answer: whoever pushed code whose end-to-end tests only ever ran on the remote CI server. The fix his team adopted is KUTTL, the KUbernetes Test TooL, which lets developers run the same Kubernetes end-to-end suite locally against a throwaway kind cluster before opening a pull request.

It is a practical talk with a live demo: the problem, the tool's three building blocks, and a suite that installs JFrog Artifactory four times and checks it came up.

## Why do end-to-end failures cost so much?

Because of the round trip. In the usual flow, a developer writes the feature and unit tests, pushes, opens a PR, and the end-to-end tests run on CI, sometimes for hours. If one fails, they dig through remote logs, fix, push again, wait again. Chukka says his team found most developers weren't running integration and end-to-end tests locally because the environments were too hard to set up and administer.

The broader goal is a development environment that is set up with a single click, lets you develop and test locally, and matches production, so a new joiner spends minutes rather than a day or two following wiki pages, and production bugs reproduce on a laptop. Local end-to-end testing is the missing piece: run the suite, fix with git commit --amend until it passes, then open the PR.

## What is KUTTL?

A toolkit from the KUDO project (kudobuilder on GitHub) for writing tests, mainly designed for Kubernetes operators and controllers but able to test any Kubernetes object declaratively. The appeal is that tests are YAML, not Go or Java code polling the API server. "So Kuttl provides a Yaml based declarative way of doing testing, which would mean you don't need to learn a new language," Ram Mohan Rao Chukka said at Conf42 Kube Native 2023.

Install it with Homebrew from the kudobuilder tap, as a kubectl plugin via krew, or as a Go library for API integration. It has three parts:

- **TestSuite**: the suite config. Set startKIND to true and KUTTL spins up a kind cluster on Docker Desktop for you; set it false to use an existing cluster. It holds the test directories, setup commands and a timeout (300 seconds in his example, after which the suite fails).
- **TestStep**: the actions, including arbitrary commands, so a Helm install or a shell script fits in.
- **Assert**: the state you expect. For a StatefulSet, readyReplicas: 1.

Tests can run in parallel; his example suite uses eight.

## What does the demo show?

kubectl kuttl test creates the kind cluster, runs the suite's setup (adding the JFrog Helm repo), then four tests that each install Artifactory, a stateful application, into a fresh namespace and assert the replica is ready. He watches it in K9s while it runs, which takes five to ten minutes. As each assertion passes, KUTTL deletes that test's namespace. At the end it emits a report in XML or JSON for CI, plus detailed console logs. Change the expected replica count to two and the failure says exactly what was expected and what it found.

A tip from the docs he shows: kind can preload images so repeated runs don't pull them every time. Beyond install tests, he notes KUTTL can assert on API responses too.

## Who should watch?

Teams shipping Helm charts or operators whose PRs keep failing in CI on things a local run would have caught, and anyone who has written a few hundred lines of Go just to check a pod became ready. If your end-to-end suite already runs locally in minutes, you are ahead of the talk.

## Related Conf42 talks

- Natalie Lunbeck on [end-to-end tests before merge](https://www.conf42.com/DevOps_2024_Natalie_Lunbeck_e2e_test_merge) at Conf42 DevOps 2024.
- Rohit Mishra on [how Kubernetes operators work](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.
- Julien Breux on [testing with Testcontainers](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) at Conf42 Golang 2024.

[Watch Ram Mohan Rao Chukka's talk](https://www.conf42.com/Kube_Native_2023_Ram_Mohan_Rao_Chukka_kuttl_improve_e2e_testing)

[Watch the talk on YouTube](https://youtu.be/XlSK2vC3cuk).

## Watch the talk

[Who broke the build? — Using Kuttl to improve E2E testing and release faster](https://www.conf42.com/Kube_Native_2023_Ram_Mohan_Rao_Chukka_kuttl_improve_e2e_testing) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
