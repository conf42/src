# Azure security starts with deleting your storage account keys

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/azure-security-stop-using-account-keys

In short: Radu Vunvulea (Endava) at Conf42 DevSecOps 2022 on Azure security practices - Key Vault, RBAC, short-lived SAS tokens, column encryption and WAF

Moving to Azure doesn't move your security to Microsoft, and the leadership that budgets as if it does is where most cloud breaches start. At Conf42 DevSecOps 2022, Radu Vunvulea, Group Head of Cloud at Endava and a Microsoft Azure MVP who has run commercial workloads on Azure since 2011, walks through the security practices he sees missing most often in real projects, from secrets and role-based access to storage, SQL and edge protection.

It's a practitioner's checklist rather than a deep architecture talk, built from things he keeps finding on customer systems.

## Why the shared responsibility model still needs saying

Engineers know it. Management often doesn't, and assumes the cloud provider handles security once the contract is signed, so nobody funds hardening. The provider covers the physical data centre and the fabric; the network, VMs, configuration, workloads and data are yours. His framing for everything that follows: four pillars (networking, operations, monitoring, cloud platform), then storage, data, compute and identity on top, then the application.

He backs the urgency with three numbers: around 80% of security breaches involve privileged credentials, around 49% of databases are not encrypted, and around 25% of organisations have cryptojacking activity in their environment. The first one has an uncomfortable example: does your product manager really need access to the subscription, the repo and the pipelines?

## Secrets: Key Vault, then never a password again

Every secret needs a policy for where it lives and how it's encrypted. On Azure that means Key Vault (or Dedicated HSM for stricter compliance), with separate vaults for anything holding real customer data and for dev and test. Accessing a vault still needs credentials, so store the client ID, secret and tenant ID in the developer's user-scoped environment variables, not in files.

Better still, skip credentials altogether. With Azure RBAC and managed service identities, an Azure Function can reach Azure SQL or Storage with no username or password stored anywhere. A role assignment ties together the principal (user, group or service), the role and the scope, down to read-only access on specific tables, so a compromised function stays boxed in. The learning curve is real; the payoff is that there's nothing left to steal.

## Keep secrets out of the repo

Working from home means a developer clicks one bad link and an attacker has the app repo, the infra repo and maybe the subscription. Scan every push and pipeline run, and reject commits that contain an Azure storage key or a database password, whether in Terraform, ARM, C# or Java. He compares several scanners and picks two: git-secrets, easy to set up and great for teaching, but basic once you need custom rules; and SpectralOps, paid, with a strong UI for reporting and an ML engine that cuts false positives, more suited to large programmes with several teams on one repo.

## Configuration is sensitive even without secrets

Application configuration reveals how the system talks to itself. His example: an attacker with config access flips logging to verbose and reads the architecture out of the logs. Centralise it in Azure App Configuration (or AWS AppConfig) and store Key Vault references instead of values, so reading a secret needs access to both services. Each component can be limited to its own secrets.

## Storage and SQL: the basics people still skip

He still sees projects authenticating to storage with the account name and key. As Vunvulea said at Conf42 DevSecOps 2022, "Don't use accounting key." For third parties, use shared access signatures scoped to specific rights, an IP and a short window; he recommends five to 15 minutes, because issuing another one is cheap. For long-lived service access, use RBAC. Storage firewall rules are crude, which he describes as "Windows XP firewall like because basically you are just whitelisting the IPS", but they still shrink the attack surface.

For Azure SQL: encrypt data and backups (he once watched a security specialist crack a SQL backup's password hash in a 90-minute session using tools found online), manage firewall IP rules by company ranges rather than each remote worker's home IP, use Azure AD identities, turn on threat detection, and use column- and cell-level protection so support staff can work on databases with customer data without seeing the sensitive columns.

## Push the rest to the platform

Rather than hand-coding OWASP protections into every API, put Azure Application Gateway's WAF in front. Microsoft Defender for Cloud scans the infrastructure for misconfiguration against standards such as PCI DSS 3.2, scores you and often fixes the finding in one click. Azure Advisor adds reliability, performance and cost recommendations on top. His closing pointers: Skyhigh Networks' Azure security guide, Microsoft's security best practices, the Cloud Adoption Framework and the Well-Architected Framework.

## Who should watch

Teams running production on Azure who suspect their basics have gaps, and architects who need a short list to take to management. If you already run managed identities everywhere, the storage and SQL sections are the quickest wins to check.

## Related Conf42 talks

- Josh Armitage on [red teaming AWS](https://www.conf42.com/DevSecOps_2022_Josh_Armitage_red_teaming_aws_practice_preach) at the same event.
- Audrey Long on [secret scanning in Azure DevOps pipelines](https://www.conf42.com/DevSecOps_2022_Audrey_Long_enemies_close_secrets_closer) at the same event.
- Chris Ayers on [CI/CD with GitHub Actions](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions), deploying to Azure, at the same event.

[Watch Radu Vunvulea's talk](https://www.conf42.com/DevSecOps_2022_Radu_Vunvulea_top_13_security_practices_azure)

[Watch the talk on YouTube](https://youtu.be/z_rNQnU1xnU).

## Watch the talk

[Top 13 best security practices for Azure](https://www.conf42.com/DevSecOps_2022_Radu_Vunvulea_top_13_security_practices_azure) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
