# Your GitHub organisation, built three times as code

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/github-org-as-code-opentofu-pulumi

In short: Jhonnatan Gil Chaves (Globant) at Conf42 DevOps 2024 on agile, DevOps and version control, with a GitHub org built in OpenTofu and Pulumi

Branch protection clicked together in the GitHub settings page is a rule nobody can review. At Conf42 DevOps 2024, [Jhonnatan Gil Chaves](https://www.conf42.com/DevOps_2024_Jhonnatan_Gil_Chaves_agile_efficiency_git), DevOps and SRE engineer at Globant, ran through the path from waterfall to agile to DevOps, then showed the practical end of it: a GitHub organisation's template repository, team, members and branch protection created as code, once with OpenTofu and once with Pulumi in Python.

Honest scope: the first two thirds are an introduction to agile, the SDLC and version control, aimed at people new to DevOps. The demo is where practitioners will want to skip to.

## Why does DevOps need agile first?

He starts with the familiar contrast. Waterfall means big requirements, long timelines, late customer feedback, big releases, and development, QA and business teams working apart with plenty of friction. Agile means granular requirements, short cycles, fast feedback, small and quick releases, and teams that collaborate, anchored in the four values of the Agile Manifesto.

His point is that DevOps sits on top of that. If a company doesn't already work in an agile culture, he argues, DevOps is very hard to implement, or gets implemented the wrong way. He frames DevOps with CALMS: culture, automation, lean, measurement and sharing, with the reminder that without measurement you cannot see the impact of the change you made.

## Version control is not just for application code

The SDLC section walks requirements analysis, design, implementation and testing, with testing in every phase. Version control is the thread through it, and his key claim is that once you put your work into code, the repository holds far more than application source: infrastructure as code, automation as code, security as code. So the version control system stops being a developer tool and becomes everyone's, which is how you take down the wall of confusion between development, operations, QA, security and networking.

CI is then pulling code from version control, compiling, testing and producing an artifact; CD is getting that artifact onto Kubernetes, Docker or virtual machines, in the cloud or on premises. He names Jenkins, GitLab CI, GitHub Actions and Azure DevOps as orchestrators without picking a favourite.

## The demo: a GitHub org in OpenTofu, then Pulumi

The demo repo (linked from the talk) starts with a disclaimer worth repeating: "please don't execute this on production". Setup is manual once: create a free GitHub organisation, enable tokens for it, generate a personal access token with repository and organisation permissions, export it and confirm with a curl against the GitHub API that you get something other than a 401.

Tool versions are pinned in a `.tool-versions` file for asdf: Python, Terraform, Pulumi and OpenTofu, plus terraform-docs to generate module documentation automatically, which he pitches as the start of continuous documentation.

The OpenTofu run creates seven objects: a template repository, its main branch and default branch setting, a development team, the team's access to the repository, a team membership and the branch protection rule. He singles out the last one as the most important, because the protection rules encode your branching strategy for every team. The first apply fails on a mistyped organisation variable, he fixes it live, and the org appears with the repository, team and branch settings in place.

Then he destroys it and builds the same thing in Pulumi with Python, to show that the IaC tool is a team choice rather than a religion. The same code exists for Terraform too.

## Who should watch

People early in a DevOps role who want the agile-to-CI/CD story in one sitting, and anyone who manages a GitHub organisation by hand and wants a starting point for managing it as code. The transcript is hard going in places, so the demo repository and the video are the better companions.

## Related Conf42 talks

- Leo Diaz Longhi on [GitHub for platform engineering](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering) at Conf42 DevOps 2024.
- Travis Gosselin on [fortifying your codebase on GitHub](https://www.conf42.com/DevSecOps_2023_Travis_Gosselin_fortifying_codebase_github) at Conf42 DevSecOps 2023.
- Debosmit Ray on [GitOps automation for efficient platforms](https://www.conf42.com/DevOps_2024_Debosmit_Ray_gitops_automation_efficient_platforms) at Conf42 DevOps 2024.

[Watch the talk on YouTube](https://youtu.be/VBNL7-Za-SM).

## Watch the talk

[Unlocking Agile Efficiency: DevOps Speedup with GIT](https://www.conf42.com/DevOps_2024_Jhonnatan_Gil_Chaves_agile_efficiency_git) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
