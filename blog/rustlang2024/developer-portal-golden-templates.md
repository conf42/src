# Put the platform in the template, not in a wiki

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/developer-portal-golden-templates

In short: Venkatesh Kunchenapalli (Flexport) at Conf42 Rustlang 2024 on internal developer portals whose templates give every new service a repo, pipeline and infrastructure

Starting a new microservice should not mean cloning someone else's repo and fighting it for a day and a half. At Conf42 Rustlang 2024, Venkatesh Kunchenapalli, Senior Infrastructure Engineer at Flexport, argues that an internal developer portal with DevOps-owned templates fixes this: fill in a form, get a working repository, pipeline and infrastructure.

A note on scope: the title promises Rust, but the talk is about platform engineering and developer portals in general. The example is a Java microservice, and Rust does not come up in the transcript. It is still a good fit for any team, Rust or not, that is wondering how to make the right way the easy way.

## The problem: the first day goes to plumbing

Kunchenapalli sets the scene with a new developer asked to start a microservice. They need a GitHub repository, build scripts, CI/CD pipelines, Terraform to provision infrastructure, a Dockerfile and Kubernetes manifests. The usual shortcut is to copy somebody else's repository and tweak names until it works, which he estimates takes "at least a day or day and half". For a new hire who does not yet know the stack, it is worse.

## The answer: a portal in front, the platform behind

His split is clear. Platform engineering builds the systems and tools; the internal developer portal makes them reachable. You log in, pick a template (Java, Node.js, Python), enter a project name, team and email, and the backend does the rest.

In his Java example the result is a GitHub repository with a working Hello World service and tests, a GitHub Actions workflow for CI/CD, a Dockerfile, Kubernetes manifests and Terraform. That Terraform runs when the repository is created and provisions dev and test namespaces plus a space in the artifact repository. By his account you have a working environment within about five minutes, and the repo's structure is uniform across projects of the same language.

## Templates are where policy lives

The most useful argument is about change. Say you want a security scanner in every pipeline. You do not message each team. In Kunchenapalli's words: "You just put it in your template, and automatically all the consumers get it automatically." The same goes for raising the memory limits of Java services or cutting an infrastructure cost: update the template once.

The DevOps or platform team owns those templates, one set per language if needed, since Java and Python projects may want different infrastructure and CI tools.

## Support is also the feedback loop

If a freshly generated repo fails, the developer asks in a DevOps support channel. The team fixes the problem and then fixes the template, so the next team does not hit it. He suggests quarterly surveys too, and treating the portal itself as a production service with monitoring and alerting, since everyone clones from it.

## Tools and numbers, with a caveat

He names Backstage as the example, showing its catalog (driven by a `catalog-info.yaml` in each repository) and its template picker, and lists a few other portal products. He also shows before-and-after charts on man-hours and developer satisfaction. Treat those as an illustration from one setting rather than a study. The reliable takeaway is the mechanism, not the percentages.

## Who should watch

Platform and DevOps engineers deciding whether a portal is worth building, and engineering managers who keep hearing "onboarding takes weeks". It is a vendor-neutral, conceptual talk, so expect a design pattern, not a tutorial for configuring Backstage.

If you run the services these templates produce, [Suraj Modi (Uber) on exponential backoff](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) is a good thing to bake into a template's default client code. For the Rust side of the event, try [Andrey Makarov (Islamic Coin) on Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web).

[Watch Venkatesh Kunchenapalli's talk](https://www.conf42.com/Rustlang_2024_Venkatesh_Kunchenapalli_platform_engineering_devops_experience)

[Watch the talk on YouTube](https://youtu.be/hs6u5GkIoos).

## Watch the talk

[Revolutionizing Developer Experience with Automated Platform Engineering and DevOps in Rust](https://www.conf42.com/Rustlang_2024_Venkatesh_Kunchenapalli_platform_engineering_devops_experience) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
