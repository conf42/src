# RBAC as a Go sidecar with OPA, not a library in every service

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/rbac-sidecar-opa-go

In short: Federico Maggi (Mia-Platform) at Conf42 Cloud Native 2022 on distributed RBAC built as a Go sidecar with embedded Open Policy Agent and Rego policies

Adding role-based access control to a platform made of many microservices in many languages forces two awkward questions: where does the code live, and what happens when it goes down? At Conf42 Cloud Native 2022, Federico Maggi, Senior Technical Leader at Mia-Platform, walks through how his team answered both: a Go sidecar next to each service that owns a resource, embedding Open Policy Agent and evaluating Rego policies on every request.

It is a design story, with the rejected options left in, which is the most useful part.

## Why did they need RBAC?

Mia-Platform users configure microservices, define data models, deploy, monitor and scale services on Kubernetes. Letting everyone do everything is not safe, so the team defined personas: owners who can do anything, developers limited to certain configuration and environments, and guests with read-only access to a subset. Each API got a permission, permissions were grouped into roles.

Then they noticed APIs behave in two ways. Some must be blocked outright for the wrong users. Others are open to many users but must show each one different data. That gave three requirements:

1. Allow or deny a request.
2. Filter data before it is fetched from the database, so services only ever handle authorised data.
3. Rewrite the response body for field-level visibility.

## Where does the code go?

Their first idea was to embed RBAC in each service. That means duplicated code, or libraries in every language the platform uses, a barrier to adopting any new language until its library exists, and a risky change to many existing codebases.

The second idea was one central RBAC service, scaled horizontally. Two problems: every service would need code to call it, and it is a single point of failure. "No matter the scaling, if it goes down, everything is down," Federico Maggi said at Conf42 Cloud Native 2022.

So they chose the sidecar pattern. The RBAC container runs in the pod of every service that owns a resource, intercepts all incoming requests, checks them and either proxies them to the application container or rejects them on the spot. The project configuration service, for example, is the one that blocks a user without permission from changing a project's configuration. They wrote it in Go, for a low resource profile with high request throughput.

## Why OPA instead of a custom rules engine?

Writing the sidecar from scratch would have meant a big configuration format mapping every API to actions and filtered properties. Instead they adopted OPA, whose Rego lets them write policies as code, test them and ship them. The Go SDK is the key: beyond just running policies, they can isolate the engine, precompile policies for faster evaluation, prepare data stores and build dynamic input per request.

For each request the sidecar gathers the headers, the full URL and its parameters and the request body, fetches the user's role bindings from a database, and evaluates the configured policy. The three examples map to the three requirements:

- **Allow**: take the project ID from the path, iterate over the user's bindings, and allow only if one matches that project and carries the project view permission.
- **Query generation**: using OPA's unknowns, the policy returns conditions rather than a yes or no, and the sidecar turns them into a query passed to the service so data is filtered at the source.
- **Response rewriting**: in the response flow, the policy gets the original body and drops a field, the sales forecast in his example, from each document with a list comprehension.

## What did they get?

Policies as code with tests that guard the authorization model against regressions, all policies in one place with shared Rego functions, and per-service scaling: the busiest services get more resources for their sidecar, quieter ones stay lean. The extra hop added very low latency in their measurements, though the talk gives no figure. He also wrote a longer post on the Mia-Platform blog.

## Who should watch

Platform and backend engineers designing authorization for polyglot microservices on Kubernetes. Familiarity with RBAC helps; you'll come away with a pattern and the reasons behind it.

## Related Conf42 talks

- David Melamed on [Open Policy Agent as a control engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine), from the same event.
- Ara Pulido on [policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.
- Graziano Casto on [policy, RBAC and authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.

[Watch Federico Maggi's talk](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa)

[Watch the talk on YouTube](https://youtu.be/YsPc0CiCJI0).

## Watch the talk

[Distributed application level RBAC with OPA](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
