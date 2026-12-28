# Your Own Weight Set: Reusable GitLab CI Components That Developers Configure, Not Copy

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Oreoluwa Akinwale](https://www.conf42.com/speaker_Oreoluwa_Akinwale) (DevOps Engineer / DevOps Coach @ AZQORE), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Oreoluwa_Akinwale_gitlab_ci_components

## Abstract

Every team does not need the same pipeline. They need the same foundation, used at their own pace. This talk shows how we built reusable GitLab CI components for each pipeline stage. Developers pass in their own inputs, and the platform team stops maintaining many copies of the "standard". Delivery got 15% faster, and every team ended up on one deployment path.

Most platform teams start with good intentions. They write one pipeline, make it mandatory, and wait for adoption.

Adoption does not come.

Teams copy the pipeline, change it, and drift. A few months later there are many versions of the "standard", and none of them are standard.

What changed this for us was not a stricter template. It was a different shape.

We broke the pipeline into GitLab CI components, one per stage: build, test, scan, deploy. Each component takes inputs. The developer decides the values: which image, which environment, which test command, which deployment target. The platform team owns the logic inside the component. The developer owns the inputs.

Nobody has to lift someone else's weight. Each team brings its own.

In this talk I walk through:

- **The drift problem.** Why copy-paste pipelines fail, and how to recognise the moment a "standard" stops being one.
- **One component per stage.** How we designed GitLab CI components for build, test, scan and deploy, and published them in the CI/CD Catalog for a client SaaS platform.
- **Designing inputs.** Which inputs to expose to developers, which to hide, and how to set defaults so a new service starts with a few lines of `include`.
- **Versioning without fear.** How component versions let the platform improve without breaking the teams that depend on it.
- **Security in the path, not at the gate.** Vulnerability scanning runs inside the shared stage components, so teams get it by default instead of by request.
- **Coaching is part of the platform.** What I learned as an internal DevOps coach about getting engineers to trust shared tooling instead of working around it.

You will leave with a simple model for building GitLab CI components that teams actually adopt, and a short list of mistakes to avoid.

The lesson is simple: give people a foundation they can carry, and let them carry it at their own pace.

**Key takeaways**

1. Why mandatory one-size pipelines drift, and how to spot it early.
2. How to split a pipeline into per-stage GitLab CI components with developer-facing inputs.
3. How to choose inputs and defaults so teams configure instead of copy.
4. How to version components and embed security scanning as the default path.
5. Why coaching belongs inside a platform team's job, not beside it.

## How to cite this talk

Oreoluwa Akinwale, "Your Own Weight Set: Reusable GitLab CI Components That Developers Configure, Not Copy", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Oreoluwa_Akinwale_gitlab_ci_components
