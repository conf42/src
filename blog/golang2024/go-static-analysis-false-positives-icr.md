# gosec found nothing, SonarCloud found 206 things, and neither found the XSS

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/go-static-analysis-false-positives-icr

In short: Munawar Hafiz (OpenRefactory) at Conf42 Golang 2024 on the gaps in Go static analysis, tested with gosec, SonarCloud and OpenRefactory's iCR

Static analysis has two failure modes: it misses the bug that matters, or it buries it under hundreds that don't. Munawar Hafiz, CEO of OpenRefactory, spends his Conf42 Golang 2024 talk on both, then runs three tools against a Go codebase with two known security holes: Google's gosec, SonarCloud, and his own company's Intelligent Code Repair (iCR). This is a vendor talk, and the head-to-head is the vendor's own demo, but the setup is a useful template for evaluating any SAST tool.

## Why are static analysis tools struggling?

His opening numbers set the scene. Over 150 vulnerabilities land in the National Vulnerability Database every week. Munawar Hafiz said at Conf42 Golang 2024 that "research data has shown that existing static analysis tools detect only about 14% of all the bugs detected," and added: "The remaining 86% of the bugs are detected by pure luck." He puts typical false-positive rates at 50% to 90%, which means someone on the team triages nine non-bugs for every real one.

The third gap is fixing. Tools report; humans patch, and humans get it wrong under pressure. His example is Log4Shell: four fixes released in four days, the earlier ones not fully closing the hole.

## What iCR claims to do differently

iCR runs as a set of Docker containers: a web navigator that connects to GitHub, GitLab or Bitbucket, one analysis engine per language (Java, Python and Go), and a reviewer where you accept or reject findings and push accepted fixes to a temporary branch. He describes three building blocks: deep path-based static analysis, machine learning and generative AI (summarisation to understand context and cut false positives, generation to improve fixes), and code refactoring tech from his 20-plus years building rewriting tools.

The claims, all his: as low as 3% false positives on benchmarks, synthesised fixes for about half the detected bugs, and around 11% more developer productivity. The talk does not show the benchmark behind these, so treat them as vendor figures.

## The test: two known bugs in a real Go project

The interesting part is the experiment design. He takes Red Hat's Service Provider Integration Operator, about 20,000 lines of Go, and checks out an old version that still had two critical bugs later fixed upstream: a cross-site scripting issue and an open redirect. Any tool's job is to find those two.

- **gosec**, run with all rules, reports nothing. No triage burden, but no protection either: both holes stay open.
- **SonarCloud** reports 33 security bugs, 6 reliability bugs and 257 maintainability issues across the repo. Filtered to the Go code, that becomes 206 issues, none of them security: duplicated string literals, high cyclomatic complexity, empty functions.
- **iCR** reports two issues, the open redirect and the XSS, each with a taint trace from where untrusted input enters to where it is used. For the open redirect it has no fix. For the XSS it synthesises one that sanitises the input with the bluemonday library, import included.

His triage arithmetic: at ten minutes per finding, 200-odd reports cost a developer roughly 2,000 minutes before anyone fixes anything. He concedes these particular findings were benign enough to triage faster, but the point stands for noisier codebases.

## How much should you read into it?

One application, two bugs, chosen by the vendor, is a demo rather than a benchmark. It does show something real about Go tooling: a linter-style scanner and a code-quality platform answer different questions than a taint-tracking analyser, and a zero from gosec is not the same as zero vulnerabilities. If you evaluate tools yourself, his method is worth stealing: go back to a commit with known, later-fixed CVEs and see who finds them.

## Who should watch

Go teams choosing a security scanner, or living with one whose findings nobody reads any more. Expect a product walkthrough in the middle (a recorded demo of the iCR workflow on a Python project) and the Go comparison at the end.

## Related Conf42 talks

- Safeer C M on [open source SAST with Semgrep](https://www.conf42.com/DevSecOps_2025_Safeer_C_M_sast_open_source_semgrep).
- Joseph Hejderup on [static analysis for dependency tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools).
- Alessio Greggi on [generating seccomp profiles from Go tests](https://www.conf42.com/Golang_2024_Alessio_Greggi_secured_project_tests) at the same event.

[Watch Munawar Hafiz's talk](https://www.conf42.com/Golang_2024_Munawar_Hafiz_bridging_security_tool)

[Watch the talk on YouTube](https://youtu.be/CwFoTEZEZAY).

## Watch the talk

[Bridging the Security Tool Gap for Go](https://www.conf42.com/Golang_2024_Munawar_Hafiz_bridging_security_tool) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
