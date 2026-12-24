# The OWASP Serverless Top 10, mapped to five open source tools

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/owasp-serverless-top-10-open-source-tools

In short: Shlomi Kushchi (Jit) at Conf42 Cloud Native 2023 on covering the OWASP Serverless Top 10 with ZAP, dependency-check, Gitleaks, Prowler and AirIAM

Ten risks, five free tools, one table. At Conf42 Cloud Native 2023, Shlomi Kushchi, System Architect at Jit, takes the OWASP Serverless Top 10 and assigns each risk to an open source scanner: OWASP ZAP, OWASP dependency-check, Gitleaks, Prowler and AirIAM. The takeaway is that a handful of scheduled scans covers most of the list, as long as you know which tool watches which door.

He frames it with a Home Alone metaphor: your application is the house, the family has left, and you need to know where the burglars will try first.

## What changes when the app goes serverless?

Kushchi starts with a typical AWS serverless shape: users hit an API gateway, static assets come from S3, logic runs in Lambda functions, data sits in managed databases. Compared with a classic app, four things differ. The shared responsibility model shifts so that the cloud provider handles the OS, network and platform, leaving you mostly responsible for the application logic. Functions are ephemeral. The attack surface grows, because every function, bucket and third-party service is another entry point. And you get finer-grained control, which is only a benefit if you use it.

The perimeter to protect includes the CI/CD pipeline, user and admin access (MFA, least privilege), public resources such as IPs and buckets, and third-party services.

## How does the Top 10 group?

The list Kushchi uses is the OWASP Serverless Top 10, which reuses the 2017 web Top 10 categories. He sorts the ten into four domains:

- **Your code**: injection, XML external entities, cross-site scripting, insecure deserialization, components with known vulnerabilities.
- **Identity and access**: broken authentication, broken access control.
- **Data**: sensitive data exposure.
- **Logging and monitoring**: security misconfiguration, insufficient logging.

A detail worth stealing from the misconfiguration slide: the risk includes denial of wallet, not only DDoS. Max concurrency and timeouts on a function are a security setting when someone else can trigger it a million times on your bill.

## Which tool covers what?

- **OWASP ZAP** attacks your web app and API from outside, finds SQL injection, XSS and friends, and takes a Swagger/OpenAPI spec. Its blind spot: it only tests what sits behind an API gateway, so async flows go untested.
- **OWASP dependency-check** compares your packages against the NVD. Kushchi's argument for scheduled dependency scans is blunt: because it's open source, it's scanned all the time. "And common threats are common," he adds.
- **Gitleaks** finds secrets in git history. The debug password that slipped into a commit is there forever once pushed. "If you find them, you need to make sure you mitigate it properly, replace the secrets, invalidate them," Shlomi Kushchi said at Conf42 Cloud Native 2023, then check whether anything was compromised and add a pre-commit hook so the next one never leaves the laptop.
- **Prowler** scans the cloud account itself, AWS and Azure, with roughly 200 checks and AWS Organizations support. It covers what ZAP can't see: internal resources, async flows without an API gateway, unencrypted storage, missing CloudTrail logs.
- **AirIAM** from Bridgecrew compares IAM roles and policies with what CloudTrail says was actually used, and flags the excess.

Least privilege shows up in almost every row. For injection, ZAP detects the missing input validation and AirIAM limits the blast radius if one slips through. The same few tools keep reappearing across risks, which is the point: you don't need ten products for ten risks.

## Where does Jit come in?

The last few minutes are the vendor part: Jit orchestrates these same open source tools as a security plan defined as code, per environment, triggered by events or schedules, with guidance on fixing what they find. It is brief, and everything before it works without Jit.

## Who should watch

Teams running Lambda-style workloads who want a starter security checklist with a free tool per line. Security specialists will find the material familiar; the value is the mapping, which makes a good one-page plan for a team that has none.

## Related Conf42 talks

- Tal Melamed's [Serverless Security Top 10](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security) at Conf42 Cloud Native 2022.
- Tal Melamed on [automatic serverless security testing](https://www.conf42.com/DevSecOps_2021_Tal_Melamed_serverless_security_testing_secure_apps) at Conf42 DevSecOps 2021.
- Kenneth DuMez on [why static shared secrets in GitHub Actions are a bad idea](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions) at Conf42 DevOps 2023.

[Watch Shlomi Kushchi's talk](https://www.conf42.com/Cloud_Native_2023_Shlomi_Kushchi_defending_apps_serverless_top_10)

[Watch the talk on YouTube](https://youtu.be/MkRb16rBCC8).

## Watch the talk

[Defending Your Cloud Native Apps Against the Serverless Top 10](https://www.conf42.com/Cloud_Native_2023_Shlomi_Kushchi_defending_apps_serverless_top_10) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
