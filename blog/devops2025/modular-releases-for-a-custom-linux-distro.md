# Breaking a Linux distro release into packages that ship alone

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/modular-releases-for-a-custom-linux-distro

In short: Andreea Andrisan of Analog Devices at Conf42 DevOps 2025 on splitting Kuiper Linux releases into Debian packages, stable branches and GitHub Actions.

When one bug in one driver can hold up an entire operating system release, the release process is the bug. Andreea Andrisan, a DevOps engineer at Analog Devices, shows at Conf42 DevOps 2025 how her team reworked releases for ADI Kuiper Linux, the custom distribution that ships on the company's product evaluation boards with reference designs, device drivers and development utilities. The short version: they broke the monolith into independently released Debian packages and let users assemble the image they need.

## Why the old process was slow

In the old flow, every software component was built during image creation, which made builds long. Components were released only through the Kuiper image itself, so there was no modularity: a bug found in one component delayed all of them. Anyone who has watched a release train wait on its slowest carriage knows the feeling.

## A stabilisation branch per release

The first change was branching. Each core component now gets a next-stable branch cut from master. Master keeps taking features while next-stable is tested and hardened. Fixes often land in both. When next-stable is ready, a release branch or tag is created from it; bugs found in release testing produce a release patch. After the release, next-stable is overwritten from master to start the next cycle. Nothing exotic, but it separates ongoing development from shipping the release, which is exactly what the monolith could not do.

## Components as Debian packages

The bigger change was decomposition. Libraries, user-space tools, boot files and other components are now developed, tested and released on their own schedules. Each one produces a Debian package as its release artefact, uploaded to Analog Devices' Linux package repository. Using standard Debian tooling makes installing and rolling back individual pieces ordinary work for users instead of a reimage.

On top of that sits a modular configuration file. Users pick which tools go into their custom image and can pin component versions, so a project that needs a specific library version can declare it before the build. An extra script lets them add other compatible tools. The result is a lighter image with nothing in it the user did not ask for.

## Testing in a lookalike environment

Testing works at two levels. Each component is tested on its own. Then components are tested against the full system, with a twist: instead of the whole image, the team builds lighter Docker images derived from a Kuiper build image, carrying just the dependencies each component needs. That catches integration problems during development rather than at release time. Andreea points to two colleagues' talks at the same conference for the details of that infrastructure.

## CI moved to GitHub Actions

The team moved CI from Jenkins to GitHub Actions. Build logs are now public, and fresh images are generated and published on GitHub as soon as a commit merges into the Kuiper repository, so users do not wait for an official release. Build configurations grew too: from a single 32-bit full image to 64-bit support and both basic and full variants for each architecture. A pull request template and the CODEOWNERS feature round it out, so the right reviewers are assigned automatically.

## Who should watch

Anyone releasing embedded Linux, board support packages or any product that bundles many components into one artefact. It is a short, concrete talk with no vendor pitch.

## Related Conf42 talks

- [Advanced Test Harness Infrastructure for Validating ARM and FPGA-based Systems](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing) by Stefan Raus, one of the colleague talks Andreea recommends.
- [Secure Integration of Private Testing Infrastructure with Public GitHub Repositories](https://www.conf42.com/DevOps_2025_Bianca_Popu_github_infrastructure_testing) by Bianca Popu, the other one.
- [Going from Quarterly to Weekly Releases in a Small Startup Company](https://www.conf42.com/DevOps_2024_Daniel_Paulus_releases_weekly_small_startup) by Daniel Paulus tackles release cadence from the startup side.

[Watch Andreea Andrisan's talk](https://www.conf42.com/DevOps_2025_Andreea_Andrisan_linux_distro_release)

[Watch the talk on YouTube](https://youtu.be/7xD0KlXH8kQ).

## Watch the talk

[Refining the Release Strategy of a Custom Linux Distro](https://www.conf42.com/DevOps_2025_Andreea_Andrisan_linux_distro_release) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
