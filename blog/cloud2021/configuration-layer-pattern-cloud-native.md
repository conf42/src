# Instance 42 shouldn't have a different config than instance 1

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/cloud2021/configuration-layer-pattern-cloud-native

In short: Ismael Hommani and Joachim Rousseau (WeScale) at Conf42 Cloud Native 2021 on the configuration layer pattern, shown with Lightbend Config and HOCON

Cloud native patterns get written for services and data, and configuration is left to whoever writes the deploy script. At Conf42 Cloud Native 2021, [Ismael Hommani and Joachim Rousseau](https://www.conf42.com/Cloud_Native_2021_Ismael_Hommani_Joachim_Rousseau_cloud_application_configuration), Cloud Native Developer and Coding Architect at WeScale, argue for a third way between baking config into the artifact and scattering getenv calls everywhere: a configuration layer that ships the model with the code and pulls the values from the environment.

## Why is config a cloud native problem?

Their definition is the twelve-factor one: configuration is whatever is likely to vary between deploys. They split it in two: application configuration you control (third-party service locations, identifiers, algorithm settings) and values the platform hands you (IP address, port).

The cloud part is scale and churn. You run hundreds or thousands of ephemeral instances and still want them to behave as one logical service, so the same input gets the same output on any of them. Statelessness handles the request-history half of that. "What if my instance 42 contain a different configuration than the instance one? I won't have the same result for sure," Ismael Hommani said at Conf42 Cloud Native 2021. And there's no operator SSHing in to fix a file anymore; some instances you can't even connect to.

## What's wrong with the two usual approaches?

**Config baked into the artifact.** Developers like it: one central model, values right there. Operators don't: the artifact is now tied to an environment, the dev build can't go to staging, traceability between deploys breaks, and you're back to it works on my machine.

**Twelve-factor, factor three: config in environment variables.** One artifact, which is good. But the code reads the environment directly, getenv calls spread through the codebase, and nobody has a single view of what the application needs to start.

## What is the configuration layer?

One artifact that carries the configuration model without the values. The values live in the environment, and the layer fetches them and exposes them to the application, which never touches the environment directly. They stress it is a concept, an association of libraries and patterns, not a product. Values can come from environment variables or from a config server such as Spring Cloud Config, backed by a Git repository, a blob store or Vault.

They show it on a client's PHP estate. Before: an in-house CLI synced the code repo to servers and symlinked files from a second repo holding every application's config, exposing far too much and hiding the model from developers. Step one moved the templates into the source code and rendered them in a CI/CD pipeline with values fetched from Spring Cloud Config (still one package per environment). Step two moved the rendering into a Kubernetes init container that writes the config to a volume before the application starts.

## What does it look like in code?

Joachim Rousseau's demo is a Scala app on Lightbend Config, using the HOCON format (JSON-compatible, with dot paths, durations like 30 seconds, references and includes), in three layers:

1. **reference.conf** in the jar: defaults only, under your own namespace, since all reference.conf files on the classpath get merged.
2. **A fixed application file** in the jar, loaded as a fallback: values tied to this version of the artifact, such as business and algorithm parameters, optionally referencing environment variables.
3. **A runtime file** outside the artifact, passed with a JVM system property and mounted as a volume: hostnames, ports, sizing.

JVM system properties override everything. A client ID built from the app name and an instance ID that only exists when an environment variable is set means a missing variable throws at load time, and the app refuses to start. "If the configuration is not consistent, we won't start," Joachim Rousseau said. PureConfig then maps the merged tree onto a typed Kafka consumer/producer model, so no code checks types at the moment of use. The debug output shows which file every value came from.

## Who should watch

JVM teams with config sprawl across environments, and anyone whose Helm values files have quietly become the real source of truth. The pattern isn't JVM-only, but the demo is.

## Related Conf42 talks

- Robert Hoffmann on [configuring infrastructure by coding](https://www.conf42.com/Cloud_Native_2022_Robert_Hoffmann_configuring_infrastructure_coding) at Conf42 Cloud Native 2022.
- Stephane Jourdan on [infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift) at the same event.
- Elder Moraes on [making Java code cloud native ready](https://www.conf42.com/Cloud_Native_2021_Elder_Moraes_java_code_cloud_native_ready).

[Watch the talk on YouTube](https://youtu.be/b5-qxyangIs).

## Watch the talk

[The Cloud: Application and Configuration](https://www.conf42.com/Cloud_Native_2021_Ismael_Hommani_Joachim_Rousseau_cloud_application_configuration) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
