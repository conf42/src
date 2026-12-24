# Your authorization if-statement will not survive the sales team

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/authorization-logic-out-of-your-code

In short: Alex Olivier (Cerbos) at Conf42 DevSecOps 2023 on moving authorization from if-else code to decoupled, policy-based ABAC as a company scales

Every product starts with one line of authorization: if the email ends in our domain, you're an admin. Alex Olivier, on the founding team (product) at Cerbos, spent his Conf42 DevSecOps 2023 talk scaling a fictional company through six stages until that line becomes an unmaintainable mess copied into several languages, then argued for pulling all of it out into a separate, policy-driven authorization service.

Honest scope: Cerbos is his company's open source project, and it is the example he uses. The six-stage story is the best part, and it applies whatever tool you end up picking.

## AuthN is not AuthZ

Olivier sets the vocabulary first. Authentication challenges a user for a credential and returns a verified identity. Authorization is the next question: what can this person actually do, on which resource? His slide adds a line to Benjamin Franklin's death and taxes, credited to every product manager: ever-changing authorization requirements.

## Six stages of authorization pain

The story, as he tells it:

1. **The blissful days of roles.** A boolean: is this person an employee? Maybe an OAuth scope.
2. **Sales changes the packaging.** Now it's admin OR premium package. Maybe feature flags.
3. **Selling into another region.** GDPR, CCPA and data locality mean a region check before every data fetch. Libraries like CASL and CanCanCan help a little.
4. **Enterprise customers.** A company with 70,000 employees won't fit into two roles; now you need groups, directory data from Active Directory or LDAP, and membership checks in every request handler.
5. **A new CISO wants ISO 27001 and SOC 2.** Every authorization decision now needs an audit log of inputs and outputs, in a strict format you can show an auditor.
6. **Engineering wants microservices.** The main app is Node and TypeScript, the ML work is in Python, there is a legacy .NET component. All that logic has to be rewritten and tested in every language.

"Can you confidently say that every service in every language is behaving as it should?" Alex Olivier asked at Conf42 DevSecOps 2023. Most teams that reach stage six can't.

## What a decoupled authorization service looks like

His answer borrows from authentication's maturity curve: few teams build their own login anymore, so why build your own authorization layer? The service takes three inputs, the principal (user ID, roles, attributes like team or region), the resource (type, ID, attributes like owner) and the action (not just CRUD but approve, flag, export, whatever your domain has), evaluates policies, and returns allow or deny.

The policies are YAML files in Cerbos's case, one per resource type. They cover RBAC (does the user have the role?) and ABAC, where the decision depends on attributes of the principal and the resource. His example: there can never be an owner role, because ownership depends on which user and which specific record. That has to be an attribute check.

In the application, the big if-else block becomes one SDK or API call. Policies live in Git with unit tests and branch-based deployment, and the decision points pull the new version after merge, so changing authorization logic doesn't mean redeploying the app.

## Why it has to run next to your app

One detail is easy to miss. Authentication can be done once and cached for half an hour; authorization can't. It sits in the blocking path of every request, so the service must be fast and local. Olivier recommends running it as a sidecar in the same Kubernetes pod, says Cerbos evaluates decisions in under a millisecond, and calls going out over the internet for authorization checks "just a terrible design decision".

## The trade-offs he admits

Advantages: logic defined centrally, policy evolving independently of code, language and framework agnostic, GitOps friendly, and one consistent audit trail because every decision happens in one place. Costs: another service to deploy and scale (pick a stateless one), a new policy language to learn (YAML, love it or hate it), and a new component in the critical path, so health checks matter.

## Who should watch?

Back-end engineers whose permission checks are spreading across services, and anyone heading into SOC 2 who hasn't thought about authorization audit logs yet. The stage-by-stage walkthrough is the bit to show your product manager.

## Related Conf42 talks

- Graziano Casto on [policy, RBAC and authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.
- Federico Maggi on [distributed application RBAC with OPA](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa) at Conf42 Cloud Native 2022.
- Mohammad Shahbaz Alam on [API authorization](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization) at Conf42 Golang 2021.

[Watch Alex Olivier's talk](https://www.conf42.com/DevSecOps_2023_Alex_Olivier_modernizing_auth_decoupled_abac)

[Watch the talk on YouTube](https://youtu.be/5mwmgCDmw-8).

## Watch the talk

[Modernizing Authorization: From Basic Roles to Decoupled ABAC](https://www.conf42.com/DevSecOps_2023_Alex_Olivier_modernizing_auth_decoupled_abac) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
