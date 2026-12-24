# Stop copying pipeline YAML; SPS Commerce runs 2,000 pipelines off templates

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/azure-pipelines-templates-stop-copying-yaml

In short: Travis Gosselin (SPS Commerce) at Conf42 DevOps 2024 on reusable Azure Pipelines templates, from parameters and extends to versioning and guardrails

Travis Gosselin, Distinguished Software Engineer for developer experience at SPS Commerce, makes the case at Conf42 DevOps 2024 that copy-pasted CI/CD YAML is a tax you pay on every change, and that Azure Pipelines templates are the way out. His team uses them to roll out more than 2,000 pipeline definitions across 40 teams, and the talk is a tour of the template features that make that possible, including the one most people miss: templates can restrict what a pipeline is allowed to do, not just insert content.

It is a hands-on talk with lots of YAML. If you live in GitHub Actions, the concepts transfer; the syntax does not.

## Why does copy-paste stop working?

Gosselin frames developer experience as studying, improving and optimising how developers get work to production, and he opens with a line that should be on every platform team's wall: developers work in rainforests, not planned gardens. Tools accrete over years, and lead developers end up inventing their own workflows.

CI/CD sits at the centre of all of that. Look at what a build does: shared context and variables, security constraints, versioning, private package feeds, build and unit tests, pushing artifacts, tagging the repo, notifications. Only how you build and verify the thing is unique to each pipeline. Deployment is the same story: organisation, security, change management and artifact promotion barely differ. Copying that YAML into every repo means one fix becomes a hundred pull requests.

Azure DevOps, he notes, is cloud agnostic despite the name: SPS Commerce deploys about 80% of its services into AWS through it.

## Includes, parameters and three variable syntaxes

The anatomy is trigger, pipeline, stages, jobs, steps; stages run in sequence by default and jobs in parallel, and deployment jobs are a distinct type tied to environments. A file becomes a template when it declares parameters: typed (string, number, boolean), required unless they have a default, optionally restricted to an enumeration such as dev or prod. Complex parameters go further: objects, lists of environments with metadata like whether approval is required, and the special stepList, jobList, stageList and deploymentList types, so callers can pass in their own steps for you to wrap. Template expressions can loop over those lists and branch on them.

Variable templates hold only variables, so a deployment template can import dev or prod variables dynamically by environment. Then the part that trips everyone up: three variable syntaxes evaluated at different times. Template expressions render first, at compile time, and can even change keys, not just values. Runtime expressions come in the middle, useful for conditions. Macro syntax resolves last, at task execution.

The limits are generous: 20 levels of nesting, 100 separate YAML files and 10 MB of memory parsing, which he has not hit yet.

## Remote templates and how to version them

The real win is a shared templates repository referenced as a resource, so every repo uses the same logic. Gosselin is blunt about the risk: "in one line change, in one character change, you could actually blow up every pipeline in your organization," Travis Gosselin said at Conf42 DevOps 2024. Lock that repo down, require approvals, and add validation and PR checks.

On versioning he compares three strategies: branch-based (v1 and v2 branches, which couples all template versions together), commit or tag based (immutable, which is not always what you want), and his preference, the version in the template name. That works like a major API version: a v1 deploy template can sit beside a v2 while the build template stays at v1, teams need no explicit ref, maintainers can still patch v1, and the repo stays trunk-based.

## Extends turns templates into guardrails

Includes are composition; extends is inheritance, and a pipeline can extend only one template. That base template can wrap whatever stage list the team provides: pick the agent pool, add standard variables, prepend a context job. With advanced template expressions it can loop over each job and inject steps, such as downloading artifacts or authenticating to private feeds like JFrog, or reject certain tasks outright, for example erroring if anyone adds a raw Bash script step. That is how you codify security and best practice in CI/CD, with the caveat that such templates are hard to validate, so automate their tests.

## What it looks like at SPS Commerce

The numbers from his slides: 60 projects, 40 teams, 430 users, 500 daily pipelines, 15,000 pipeline runs and 1,300 production deploys a month, and 2,000 pipeline definitions on templates. The composition is a versioned base template with a context job (who is building, cost attribution, Slack channels), GitHub Advanced Security code scanning stages in a couple of lines, standard build stages including one for UI static assets and CDNs, a layered deploy workflow, and a documentation deploy stage. Teams use only the top-level templates; the rest are internal.

His advice: do not start with the great pyramid. Ship a few small composable templates, let engineers notice they can drop one in, then build the base. Open questions he is still working on include how far to abstract and how to retire old template versions.

## Who should watch

Platform and DevOps engineers running Azure DevOps at any scale, and anyone designing shared CI/CD for an internal developer platform. Bring your YAML goggles.

## Related Conf42 talks

- Karol Pieciukiewicz on [Azure DevOps private agents](https://www.conf42.com/DevOps_2024_Karol_Pieciukiewicz_azure_devops_private_agents), from the same event.
- Karamveer Kaur Sangha on [platform engineering with GitHub Actions and Prometheus](https://www.conf42.com/DevOps_2024_Karamveer_Kaur_Sangha_platform_engineering_github_actions_prometheus).
- Travis Gosselin's earlier talk on [deploy velocity with feature flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags).

[Watch Travis Gosselin's talk](https://www.conf42.com/DevOps_2024_Travis_Gosselin_cicd_efficiency_templates_azure)

[Watch the talk on YouTube](https://youtu.be/z4PCeUdiC2c).

## Watch the talk

[Maximize CI/CD Efficiency: Reusable Templates with Azure Pipelines](https://www.conf42.com/DevOps_2024_Travis_Gosselin_cicd_efficiency_templates_azure) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
