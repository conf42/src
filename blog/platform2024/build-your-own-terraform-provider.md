# Your infrastructure has an API but no Terraform provider? Write one

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/build-your-own-terraform-provider

In short: Harel Safra (Riskified) at Conf42 Platform Engineering 2024 on building a Terraform provider in Go, from scaffolding to a published registry release

Infrastructure as code works right up to the resource nobody wrote a provider for, and then it's back to a manual script and a Confluence page. At Conf42 Platform Engineering 2024, Harel Safra, Data Platform Engineering Team Lead at Riskified, shows that the fix is within reach of any platform engineer: if the thing has a public API, you can write the Terraform provider yourself, and he walks from an empty repo to a provider published on the Terraform Registry.

That is exactly what his team did. They used Terraform everywhere except one database, which was still managed by hand. So he learned the plugin framework, wrote a provider, and his team now runs it.

## Who is allowed to write a provider?

Anyone. Terraform core knows how to plan, create and diff, but has no idea how any particular piece of infrastructure works; providers are the plugins that bridge core and the infrastructure API, talking to core over RPC. There were already 4,400+ providers at the time of the talk, and Safra's point is that you don't need to work for the vendor to add one. "Anyone can create more providers," Harel Safra said at Conf42 Platform Engineering 2024. "You don't have to be part of the infrastructure team."

The stack he draws is simple: Terraform core, then your provider in Go, then a client library, then whatever native protocol the infrastructure speaks (HTTP, gRPC, SQL, system calls). His practical advice: if one version of the target API already has a Go client, pick that one, because it makes the rest of the work much easier.

## Do I need to know Go first?

Enough to read and write it, not to be an expert. He learned from the Go tour at go.dev and liked that the compiler catches errors before runtime. The gotcha he flags for newcomers: Go has no exceptions, "meaning you need to explicitly check for error conditions for function calls." Skip those checks and the code panics instead. Then read HashiCorp's developer documentation for how the pieces fit together.

## A provider that manages lines in a text file

The demo is deliberately tiny so the plumbing stays visible: a provider whose `file` resource has a file name and a list of lines, backed by a toy API that can only read, write and count lines. The code lives in his GitHub repo `terraform-provider-file`, and it starts the recommended way, by cloning HashiCorp's provider scaffolding for the plugin framework, which handles the RPC side so you only write business logic.

From there the walkthrough covers what every provider needs:

- **CRUD methods.** Create, read, update and delete map onto what core asks for. Attributes the API can't change in place get handled by core as delete plus create.
- **Schemas and attributes.** Each attribute has a type (string, int, list, map, object), properties such as required, optional or sensitive, and optional validators. His example forces the file name to match a regex and the lines list to have at least two entries.
- **Descriptions do double duty.** The attribute descriptions are copied into the generated documentation that ends up on the registry, so write them properly.
- **Framework types are not Go types.** They carry null and unknown states; you call methods like `ValueString()` or `ElementsAs` to get native values out.

## How do you debug it without publishing?

Two ways. Point Terraform at your local build with a `dev_overrides` block in the CLI config, or run the provider's main with the debug flag, copy the environment variable it prints, and run `terraform plan` in another terminal. The live demo does the second: Terraform pauses, the debugger stops at a breakpoint in the read method, and you step through the call for `file2` like any other program.

Then acceptance tests: `_test.go` files with steps that apply a config, check attributes, update the lines and check again, run with `make test`.

## Shipping to the registry

Create a GPG key, store the private key and passphrase as GitHub secrets, and push a semver tag like `v0.1.0`. The tag triggers the GitHub Action that comes with the scaffolding, which builds the executables and notifies the registry through a webhook; the registry uses the GPG key to check the code is really yours. Add the repo in the Terraform Registry, authenticate with GitHub, wait a few minutes. One warning worth repeating: the registry is public, so nothing proprietary goes in.

## Who should watch

Platform engineers with a homegrown tool, a SaaS database or an internal service that everyone still clicks through by hand. If you've never opened a provider's source, this is a calm, demo-driven first tour.

## Related Conf42 talks

- Hila Fish on [Terraform best practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices).
- Andrew Kirkpatrick on [self-service, PR-based Terraform](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Kirkpatrick_selfservice_PRbased_Terraform).
- Pawel Piwosz on [security testing Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates).

[Watch Harel Safra's talk](https://www.conf42.com/Platform_Engineering_2024_Harel_Safra_terraform_providers_guide)

[Watch the talk on YouTube](https://youtu.be/gLCwrgJR1PI).

## Watch the talk

[When Infrastructure as Code Ends: The Practical Guide to Creating Terraform Providers](https://www.conf42.com/Platform_Engineering_2024_Harel_Safra_terraform_providers_guide) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
