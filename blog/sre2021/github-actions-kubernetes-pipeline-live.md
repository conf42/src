# An empty folder to a green Kubernetes deploy, no slides allowed

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/github-actions-kubernetes-pipeline-live

In short: Rob Richardson (Cyral) at Conf42 Site Reliability Engineering 2021 live-codes a .NET app, multi-stage Dockerfile and GitHub Actions deploy to Kubernetes

Some talks explain CI/CD. This one builds it, from an empty folder, while you watch. At Conf42 Site Reliability Engineering 2021, Rob Richardson, Developer Advocate at Cyral (and Microsoft MVP and Docker Captain), skips slides entirely and live-codes a .NET website, a multi-stage Dockerfile, a Kubernetes manifest and three GitHub Actions workflows: deploy on main, build-only for pull requests, and per-environment deploys through GitHub environment secrets.

## Why spend time on .dockerignore?

He scaffolds an MVC site with `dotnet new mvc`, then goes straight to the files people skip. The `.gitignore` drops `bin`, `obj` and user-specific files. The `.dockerignore` starts as a copy, since Docker falls back to `.gitignore` if there is none, and then adds debug-only content: `appsettings.Development.json` and `launchSettings.json`, which have no business in a production runtime image.

Rob Richardson said at Conf42 Site Reliability Engineering 2021: "In fact, if you know these four commands, you can probably read pretty much any docker file and understand what's going on." The four are FROM, COPY, RUN and CMD.

## How do you get a small image that still caches well?

The first Dockerfile builds from the .NET 5.0 SDK Alpine image and runs restore, build, test (in release mode) and publish as separate RUN layers, so Docker caches each. Then two refinements that are worth the price of admission for anyone new to containers:

- **Multi-stage build.** The SDK stage is named `build`; a second stage starts from the ASP.NET Alpine runtime image and copies only the published `dist` output across. Source code and build tools never reach production.
- **Restore before copy.** Copy only the `.csproj`, run restore, then copy everything else. Changing a JavaScript or `.cshtml` file no longer re-downloads every NuGet package, and a failed build, test or publish stops the pipeline before any runtime image exists.

## What does the GitHub Actions workflow do?

Starting from the publish-a-Docker-container template, the main-branch workflow checks out the code, logs in to the container registry with a marketplace action, sets the Kubernetes context from a kubeconfig stored as a secret, builds and tags the image with the commit SHA (so a running container traces straight back to its source), pushes it, substitutes registry URL, cluster URL and image tag into the Kubernetes YAML with sed, and runs `kubectl apply`.

The ordering of that substitution is the sharpest detail in the talk. He does it after the push on purpose: if the manifest ever slipped past `.dockerignore` into the image, it would carry placeholders, not secrets. Which is exactly what happened, as he later notices he forgot to ignore the YAML file. Belt, braces, and a live demo that proves why.

The build goes green, `kubectl get all` shows the service up, and while ingress DNS propagates he uses `kubectl port-forward` to the service on local port 8080 to show the page. He also adds a README status badge, and a moment of honesty in the test step: Rob Richardson said at Conf42 Site Reliability Engineering 2021: "There are no failing tests because there are no tests."

## What about pull requests and other environments?

The PR workflow is the main one with things deleted: no registry login, no cluster login, no push, no secret replacement, no deploy. It still runs the full Dockerfile, so a syntax error or failing unit test fails the PR. For a develop environment, rather than duplicating the workflow with develop-flavoured secret names, he uses GitHub environments: secrets with the same names and environment-specific values, so one workflow file deploys both branches.

## Who should watch

Developers taking their first container to Kubernetes through GitHub Actions, and anyone who wants to see a sensible Dockerfile built up step by step. Seasoned platform engineers will know the moves, but the secret-ordering trick and the environment-secrets pattern are worth a look. The code is on his GitHub, linked from robrich.org.

## Related Conf42 talks

- Dewan Ahmed on [deploying N apps to N clusters with Argo CD ApplicationSet](https://www.conf42.com/Site_Reliability_Engineering_2021_Dewan_Ahmed_deploy_applications_clusters_appset) at the same event.
- Ricardo Castro on [GitOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps).
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions).

[Watch Rob Richardson's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Rob_Richardson_levelup_DevOps_GitHub_Actions_Kubernetes)

[Watch the talk on YouTube](https://youtu.be/bb1zekbC9hQ).

## Watch the talk

[Level-up Your DevOps with GitHub Actions and Kubernetes](https://www.conf42.com/Site_Reliability_Engineering_2021_Rob_Richardson_levelup_DevOps_GitHub_Actions_Kubernetes) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
