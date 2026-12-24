# Take authorization out of your services and put it in a sidecar

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/rond-sidecar-moves-authz-out-of-code

In short: Graziano Casto (Mia-Platform) at Conf42 DevSecOps 2024 on policy-as-code RBAC with Open Policy Agent, Rego and the Rönd sidecar

Every microservice that carries its own copy of the permission check is a future inconsistency. At Conf42 DevSecOps 2024, Graziano Casto, Developer Relations Engineer at Mia-Platform, shows how to pull authorization out of service code in two steps: first into Open Policy Agent and Rego, then into Rönd, an open-source Kubernetes sidecar created at Mia-Platform that enforces Rego policies in front of your APIs without touching the services themselves.

Rönd is his company's project, and he says so up front. The access-control half of the talk is useful on its own.

## Roles or attributes?

He starts by widening the word policy. A policy is a set of rules that describe what must hold in a system, and authorization is just one kind. Graziano Casto said at Conf42 DevSecOps 2024 that "even rules like the age limit for purchasing alcohol can, in a way, be considered a policy."

His running example is an internal developer platform. Senior developers can read project configuration, commit and deploy. Junior developers can read and commit but not deploy. Platform administrators can do all of that and create projects. Assigning those permissions user by user gets messy fast, so you group them into roles: role-based access control (RBAC). The alternative, attribute-based access control (ABAC), decides on attributes of the user and the resource. RBAC is simple but coarse, and teams that need detail end up adding roles until they have hundreds. ABAC is granular but takes time and expertise to set up correctly.

His recommendation is a hybrid: roles for the high-level rules, attributes for the exceptions. Give users project and environment attributes, and a senior developer can deploy, but only to their own projects. A junior developer has no deploy permission in their role, yet an environment attribute for non-production lets them deploy to dev for their own projects. Plain RBAC cannot express that without inventing a new role.

## Why not keep the checks in the code?

Because it only works while the system is small. Enforcement code next to business logic is fast to write and easy to find. But the same rule gets copied into every service that needs it, a rule change means a code change even when the business logic didn't change, and at scale nobody can see all the rules in one place.

Policy-as-code moves the rules into their own repository, written in code, and puts an agent between users and APIs to enforce them. You get transparency, fewer manual configuration mistakes and policies you can test automatically. The agent is Open Policy Agent (OPA), a CNCF graduated project, with policies written in Rego. His sample policy allows a POST to an order route only when the store in the request body matches the store assigned to the user. The user's role comes from decoding the JWT in the request header, and the request is authorized if any of the policy's `allow` blocks returns true.

## Where does Rönd come in?

OPA still runs as a service your application calls over REST or through an SDK, so a little coupling remains. Rönd removes it. It is a lightweight sidecar container that uses OPA and Rego underneath and adds roles, permissions and user groups as building blocks, so RBAC comes out of the box.

Configuration lives in your OpenAPI files. You add an `x-rond` property to each route and HTTP verb you want to protect, with the name of the Rego policy to apply. Two further features go beyond allow or deny:

- **Query generation**: a policy filters the response dataset before it reaches the client.
- **Response policies**: a policy runs after the API call and changes the response schema, so power users get the full customer payload from the same endpoint where less privileged users get it without sensitive fields.

## Does it hold up at scale?

Mia-Platform built Rönd to handle authorization for its own IDP, and also offers it for customer workloads on the platform. The figures he shows: more than 30 microservices, more than 500 policies, more than 300 routes. Because it is a sidecar configured from OpenAPI specs, it can be added to an existing application without changing the services. It also exposes metrics for how often each policy runs, how long evaluation takes, and the sidecar's resource use.

## Who should watch?

Backend and platform engineers with authorization logic scattered across services, and anyone choosing between RBAC and ABAC. If you already run OPA, the Rönd section shows a way to stop calling it from your code.

## Related Conf42 talks

- Federico Maggi on [RBAC with OPA for distributed applications](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa) at Conf42 Cloud Native 2022.
- David Melamed on [Open Policy Agent as a control engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine) at Conf42 Cloud Native 2022.
- Ara Pulido on [policy-as-code for Kubernetes with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.

[Watch Graziano Casto's talk](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization)

[Watch the talk on YouTube](https://youtu.be/OjgSHChzT4I).

## Watch the talk

[A Policy-as-Code Approach to RBAC Authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
