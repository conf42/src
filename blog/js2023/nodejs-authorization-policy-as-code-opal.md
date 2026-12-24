# Take authorization out of your Node.js code and into a policy engine

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/nodejs-authorization-policy-as-code-opal

In short: Gabriel Liechtman Manor (Permit.io) at Conf42 JavaScript 2023 on moving Node.js authorization out of middleware into policy as code with Cedar and OPAL

Your passport proves who you are once per trip; your boarding pass gets checked at every door. At Conf42 JavaScript 2023, Gabriel Liechtman Manor, Director of Growth and DevRel at Permit.io, uses that pair to separate authentication from authorization, then argues that authorization belongs in a dedicated, declarative service rather than in if statements and Express middleware. The demo runs AWS's Cedar policy language behind OPAL, the open-source policy administration layer his team maintains.

## Why is authorization still hand-rolled?

Authentication got easy. OAuth decoupled the auth server from applications, JWTs made tokens verifiable without a round trip, and a SaaS provider gives you MFA, social login, session management and the rest in a few lines of code. Authorization didn't get the same treatment, so most teams still write it themselves.

Manor walks through the usual evolution. First, `if (user.role === 'admin')` inside the handler. Then a rolesRequired middleware, cleaner but only as granular as a role. Then a permissionsRequired middleware next to it. Then the requirement that doesn't fit, such as checking a user's paid tier from another service halfway through the business logic. Add a staging environment where admin should behave like production's superadmin, a Python data app that needs the same rules, and an auditor asking why a decision was made, and the code gets dirtier with every sprint.

His wish list for an authorization service: declarative, generic across permission models, unified in one place, agnostic of language, decoupled from application code, and easy to audit.

## Five steps: model, author, analyze, enforce, audit

**Model.** Every decision has three parts: a principal, an action and a resource. Manor's version: "Is a monkey allowed to eat a banana?" The application only enforces; a separate service decides. Enforcement shows up at three levels: feature toggles in the UI or gateway, true-or-false checks in the application logic, and data filtering at the database.

Then pick a model. ACL he calls end of life: fine for firewalls, hard to scale for apps. RBAC is easy to define, use and audit, but it stops at the resource type, so a rule like only the owner may edit this document is out of reach. ABAC decides on attributes of users and resources and is the most granular, though configuration can get hard. ReBAC derives permissions from relationships, like Google Drive's account, folder, document chain, and suits consumer-scale apps.

**Author.** Policy languages, which he describes as more configuration than programming: Open Policy Agent's Rego, AWS's open-source Cedar, and OpenFGA for Zanzibar-style ReBAC. A Cedar rule reads like the model itself, a permit with principal, action and resource, plus a when clause such as the principal being one of the resource's editors.

**Analyze, enforce, audit.** A Cedar agent runs as a sidecar and answers is_authorized calls over HTTP. On the frontend, he points to CASL for feature toggling.

## The demo that changes a rule without a deploy

OPAL ties it together with one Docker Compose file: an OPAL server watching a Git repository of policies plus an external data source (mocked with Nginx, standing in for something like a CRM), and an OPAL client wrapping the Cedar agent next to the app. The Node.js blog API has one middleware that always does the same thing: send principal, action and resource to the agent.

Admins can do anything, plain users only GET, writers can POST and PUT. Then he tightens the rule so writers can publish only with more than 1,000 karma, commits it, and OPAL pushes the new policy to the agent. The 800-karma writer gets access denied; the senior writer creates the article. Gabriel Liechtman Manor said at Conf42 JavaScript 2023: "I haven't changed any kind of user data or any kind of application code". A Python app consumes the same service to make the point about language agnosticism.

Permit.io, the commercial layer on top of OPAL with a policy UI, gets a short mention; he says plainly that OPAL is enough to start.

## Who should watch

Backend developers whose Express routes are sprouting permission middleware, and anyone about to add a second service that needs the same rules. The talk is strongest on modelling; the demo shows the policy-as-code loop working in minutes.

## Related Conf42 talks

- Graziano Casto on [a policy-as-code approach to RBAC authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.
- Federico Maggi on [distributed application-level RBAC with OPA](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa) at Conf42 Cloud Native 2022.
- Mohammad Shahbaz Alam on [securing Go APIs with decentralised identity tokens](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization).

[Watch Gabriel Liechtman Manor's talk](https://www.conf42.com/JavaScript_2023_Gabriel_Liechtman_Manor_building_auth_nodejs)

[Watch the talk on YouTube](https://youtu.be/L1XZgoKOImY).

## Watch the talk

[Building Authorization with Node.js: Dos and Don’ts](https://www.conf42.com/JavaScript_2023_Gabriel_Liechtman_Manor_building_auth_nodejs) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
