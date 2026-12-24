# After serverless, the infrastructure is inferred from your code

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/after-serverless-infrastructure-from-code

In short: Domenico Musto (Chronomics) at Conf42 JavaScript 2022 on platform as code and infrastructure from code, demoed with Pulumi and Serverless Cloud

Twenty years ago in Naples, a power cut threatened the one server that authenticated a region's broadband users, so Domenico Musto unplugged it, took it on his scooter and rode through traffic to his parents' house. At Conf42 JavaScript 2022, Musto, Principal Engineer at Chronomics, uses that story to open a talk about how far we've come since, and argues that even serverless still splits the world into infrastructure and application. His bet for what comes next: platform as code and infrastructure from code, both demoed live in TypeScript.

## What happened to Argo?

The server was called Argo, lived in an air-conditioned room, and had been patched and reconfigured for years until nobody knew what was on it. There was no second Argo and no way to rebuild one in time. So Argo went to his bedroom, the broadband partners were given his home IP address, and the service came back. Then Argo's fan was too loud to sleep through, so it moved to the living room, with a little more downtime.

"So what did I do? I unplugged Argo," Domenico Musto said at Conf42 JavaScript 2022.

The point: there was a time when servers were long-lived pets and whole businesses depended on one box.

## How far has the dev/ops gap closed?

He tracks the distance between developers and operations through four eras. Physical servers: two different jobs, with code handed over as a package. Virtualisation: both sides start scripting and configuration as code, so the gap shrinks a bit. Docker: the biggest shift in his view, because environments become ephemeral, you talk about processes, memory and CPUs instead of named servers, and tools like Helm are shared by both sides. Functions as a service: no servers at all, but in his opinion less impactful than Docker.

The gap is still there in serverless, he argues, because the tooling is split. His example is a TypeScript Lambda next to a YAML Serverless Framework config: two languages, two mental models, infrastructure versus application.

## What is platform as code?

Three properties: you code the system rather than infrastructure or application, in a single language, and you deploy it as one atomic unit through a single CI/CD pipeline. He demos it with Pulumi, specifically its metaprogramming side rather than its Terraform-style use, and says up front that he has no commercial relationship with either tool and that others implement the same patterns.

`pulumi new typescript` creates an empty project. He writes an Express-like HTTP route returning JSON with Pulumi's cloud package, sets AWS as the provider and `eu-west-1` as the region, and `pulumi up` works out the API Gateway, REST API, permissions and stage on its own. He never mentions Lambda. Then he declares an SQS queue with a callback that runs on each message, and shares a constant between the route and the handler, all in one file. The infrastructure still runs in his own AWS account, and the queue is still explicit, so some infrastructure knowledge remains.

## And infrastructure from code?

The next step: the application comes first, the infrastructure becomes a side effect inferred from it, and the system is decoupled from any cloud provider, which here means you no longer own the account it runs in. His example is Serverless Cloud, a then-new offering from the company behind the Serverless Framework.

The CLI creates a TypeScript app connected to a personal sandbox with a live URL, and every save syncs to it within moments. He builds a hello-world API, then store-data and get-data endpoints with the built-in data primitive (he assumes DynamoDB underneath but doesn't know or care), a schedule that runs every minute with its logs streaming into his terminal, and a query over users. A share command clones the environment, data included, for a teammate or QA. Deploying to prod creates that environment on the fly and deliberately doesn't copy the data.

He notes in passing that the instant cloud sync also answers serverless's weak local-development story.

## Who should watch

Developers who feel that writing YAML for every Lambda is a tax, and platform engineers wondering where IaC is heading. It's a forward-looking opinion talk with two demos, not a comparison of tools, and both tools have evolved since 2022, so read it for the patterns. He also admits that after 20 years in the industry he still can't write a simple regular expression, which makes him easy to trust.

## Related Conf42 talks

- Gareth McCumskey on [how serverless is changing the world for developers](https://www.conf42.com/JavaScript_2022_Gareth_McCumskey_serverless_changing_world), from the same event.
- Robert Hoffman on [replacing Kubernetes YAML with code via cdk8s](https://www.conf42.com/JavaScript_2022_Robert_Hoffman_stop_being_yaml_engineer_cdk8s), also at Conf42 JavaScript 2022.
- Denis Artyuhovich on [infrastructure as code for JS apps on AWS with TypeScript](https://www.conf42.com/JavaScript_2021_Denis_Artyuhovich_IAC_AWS_TypeScript) at Conf42 JavaScript 2021.

[Watch Domenico Musto's talk](https://www.conf42.com/JavaScript_2022_Domenico_Musto_development_productivity_post_serverless_world)

[Watch the talk on YouTube](https://youtu.be/lR37KXqzrow).

## Watch the talk

[Development productivity in a post serverless world](https://www.conf42.com/JavaScript_2022_Domenico_Musto_development_productivity_post_serverless_world) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
