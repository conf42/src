# Strip the YAML and every CI pipeline is the same pipeline

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/ci-pipelines-are-just-stages-and-actions

In short: Lionel Lonkap Tsamba at Conf42 DevSecOps 2022 on universal CI/CD pipelines - name the intent, hide the tooling, and stay platform agnostic with Dagger

Put a Jenkinsfile, a GitHub Actions workflow and a GitLab CI file side by side and squint: they are the same document in three dialects. At Conf42 DevSecOps 2022, Lionel Lonkap Tsamba, a senior DevOps and cloud engineer consultant, argues that a CI/CD pipeline should be written in the language of intent, with the tool-specific noise generated or hidden, and shows how Dagger makes the result portable between CI platforms.

It's a short talk built on one observation from writing a lot of pipelines for a lot of clients, and he offers the ideas openly: copy them, steal them.

## What do all those manifests have in common?

His opening exercise is the whole thesis. Look at the Jenkins and GitHub Actions manifests long enough and, as Lonkap Tsamba said at Conf42 DevSecOps 2022, "when you remove the noise, we are only left with name of stages and actions". GitLab CI is the same again. So if you had a way to express only the intent, a tool could produce the rest.

From the dictionary definition of universal (understood by all, applicable everywhere) he derives two principles. A universal pipeline is built around a ubiquitous language that is semantically correct, and it is platform agnostic.

## Name stages after what they mean

The first principle is about words. His reference pipeline goes trigger, source, create, verify, review, deliver, then a manual approval and a go-live stage. Source holds the sanitising, linting and code analysis; create compiles code and docs and runs unit tests; review puts the build into a QA environment; deliver packages it and pushes it to an artifact repository. Continuous deployment, in this framing, is just the same pipeline with the manual approval removed.

The point of picking verbs carefully is that someone new to the project can read the workflow and know what it does without opening a single script. That is a domain-driven design idea (the ubiquitous language) applied to YAML, and it holds up.

## Make, Projen and a disciplined repo

To keep the manifest that clean you need a task manager in between, so the CI file calls intents and the intents call implementations. His choice is `make`: a near-empty root Makefile that includes per-step makefiles from a tasks folder, each of which only calls a script in a scripts folder. The scripts can be in any language. The resulting GitHub Actions workflow reads like the stage list above.

For spreading the pattern he recommends a project generator, specifically Projen, the project behind the AWS CDK. His reason is a sharp one: most generators only help at bootstrap, so when the template improves, every project stamped from it is left behind. Projen keeps generated projects in sync with their template.

## Where does Dagger fit?

The second principle, platform agnostic, needs something that runs the same on every CI system. His pick is Dagger, a programmable CI/CD engine with SDKs for CUE, Go, Node.js and Python, running everything in containers under the hood so a pipeline behaves the same from one CI to the next.

The demo compares two GitHub Actions workflows in one repo. Both share a composite `prepare` action that installs Node.js (and, for the Dagger path, Python and the Dagger SDK, pinned to the same Python version used in development). The plain workflow runs the steps directly; the Dagger one only calls a Python script: an async function that opens a client, builds a container on a Node 18 image and runs the scripts inside it. Both runs publish a new package version, and the demo gods cooperate.

Because the pipeline is code, he notes, you can imagine testing the pipeline itself, and Dagger can partly replace the task manager: name the script well and the semantics survive.

## What he took away

His lessons are about people more than tools: focus on semantics over technology, and take onboarding seriously. If you go the Dagger route, pick abstractions that don't confuse newcomers; if you go the task-manager route, name the actions well. He closes with two open explorations: a universal project folder structure for any language or framework, and a language-neutral documentation spec, something like Javadoc for everything.

## Who should watch

Platform and DevOps engineers who maintain pipelines for several teams or several CI vendors, and anyone about to migrate from one CI system to another. It's an ideas talk with a small demo, not a Dagger tutorial.

## Related Conf42 talks

- Chris Ayers on [CI/CD with GitHub Actions](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions) at the same event.
- Ranjan Mohan on [managing GitHub Actions across many projects](https://www.conf42.com/DevSecOps_2022_Ranjan_Mohan_setting_up_managing_github_actions_multiple_projects).
- Travis Gosselin on [CI/CD efficiency with templates](https://www.conf42.com/DevOps_2024_Travis_Gosselin_cicd_efficiency_templates_azure) at Conf42 DevOps 2024.

[Watch Lionel Lonkap Tsamba's talk](https://www.conf42.com/DevSecOps_2022_Lionel_Lonkap_Tsamba_building_universal_cicd_pipelines)

[Watch the talk on YouTube](https://youtu.be/86xI0DzmZWk).

## Watch the talk

[Building Universal CI/CD Pipelines](https://www.conf42.com/DevSecOps_2022_Lionel_Lonkap_Tsamba_building_universal_cicd_pipelines) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
