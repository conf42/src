# The Go SaaS toolbox, from config file to metered Stripe bill

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/go-saas-toolchain-goreleaser-to-stripe

In short: Huseyin Babal (Kubeshop) at Conf42 Golang 2023 on the tools that take a Go SaaS from config and logging to GoReleaser, Terraform Cloud and Stripe billing

Writing the Go service is the easy 20% of a SaaS product. At Conf42 Golang 2023, Huseyin Babal, Principal Cloud Engineer at Kubeshop, walks through the other 80% with a sample quiz app called Quizzer: configuration, logging, release artifacts, linting, CI, infrastructure, secrets, DNS, TLS and, because the point is to get paid, usage-based billing with Stripe.

It is a breadth talk. Each tool gets a few minutes and one config file, which is exactly what you want when assembling a stack for the first time.

## What does the app itself need?

Start with `go mod init` against your GitHub path. For configuration he uses koanf to unmarshal a YAML file into a Go struct, with methods on the struct (a `DSN()` for the Postgres connection string, for instance). Following the twelve-factor app, every value can be overridden by an environment variable, where an underscore stands for YAML nesting, so `APP_PORT` maps to `app.port`. That is what makes the same image configurable as a Kubernetes pod.

Logging is Uber's zap, with one detail worth remembering: fast loggers buffer, so `defer logger.Sync()` before exit or you lose the last lines. Log with key-value context (which customer, which session) so you can filter in Elasticsearch or Graylog later.

In the Quizzer demo the rest is GORM with `AutoMigrate` on Postgres, Fiber for the REST endpoints, and a Prometheus metrics endpoint via `promhttp`. Wrappers around third-party libraries live in packages named after the technology plus an x, like `loggerx`.

## How do the artifacts get built?

GoReleaser does binaries and Docker images from one `.goreleaser.yml`: a build per entry point under `cmd/`, a Docker section that references builds by id, image tags templated from the Git tag, a build argument that tells one shared Dockerfile which module to copy, and `extra_files` to put the config YAML into the Docker context. It can also announce releases to Slack or Discord.

Quality checks are golangci-lint with its own YAML. In GitHub Actions the pipeline checks out code, sets up Go, runs the golangci-lint action, sets up the QEMU emulator for Docker builds, logs in to GitHub Container Registry with the repo token, and runs the GoReleaser action with `release --clean`. The workflow needs read access to contents and write access to packages. A tag produces a GitHub release and a container package.

## Where does it run?

On Kubernetes, created by Terraform Cloud connected to the repository: a workspace runs `plan` on each change, and in the demo it creates a GKE cluster and node pool once he applies. From there:

- **Argo CD** deploys the Helm chart through an `Application` resource pointing at the chart repo, version and target namespace.
- **External Secrets** syncs the database password and Stripe key from Vault, AWS or GCP secret managers into Kubernetes secrets, so nobody creates them by hand.
- **Cloudflare**, through its Terraform provider, creates the A record so customers never see the load balancer IP.
- **cert-manager** with a Let's Encrypt issuer puts TLS on the ingress, so traffic is HTTPS from Cloudflare to the service.

Huseyin Babal said at Conf42 Golang 2023: "If I have them in my code base I can easily sync everything to my production with single push or single tag."

## How does the billing work?

This is the section most Go talks skip. Stripe models it as a subscription to a plan, subscription items as line items (cost per request, cost per storage), and usage records for metered billing. Customers subscribe through a Stripe Checkout link, so payment details never touch your servers. A webhook tells you which customer picked which plan.

Your only job is metering. In Quizzer, an hourly cron job counts questions per customer and sends that number to Stripe as a usage record with the `increment` action. At the end of the billing period Stripe multiplies the total by the unit price, charges the customer and notifies them. In his words: "You do nothing if you use stripe, almost nothing."

## Who should watch?

Go developers about to launch a side project or a first SaaS product, and anyone who wants one reference stack to compare theirs against. Expect breadth over depth: the abstract mentions vulnerability scanning, but the talk does not show it.

## Related Conf42 talks

- Robert Pajak on [goyek, using Go for automation](https://www.conf42.com/Golang_2023_Robert_Pajak_goyek_automation), for the build side of the pipeline.
- Marvin Collins Hosea on [building secure, scalable webhooks](https://www.conf42.com/Golang_2023_Marvin_Collins_Hosea_building_secure_scalable_webhooks) at the same event.
- Mohamed Abdelrhman on [Go for Kubernetes](https://www.conf42.com/Golang_2024_Mohamed_Abdelrhman_kubernetes) at Conf42 Golang 2024.

[Watch Huseyin Babal's talk](https://www.conf42.com/Golang_2023_Huseyin_Babal_swiss_army_knife_saas_products)

[Watch the talk on YouTube](https://youtu.be/SJGfZ3RU_3Y).

## Watch the talk

[Swiss Army Knife for SaaS Products Build with Go](https://www.conf42.com/Golang_2023_Huseyin_Babal_swiss_army_knife_saas_products) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
