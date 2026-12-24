# The biggest base image ended up the safest container

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/ubuntu-beats-alpine-for-python-containers

In short: Martin Wimpress (Slim.ai) at Conf42 Site Reliability Engineering 2022 on container hardening, comparing base images by CVEs, and slimming a Python image

Smaller is safer, says the adage, and Martin Wimpress spent his Conf42 Site Reliability Engineering 2022 talk testing it. Wimpress, Senior Director of Developer Relations and Community at Slim.ai, built the same small Python Flask app on four base images, scanned each one, and found that Ubuntu 22.04, the largest of the four, had no critical or high vulnerabilities. After slimming it with the open-source DockerSlim, it came out within 5 MB of a slimmed Alpine image with zero known vulnerabilities.

It is a vendor talk (the analysis runs in Slim.ai's SaaS and Docker Desktop extension), but the practices and measurements hold up without the product. The title promises five practices; Wimpress admits at the end that he gave you more than five.

## The Dockerfile basics that matter for security

His starting Dockerfile already follows the usual rules: official base image, a work directory, layers ordered to minimise cache invalidation, files copied only when needed, an exposed port, an ENTRYPOINT for proper signal handling. Then the security-specific changes:

- **Run as nobody.** Without a USER line the app runs as root, and an attacker who gets in has the container and every tool shipped in it. The unprivileged nobody account exists in Debian, Ubuntu, RHEL, Alpine and distroless.
- **Pin the base image.** The latest tag means no single source of truth for your bill of materials and surprise major-version bumps. He pins to a specific distro and language version (python:3.9.13-slim-bullseye) and lets security scanning drive updates.
- **Do run apt-get upgrade.** The old advice was to avoid it. His point: vendors refresh base images under the same tag, but there can be days between a fix landing in the package repositories and the new image reaching the registry. On a pinned, stable base, upgrades are security and severe bug fixes only.
- **Watch the layer cache.** Docker reuses a cached layer if the command text hasn't changed, so your apt-get line keeps installing old packages after the distro has shipped fixes. Keep your normal build, and add a nightly rebuild with the pull and no-cache flags.
- **Skip recommended packages.** On Ubuntu, installing Python with the no-install-recommends option saved about 266 MB.

## What is actually in the image?

Scan every production image and generate SBOMs in the pipeline. For the talk he used docker scan (powered by Snyk) and docker sbom (powered by Syft), and mentions Trivy, Grype and Clair as alternatives worth trying.

"Knowing what's inside your container is critical to securing your software supply chain," Wimpress said at Conf42 Site Reliability Engineering 2022.

## Four base images, scanned

The regular python:3.9.13-bullseye image is 915 MB. With the app and its eleven pip dependencies, the slimmer candidates came to 62 MB on Alpine 3.15, 72 MB on distroless, 135 MB on python slim-bullseye and 139 MB on Ubuntu 22.04. The vulnerability counts don't follow the sizes:

- Alpine: 0.
- Ubuntu 22.04: 15, none critical or high.
- Distroless (Debian 11): 46, three critical and seven high, and with no apt-get inside, hard to patch.
- python slim-bullseye (Debian 11): 84, thirteen critical and three high, all in system packages.

Why does Ubuntu beat its own parent? Wimpress, a Debian contributor himself, credits the commercial security team: Canonical commits to SLAs for mitigating critical and high vulnerabilities over a release's supported life, as do Red Hat and SUSE, while Debian is a community project doing its best. He gives one example: the glibc CVE-2021-3999 was still present in the Debian 11 images, already mitigated in Ubuntu, and never present in Alpine because it uses musl.

## So why not just use Alpine?

Because of musl. Python, Node and some other languages can build much more slowly on Alpine and hit runtime bugs that come from musl versus glibc.

"Personally, I do not recommend using Alpine for Python apps, but it can be great for Go and Rust," Wimpress said.

## Slimming: Ubuntu's patching with Alpine's footprint

DockerSlim analyses what the app actually uses, through static and dynamic tracing, and builds a new single-layer image containing only those files. On this simple app the reductions were 3 to 6 times (Ubuntu went from 139 MB to 25 MB); he says complex applications often see 10 to 30 times. Slim.ai's report on the top 100 public container images found more and more test, QA and infrastructure tooling left in production images, which is exactly what an attacker wants to find.

The catch: scanners often can't assess a slimmed image because the package metadata is gone, so checking is manual. In the demo he searches the Ubuntu image for the Python mailcap module, which carried two of the low-severity findings, finds it in the original and not in the slimmed one. The app never used it, so the vulnerability left with it. The same check cleared the medium findings in e2fsprogs, libsqlite3 and perl-base.

## Who should watch

Anyone who writes Dockerfiles for production, especially Python teams that picked Alpine for its size. The base-image table and the layer-caching point are worth the time even if you never touch Slim.ai.

## Related Conf42 talks

- Rob Richardson on [container scanning](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) at Conf42 DevSecOps 2021.
- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Brian Vermeer on [breaking into containers](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in) at Conf42 Cloud Native 2021.

[Watch Martin Wimpress's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Martin_Wimpress_security_best_practices_production_ready_container)

[Watch the talk on YouTube](https://youtu.be/TDm-EN_afuY).

## Watch the talk

[5 Security Best Practices For Production Ready Containers](https://www.conf42.com/Site_Reliability_Engineering_2022_Martin_Wimpress_security_best_practices_production_ready_container) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
