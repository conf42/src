# Every microservice adds a pipeline, so plan the pipelines first

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/microservices-pipeline-planning-checklist

In short: Gaston Cacheffo (Globant) at Conf42 DevOps 2023 on planning microservice CI/CD with trunk-based branches, promoted artifacts, templates and APM

Every microservice you add is another repository, another pipeline, another set of variables and another place for logs to hide. Gaston Cacheffo, Tech Manager at Globant, used his Conf42 DevOps 2023 talk to hand teams a planning guide for exactly that multiplication: how to set up branches, pipelines, configuration, QA and tracing so that shipping many small services doesn't take more ceremony than shipping one monolith.

It is a practical checklist rather than a tutorial on any single tool, built with Globant solution architect Luis Pulido, and it reads like the notes of someone who has sat through a few too many release-planning meetings.

## Why do microservices make DevOps harder?

The benefits are the familiar ones: fault isolation, data isolation (each service owns its domain and schema), independent scaling and independent deployment. The catch is that each of those multiplies the components a team must operate. As Cacheffo put it, the relation between microservices and DevOps is a multiplier: "Your team will have to deal with the microservices the more components in your architecture."

His list of challenges is honest. Developers burn time merging code across feature, hotfix, dev, release and main branches. Small changes get bundled into a giant release that has to travel through every environment together. Retro-compatibility stops being optional because services are promoted independently. QA becomes a bottleneck when validation is manual. Database changes need extra coordination. And debugging gets slow because the logs are no longer in one place.

He opens the challenges section with a question worth asking your own team: "have you ever thought about how much time a developer dedicates to exclusively code new features?"

## Fewer branches, more automation

The branch strategy is the base everything else automates on, so he argues for trunk-based development (or something close, like GitHub flow) and against elaborate branching models. "The more branches, the more automation complexity," Cacheffo said at Conf42 DevOps 2023. He points viewers to Viktor Farcic's DevOps Toolkit channel for the longer argument.

Three supporting habits:

- **Git tags for versioning.** Tags need no commits, and the version can flow into pipeline triggers, environment config, logs and traces.
- **Build validation on pull requests.** Pipelines that check for vulnerabilities, regressions, build integrity and performance become part of the PR completion policy.
- **Version your APIs.** When a change can't stay backwards compatible, publish a new API version through the API manager and give consumers room to migrate.

## Keep the services small by moving roles out

Lightweight microservices means stripping out anything that isn't the service's job. Authentication and app roles go to the API manager or an external identity provider (he names Google, Facebook, Microsoft and Okta), with JWT claims passed down in headers. His advice on writing your own IdP is blunt: you will spend a lot of time and probably end up halfway there with something insecure.

## Build once, promote the artifact

On pipelines, split integration from deployment and promote the same artifact through environments instead of rebuilding per stage. His reasoning is incident-shaped: during a production outage you don't want to hear that "code shouldn't be there" or that it isn't what was tested. Shared pipeline templates let one change roll out to every service. Schema changes run from the pipeline with tools such as Flyway or Liquibase, and API definitions are extracted at build time (Swashbuckle for .NET, the springdoc OpenAPI Maven plugin for Spring Boot) and pushed to the API manager.

Configuration gets a simple two-by-two policy: sensitive values go to a vault whether or not they vary by environment, non-sensitive environment-specific values go to a pipeline library or variable group, and the rest stay in app property files. Shared infrastructure settings such as base URLs and external domains can live in Kubernetes ConfigMaps so they change independently of service releases.

## QA, tracing and the feature-flag endgame

QA belongs close to developers and automated; UAT is for business users. For observability he prefers an APM tool over plain logs, with business events sent there instead of dashboards querying the service databases, plus daily ingestion caps and sampling in production. Feature flags are his candidate for the holy grail of microservices: they separate business releases from continuous deployment. The closing list covers canary deployments, a configuration server, infrastructure as code and a center of excellence to standardise all of it.

## Who should watch

Team leads and platform engineers about to split a monolith, or already drowning in per-service pipelines. Experienced platform teams will recognise most of the list; the value is having it in one place to argue from.

## Related Conf42 talks

- Ricardo Castro on [CI/CD build and deploy automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation) at Conf42 Cloud Native 2023.
- Nicolas Frankel's [practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing), from the same event.
- Prabesh Thapa on [feature flags in Terraform](https://www.conf42.com/DevOps_2023_Prabesh_Thapa_feature_flags_terraform), also at Conf42 DevOps 2023.

[Watch Gaston Cacheffo's talk](https://www.conf42.com/DevOps_2023_Gaston_Cacheffo_microservices)

[Watch the talk on YouTube](https://youtu.be/cZCbfHBqzlQ).

## Watch the talk

[Microservices from a DevOps perspective](https://www.conf42.com/DevOps_2023_Gaston_Cacheffo_microservices) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
