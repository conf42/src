# Serverless lost the perimeter, so your function has to defend itself

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/owasp-serverless-top-ten-walkthrough

In short: Tal Melamed (Contrast Security) at Conf42 Cloud Native 2022 on the serverless security top 10 and a Lambda exploit triggered by an email file name

A file name in an email turned a call-for-papers system's private S3 bucket public. That's the demo at the centre of Tal Melamed's Conf42 Cloud Native 2022 talk, where the Senior Director of Cloud Native Security Research at Contrast Security walked through the serverless security top 10. His thesis: serverless hands the servers to the cloud provider, but your code still runs, still has bugs, and now has no perimeter to hide behind.

Melamed has worked on serverless security for years, including at the testing startup he co-founded before Contrast acquired it, and it shows. This is a practitioner's list with AWS examples throughout.

## Why serverless security is different

A real serverless app is a tangle of Lambdas wired to API Gateway, S3, DynamoDB, SNS, SES, IoT rules and more, with no single logic flow to guard. Functions are read-only, ephemeral environments with a writable /tmp folder, no SSH, and their permissions sitting in environment variables as keys. Forrester, he notes, put regular serverless use at a quarter of developers.

The structural problem is the entry points. Tal Melamed said at Conf42 Cloud Native 2022: "because actually with serverless we kind of lost the perimeter." You don't control the network in front of the function, so the code has to secure itself.

## The first six, in order

1. **Event injection.** Classic SQL, NoSQL, command and code injection, arriving from new places: S3 files, emails, MQTT, pub/sub, even voice commands through Alexa. The rule hasn't changed: "never trust, pass or make any assumption regarding input." Validate with allow-lists inside the function, and use API Gateway JSON models where you can.
2. **Broken authentication.** Functions are stateless and often reachable through side doors. His diagram shows a locked-down Lambda that an open SES or SNS trigger can still invoke. Use Cognito or another identity service, signed JWTs, and assume zero trust.
3. **Sensitive data exposure.** Data left in /tmp, unencrypted environment variables, public buckets, and the source code itself living in the environment. Delete /tmp files after use, encrypt with KMS, use a secrets store, and let Macie find sensitive data in buckets.
4. **Over-privileged functions.** His favourite. He thinks "more than 90%" is too kind: "I'd say more than 95% or 99% are misconfigured." The blast radius of every other bug is set by the function's IAM role. His example goes from s3 wildcard on action and resource, to one bucket, to a single GetObject on one bucket. Doing that by hand only works for a handful of functions; automate it.
5. **Vulnerable dependencies.** Small functions pull in big dependency trees. Scan before deploying, patch or replace.
6. **Insufficient logging and monitoring.** CloudWatch is there by default, but with millions of invocations you need automation to learn anything from it.

## How does an email become a public bucket?

The demo targets a CFP system: you email a PDF, a Lambda stores it in S3 and replies. Send a known-malicious PDF and a second Lambda flags it with a VirusTotal link. Then Melamed sends a file whose name carries a command injection. The scanning function downloads and runs his payload, which does two things. It emails the sender a fake acceptance with a $300 honorarium link, a ready-made phishing campaign against every other submitter. And it flips the submissions bucket to public, so he can browse and download everyone's papers.

None of it needed the attacker to reach the function directly. The email service did that for him, and the function's broad permissions did the rest.

## The last four

- **Open resources**: queues, SNS topics, buckets and API Gateways simply left open.
- **Denial of service versus denial of wallet**: Lambda had a 1,000 concurrent executions limit per account at the time, so a flood can starve every function, and because you pay per invocation, an unauthenticated endpoint hammered for a week shows up on the bill.
- **Insecure shared space**: warm runtimes are recycled between invocations, so whatever one request left in /tmp, the next may read.
- **Insecure secret management**: hard-coded secrets are common because stateless functions make storage awkward. Use a secrets manager or a vault, or at least encrypted environment variables.

## Who should watch

Anyone shipping Lambdas who has never asked what their functions are allowed to do. For practice, he points to OWASP's Damn Vulnerable Serverless Application, deployable in one click, never into a production account. The close covers Contrast's own testing approach, briefly.

## Related Conf42 talks

- Tal Melamed's earlier [serverless security testing talk](https://www.conf42.com/DevSecOps_2021_Tal_Melamed_serverless_security_testing_secure_apps) at Conf42 DevSecOps 2021.
- Josh Stella on [cloud control plane compromise attacks](https://www.conf42.com/Cloud_Native_2022_Josh_Stella_cloud_control_plane_compromise_attacks), at the same event.
- Erez Berkner on [what to do when DynamoDB explodes](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide).

[Watch Tal Melamed's talk](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security)

[Watch the talk on YouTube](https://youtu.be/9UX7oPPqc8E).

## Watch the talk

[Serverless Security Top 10](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
