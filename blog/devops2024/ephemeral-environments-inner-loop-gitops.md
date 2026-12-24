# Containers slow the inner loop by 45%, and shared preprod makes it worse

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/ephemeral-environments-inner-loop-gitops

In short: Debosmit Ray (DevZero) at Conf42 DevOps 2024 on GitOps-backed, production-like ephemeral environments for every stage of the SDLC

Debosmit Ray, founder of DevZero, argues at Conf42 DevOps 2024 that most developer friction comes from environments that differ at every stage of the software lifecycle, and that the fix is declarative: keep the environment configuration next to the code and let GitOps spin up a production-like, isolated environment for each change. His back-of-envelope maths makes the case: going from a plain build to a containerised microservice loop can cut a developer's daily iterations from 72 to 40.

It is a conceptual talk with diagrams rather than a demo; DevZero, which builds in this space, gets a single mention at the end.

## Inner loop, outer loop and where the time goes

Ray splits the SDLC the usual way. The inner loop is the developer's read-eval-print loop: code in the IDE, local checks, push a branch somewhere for end-to-end testing, repeat. The outer loop starts at code review and runs through CI/CD, preproduction, staging and production. Any failure in the outer loop sends you back to the start of the inner one.

He then walks through a ticket the slow way: pull main, create a branch, set up the local dev environment, wait for the IDE to index, code, find somewhere to test end to end, write unit and integration tests, get a review (a diligent reviewer also tries it in a preview environment), merge, and push through preprod and staging. Almost every step that is not writing code is a candidate for automation, from environment setup to provisioning a test environment from whatever branch you are on.

## What does the container tax look like?

This is the number to remember. Assume six focused hours a day, 360 minutes. A classic code, build, run, inspect loop takes about five minutes, so you get 72 iterations. Add container builds and the rest of the container ergonomics and the same loop takes about nine minutes: 40 iterations. "On the left hand side, I could do 72 iterations. On the right, I can only do 40, which is actually a 45% degradation," Debosmit Ray said at Conf42 DevOps 2024. Strictly, 72 to 40 is closer to 44%, but nobody needs to argue over the last point.

The point is not that containers are bad but that their cost lands in the loop developers repeat most often, so that is where an environment that is ready the moment you start pays off.

## Why shared preprod hurts

His preprod example will be familiar to anyone who has used a shared staging cluster. You push a front-end change. Bob is updating the API gateway. Sally is running a database migration. Your logs suddenly fill with migration errors that have nothing to do with you, and now you are debugging someone else's afternoon.

The GitOps answer is ephemeral preproduction environments: each change tested in isolation, then the same tests run again once everything lands on main. If you did not change the environment config in source, you got the golden path, so every failure is caused by your change and not the infrastructure. Review gets the same benefit, and when the change merges, the infrastructure that was spun up for it is deleted automatically, which also cuts cost.

## What counts as an environment, and what is testing for?

Ray's definition of an environment is a useful checklist: the application runtime, relevant dev or test data, access to downstream services, reachability from upstream services, access for a human, isolation from production unless it is production, source code and build tools, and shared or dedicated tenancy.

Testing, in his framing, exists for three reasons: functionality (does it meet the acceptance criteria), interoperability (am I calling downstream APIs correctly, are latency and response shapes acceptable) and confidence (will this make future deployments more error-prone or page the on-call more often). Docker Compose is fine for basic functional testing in dev, but production-symmetric infrastructure gets more valuable closer to CI, where it shows real latencies.

The most interesting idea comes near the end: running your service inside a real call chain while it sits in your IDE with the debugger attached, so upstream callers hit the code you are editing. That moves the discovery of integration bugs back into the inner loop, where fixing them is cheapest.

## Who should watch

Platform engineers designing preview or ephemeral environments, and engineering leads trying to explain to finance why a staging cluster per change is cheaper than it sounds. If you already run per-PR environments on Kubernetes, the inner-loop maths and the environment checklist are the parts worth stealing.

## Related Conf42 talks

- Lucas da Costa's [blueprint for staging environments](https://www.conf42.com/Cloud_Native_2023_Lucas_da_Costa_staging_environments_blueprint_preproduction).
- Caio Medeiros Pinto on [smooth platform engineering adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption), from the same event.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes).

[Watch Debosmit Ray's talk](https://www.conf42.com/DevOps_2024_Debosmit_Ray_gitops_automation_efficient_platforms)

[Watch the talk on YouTube](https://youtu.be/kwkFGvaVfpI).

## Watch the talk

[Declarative everything: a GitOps/automation-based approach to building efficient developer platforms](https://www.conf42.com/DevOps_2024_Debosmit_Ray_gitops_automation_efficient_platforms) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
