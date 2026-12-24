# No Terraform provider for your database? Write one, it's mostly CRUD

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/write-your-own-terraform-provider

In short: Harel Safra (Riskified) at Conf42 SRE 2024 on writing a Terraform provider from zero, learning Go, the Plugin Framework, debugging and publishing

When infrastructure as code stops at the edge of your database, the fix is a Terraform provider you write yourself. Harel Safra, Data Platform Engineering Team Lead at Riskified, used his Conf42 SRE 2024 talk to walk from zero (no provider, manual scripts, a lot of Confluence pages) to a published provider in the Terraform Registry, with a toy provider and a live debugging demo along the way.

There were more than 4,100 published providers at the time of recording, and Safra's point is that you don't need to be the vendor to add one. "The main point is that anyone can create more providers," Safra said at Conf42 SRE 2024. All you need is an API you can talk to.

## How does a provider fit into Terraform?

After a quick refresher (declarative tools like Terraform versus imperative ones like Pulumi), he lays out the architecture. Terraform core, the binary you run with `terraform plan`, talks to the provider over RPC. The provider uses a client library in-process to speak the infrastructure's native protocol, which might be HTTP, but just as well gRPC, SQL or system calls. So step one is understanding your infrastructure's API and finding a Go client for it. Without one, you are reverse engineering the protocol, which he describes as a bit annoying.

## Do you need to know Go?

Some. Providers are written in Go, and Safra learned it via the step-by-step Tour of Go: control structures, interfaces, enough to be productive. He likes that it's simple and compiled, so problems surface before production. The one trap for anyone coming from languages with exceptions is that Go has none: check every returned error or your provider will fail in confusing ways. For Terraform specifics he used HashiCorp's plugin documentation in the developer portal, reading the overview first and the rest on demand.

## What does the code actually look like?

His demo provider manages lines in text files under a base path set in the provider configuration. One resource type, a file with a name and a list of lines, deliberately limited because real APIs are limited too. You start by cloning the terraform-provider-scaffolding-framework repo and build on the Plugin Framework, the recommended way, which hides most of the protocol with Terraform core.

Each managed resource implements four operations: create, read, update and delete. Each one changes the infrastructure and also tells core how to amend the state. Read fetches the real current state; update changes only mutable attributes; for immutable ones, core destroys and recreates. Every method follows the same shape: take what core sent, do the work through the API, return a response so state is updated correctly.

Schemas map configuration to code. Attributes have types (primitives, or lists, maps and objects), properties such as required, optional or sensitive, and optional validators: his filename attribute is checked with a regex, and the lines list must hold at least two elements. Write descriptions everywhere, because the documentation generator copies them straight into the provider's docs. One more gotcha: framework types aren't native Go types, since they carry null and unknown states, so you call methods like `IsNull`, `ValueString` or `ElementsAs` to get at the values.

## How do you debug and test it?

Locally, a dev overrides block in the Terraform CLI config points the registry address at your build, so nothing needs publishing. Logs do for simple cases; for the rest, run the provider under a debugger with the debug flag, export the environment variable it prints, and run `terraform plan`. The demo breaks inside the read method once per file while Terraform waits for the provider's answer.

Acceptance tests sit next to each resource in a `_test` file, run with `make testacc` locally and in GitHub Actions on deploy. State changes are checked for you; anything on the infrastructure side you validate yourself, as in his checks of a file's name and first line.

## How do you publish?

Create a GPG key and add the private key and passphrase as repo secrets. Then the detail that cost him time: tags must be named like `v0.1.0` for the release automation to pick them up. Add the repo in the Terraform Registry once; webhooks and a default GitHub Action handle each new tag after that.

His real-world result was a provider managing users in Aerospike, which didn't exist before, and which people appear to be using.

## Who should watch

Platform and database engineers with a system Terraform can't manage, who have been putting off the Go learning curve. Expect a practical walkthrough with code, not a Terraform intro.

## Related Conf42 talks

- Harel Safra's companion [Terraform providers guide](https://www.conf42.com/Platform_Engineering_2024_Harel_Safra_terraform_providers_guide) at Conf42 Platform Engineering 2024.
- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices).
- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent).

[Watch Harel Safra's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Harel_Safra_infrastructure_ends_practical)

[Watch the talk on YouTube](https://youtu.be/oWSn7EQRWqM).

## Watch the talk

[When Infrastructure as Code Ends - The practical guide to creating Terraform Providers](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Harel_Safra_infrastructure_ends_practical) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
