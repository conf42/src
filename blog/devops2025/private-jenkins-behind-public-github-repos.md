# Wiring a private Jenkins to public GitHub repos without exposing it

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/private-jenkins-behind-public-github-repos

In short: Bianca Popu of Analog Devices at Conf42 DevOps 2025 on triggering a firewalled Jenkins from GitHub webhooks via ngrok and publishing sanitised results as Gists.

Your open-source repo lives on GitHub, but your build needs licensed tools, huge artifacts and real hardware, so it runs on a Jenkins box behind the corporate firewall. At Conf42 DevOps 2025, Bianca Popu, DevOps Software Engineer at Analog Devices, showed how her team connects the two: GitHub events trigger the private Jenkins through a tunnel, and results come back to every pull request without anyone outside ever touching the server.

It is a short, focused talk with a clear goal and two concrete problems, which is exactly how a CI design talk should be.

## Why not just use GitHub Actions?

Bianca answers the obvious question first. Cloud CI services are integrated and secure, but the product under test can rule them out: artifacts too big for the storage limits, third-party build or test tools that are large or need a paid licence, or builds too resource-hungry for hosted runners. Some teams simply prefer a self-hosted open-source platform, and she cites a 2023 JetBrains study naming Jenkins the most widely used CI system, which is why the talk centres on it.

The goal is to tie every build to a commit. Each push to main or a release branch, and each pull request, should trigger the pipelines for that exact commit, and the results should be visible to contributors and non-contributors alike.

## Problem one: GitHub cannot reach in

The firewall lets traffic out of the private network but not in, so a GitHub webhook pointed at the Jenkins server just disappears. Turning off the firewall is not an option, since it is the thing keeping private infrastructure private.

The fix is a web tunnel, and Bianca uses ngrok. The client runs on the Jenkins host and opens an encrypted tunnel from a local port to ngrok's servers, which forward webhook traffic to it, with end-to-end encryption so ngrok cannot read the payloads.

On the Jenkins side, three plugins do the interpreting:

- the **GitHub plugin**, endpoint `github-webhook`, for push events, so new commits;
- the **GitHub Pull Request Builder**, endpoint `ghprbhook`, for pull request and issue comment events (Bianca warns it has known vulnerabilities, so configure it carefully);
- the **Generic Webhook Trigger**, which accepts any HTTP request, more flexible but less GitHub-aware.

## Problem two: showing results without leaking the server

Posting a commit status from Jenkins is easy with the GitHub plugin. The catch is the reference URL behind the Details link on the check, which defaults to the Jenkins server's own address. That exposes your private IP to anyone browsing the repo. Pointing it at the ngrok URL instead forces visitors to either log in to Jenkins or get anonymous read access, and neither is acceptable.

Bianca's answer is pleasantly low-tech: process the results and publish them as a GitHub Gist. Gists render Markdown, so a post-build stage can turn console output into something readable by people who have never seen Jenkins, and the GitHub CLI can create them from a pipeline script. The essential step is sanitising the output first, so no credentials or secrets end up in a public Gist. The status check then links to the Gist, not the server.

Her example builds a repository with many projects and generates a Markdown table of per-project status, errors and warnings. One column even merges results from a second pipeline that runs each project on real hardware on a remote server, which is the subject of her colleague Stefan Raus's talk at the same event. She also recommends a dedicated bot account with read and write rights to post the statuses.

## What it buys you

Every commit carries its full test history, so finding the commit that broke things is a lookup, not an investigation. Every pull request is tested in the same controlled environment, which retires the "works on my computer" class of review argument, and reviewers and contributors see the same results.

## Who should watch

Teams with hardware-in-the-loop testing, licensed toolchains or oversized artifacts who still want a GitHub-native contributor experience. If your builds fit on hosted runners, this is still a useful lesson in how much a default URL can leak.

## Related Conf42 talks

- [Stefan Raus on test infrastructure for ARM and FPGA systems](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing), the hardware half of the same setup.
- [Mert Coskuner and Cenk Kalpakoglu on securing CI/CD runners](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners).
- [Marvin Collins Hosea on building secure, scalable webhooks](https://www.conf42.com/Golang_2023_Marvin_Collins_Hosea_building_secure_scalable_webhooks).

[Watch Bianca Popu's talk](https://www.conf42.com/DevOps_2025_Bianca_Popu_github_infrastructure_testing)

[Watch the talk on YouTube](https://youtu.be/78veUXTWPXs).

## Watch the talk

[Secure Integration of Private Testing Infrastructure with Public GitHub Repositories](https://www.conf42.com/DevOps_2025_Bianca_Popu_github_infrastructure_testing) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
