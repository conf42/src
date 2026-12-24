# The real secret to dynamic secrets is developer enablement

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/dynamic-secrets-need-developer-enablement

In short: HashiCorp's Rosemary Wang at Conf42 Cloud Native 2025 on application-agnostic vs application-aware patterns for rotating secrets without restarts.

Moving secrets into a secrets manager is the easy part; teaching every application to cope when those secrets change is the job. At Conf42 Cloud Native 2025, Rosemary Wang, Principal Developer Advocate at HashiCorp, showed the two patterns for handling secrets that rotate or expire (application-agnostic and application-aware), demoed both with HashiCorp Vault, Kubernetes and Spring Boot, and landed on a non-technical punchline: there is no magic tool, only developer enablement.

## Rotation is a dependency change

Rosemary's opening is a familiar escalation. Security says no more copy-pasted API tokens, so everything moves into a secrets manager. Now applications fetch secrets over the network. Then a requirement arrives to rotate every 30 days, and every application has to reload and pick up the new version before the old one is deleted. Fine for one app; painful when many share a token.

She sorts secrets into three kinds: **static** (created and deleted by hand), **rotated** (automation creates the new one, you retire the old), and **dynamic** (automation both generates and revokes). Design for dynamic and the same patterns cover the other two. Every flow has the same three steps: authenticate and get the secret, the secret changes, the application reloads. It's the dynamic configuration problem with higher stakes.

## Pattern one: the app never meets the secrets manager

In the application-agnostic pattern, a separate process authenticates to the secrets manager and injects secrets as environment variables or files. The app reads them as it always has. When the secret changes, that process fetches the new one and either the framework live-reloads (Spring Boot and .NET can reload properties from files) or something restarts the app for it.

The demo uses the Vault Secrets Operator on Kubernetes with a Spring Boot payments app. A VaultAuth resource authenticates with a Kubernetes service account. A static secret (a payments processor username and password) and a dynamic database credential are synced into Kubernetes secrets, injected as environment variables, with a rollout-restart target on the deployment. The database credential has a three-minute lease for demo purposes, and after rotation the pods restart with a fresh username and password. No code changes.

A practical tip from her: if you're new to leases, rotate at about two-thirds of the lifetime, leaving time to confirm the app works before the old credential expires.

## Pattern two: the app does it itself

Some teams can't accept even a rolling restart, or don't run in containers at all. In the application-aware pattern the code authenticates to the secrets manager, tracks expiry (a timer or an event subscription), gracefully closes connections using the old credential, opens new ones, and retries and caches the existing secret if the secrets manager is unreachable.

Her Spring demo uses Spring Vault and Spring Cloud Vault: scheduled context refreshes for the static secret, a lease-expired event listener for the dynamic one. The step teams forget is re-injecting the new credential into the objects that use it. Reloading properties isn't enough; the Java DataSource has to be rebuilt, or the app keeps connecting with the old password. Spring's refresh scope rebuilds it and restarts the Hikari pool.

## Choosing, and the actual secret

Agnostic suits many languages and maximises platform automation, and rolling restarts barely matter with several replicas. Aware suits organisations standardised on one framework who want control over performance and behaviour, at the cost of refactoring and testing every codebase. Most end up with both: one team she worked with went application-aware and still needed the agnostic route for about 20% of apps.

Before choosing, assess runtimes, frameworks, availability needs, and every secret type with its rotation frequency. Then enable developers: document the patterns, publish code examples, hold office hours, and do live refactors with real teams. Those surface the surprises, like a codebase that didn't use bean annotations, so refresh didn't work, or GraalVM native images where reflection wasn't available.

## Who should watch

Platform engineers rolling out a secrets manager, security teams writing rotation policies, and Java developers who've been told their database password now expires. The demos are Vault-specific, but the patterns apply to any secrets manager.

## Related Conf42 talks

- [Michael Levan on Kubernetes secret management with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault), a closer look at the Kubernetes setup.
- [Venkata Velavarthipati on workload identity and secretless OIDC](https://www.conf42.com/DevSecOps_2026_Venkata_Velavarthipati_workloadidentity_oidc_secretless), for removing some secrets altogether.
- [Alex Soto on the secret of Kubernetes secrets](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret), what a native Kubernetes Secret does and doesn't protect.

[Watch Rosemary Wang's talk](https://www.conf42.com/Cloud_Native_2025_Rosemary_Wang_secrets_handling_security)

[Watch the talk on YouTube](https://youtu.be/3EUfAsySEtw).

## Watch the talk

[The Secret to Handling Dynamic Secrets](https://www.conf42.com/Cloud_Native_2025_Rosemary_Wang_secrets_handling_security) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
