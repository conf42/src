# One open source scanner, three places to catch the hard-coded password

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/horusec-sast-cli-vscode-github-actions

In short: Filipi Pires (Talkdesk) at Conf42 Site Reliability Engineering 2021 on running the open source Horusec SAST scanner from the CLI, VS Code and GitHub Actions

The cheapest place to find a password in clear text is before it leaves the developer's laptop. At Conf42 Site Reliability Engineering 2021, Filipi Pires, Principal Security Engineer at Talkdesk, gives a demo-heavy tour of Horusec, an open source static analysis tool, and runs the same scan three ways: from the command line, inside VS Code, and as a GitHub Actions gate that fails the build when it finds something.

## SAST, DAST, IAST: which one runs where?

He starts by putting everyone on the same page. SAST, static application security testing, reads source code (or bytecode and binaries) before anything reaches production, as part of a secure software development lifecycle. DAST tests exposed interfaces from the outside, so it needs a published URL or a running binary. IAST combines the two, and SCA and container scanning fill in more gaps. This talk lives entirely on the SAST side.

## What does Horusec actually check?

Horusec, maintained by the Brazilian company ZUP Innovation where Pires used to work, does three kinds of analysis: static analysis of the code itself, leak detection (credentials, private keys, hard-coded passwords, including in Git history), and a dependency audit for vulnerable third-party libraries. His list of supported targets runs from C#, Java, Kotlin, Python, Ruby and Go to JavaScript, JSON and shell, plus Terraform and Kubernetes files.

The detail worth noticing is that Horusec is an orchestrator of engines, not one engine. The demo output shows findings from Horusec's own engine next to Bandit for Python and a Go engine, all in one report. Filipi Pires said at Conf42 Site Reliability Engineering 2021: "From my perspective, it's pretty nice because you can combine all those engines."

## How does the CLI demo go?

The install is a curl of a binary moved into the local bin. `horusec start` scans the current directory; `-p` points it at another project path, `-a` takes an authorisation token to ship results to the Horusec web manager, and `-o` changes the output format, for example for SonarQube. He positions the two as complementary: SonarQube for code quality, Horusec for security, since it was built by a security team.

His demo repository on GitHub (deliberately vulnerable code in Go, Java, Node.js and Python, free to reuse) produced ten findings: one critical, two high, three medium and four low. The critical one is the classic, a hard-coded password in a Python file, reported with the file, line and a link to CWE-798. A Java file gets flagged for an insecure random number generator, and a JavaScript file for passing input to a shell. He makes a good point about the CWE links: for developers without a security person nearby, the MITRE pages are a free course in why the finding matters and how to mitigate it.

## And inside the editor and the pipeline?

The VS Code extension runs the same analysis and puts the finding on the offending line, with the same CWE reference on hover. He notes a normal scan takes 30 to 40 seconds, slower in his demo only because he was streaming from a virtual machine.

The pipeline step is the payoff. A GitHub Actions workflow installs Horusec with curl and runs the start command with `-e true`, which makes the job return exit code 1 when vulnerabilities are found. He pushes the workflow, the job runs in about a minute, finds the same clear-text password, and breaks the build. The documentation also covers CircleCI, Jenkins, Azure DevOps, GitLab CI and AWS CodeBuild, plus a Docker image.

## Who should watch

Developers and SREs who want a first, free security gate in their pipeline, and anyone who has never seen a SAST tool run end to end. It is an introductory demo with a strong accent on getting started; it does not cover tuning false positives or the web manager in depth.

## Related Conf42 talks

- Filipi Pires on [identifying vulnerabilities in your project](https://www.conf42.com/DevSecOps_2021_Filipi_Pires_identification_of_vulnerabilities_in_your_project) at Conf42 DevSecOps 2021.
- Safeer C M on [open source SAST with Semgrep](https://www.conf42.com/DevSecOps_2025_Safeer_C_M_sast_open_source_semgrep).
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions).

[Watch Filipi Pires's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Filipi_Pires_safe_code_development_path_Opensource_tools)

[Watch the talk on YouTube](https://youtu.be/c74D17JsWTc).

## Watch the talk

[Keep your code safe during the development path using Opensource tools](https://www.conf42.com/Site_Reliability_Engineering_2021_Filipi_Pires_safe_code_development_path_Opensource_tools) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
