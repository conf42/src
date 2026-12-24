# SAST sees three apps where your serverless system has one

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/serverless-security-testing-needs-the-cloud

In short: Tal Melamed (Contrast Security) at Conf42 DevSecOps 2021 on why SAST, DAST and IAST miss serverless flows, and testing from inside the cloud instead

The classic application security toolbox was built for an HTTP request going in and a response coming out, and serverless apps mostly do neither. At Conf42 DevSecOps 2021, Tal Melamed, Senior Director of cloud native security research at Contrast Security, walks through why SAST, DAST and IAST each fall short on AWS Lambda, and argues for testing that connects to the cloud account and simulates events against the functions themselves.

He has been in serverless security for about five years, through two startups that were acquired (one by Check Point, one by Contrast Security), and he leads the OWASP Serverless Top 10 project. The last part of the talk shows his employer's approach, so expect a vendor section; the first two thirds stand on their own.

## What changes when there is no server?

A small serverless application, he says, already means a couple of dozen APIs and functions, 200 to 300 resources in total, and he has seen customers with millions. Everything is event-driven: a file upload, a database row change, an IoT rule or a log line can run your code. "The problem is that where your code is could also be your mistakes," Tal Melamed said at Conf42 DevSecOps 2021.

He lists the Lambda details that matter for an attacker. The environment is read-only except for `/tmp`. You cannot SSH in. Execution data is supposed to be temporary, but AWS recycles warm environments between invocations, so anything your code leaves in `/tmp` can be read by the next event if the code is exploitable. The code itself and the function's credentials both sit inside the runtime, the credentials as environment variables.

## Least privilege, one function at a time

The single biggest problem is the policy attached to each function. A function that only writes one item should get `PutItem` on one table, with the table taken from the environment variable, not a wildcard action on a wildcard resource. That way an attacker who manages to run arbitrary code gets blocked by the cloud when they try a scan or a delete.

Easy for one function, hard at scale, and the internet does not help. He shows the Stack Overflow answers that fix an access-denied error by granting `dynamodb:*`, or by attaching the AWSLambdaFullAccess managed policy, which included wildcards across CloudWatch, DynamoDB, Lambda, logs and S3 before AWS deprecated it.

## You lose the perimeter

In a monolith, input validation, DLP, IPS and the firewall all sit at the load balancer. Serverless removes that choke point, since a function can be triggered by a database change with nothing in between. "When you talk about serverless, you lose the perimeter," Tal Melamed said at Conf42 DevSecOps 2021. Security has to move into each function, and with hundreds of functions, anything done by hand simply will not get done.

His risk list mirrors the OWASP work: event injection, broken authentication, sensitive data exposure, over-privileged functions, vulnerable dependencies, insufficient logging, open resources, denial of service and denial of wallet, insecure shared space and insecure secret management.

## Why the usual scanners miss it

He takes a three-function iRobot registration flow from an AWS case study and runs the traditional tools against it in his head:

- **SCA and image scanning** covers around 10% of the app, and only finds problems you imported.
- **IaC scanning** is as far left as you can go, but sees configuration only, with zero code coverage and no prioritisation.
- **IAST** needs a server to instrument; on Lambda it is overkill.
- **SAST** sees three separate apps, because the queue that links the functions lives in configuration, not code. No source, no sink, plenty of false positives and false negatives.
- **DAST** can only hit the one function with an API, and gets back a 200 or a 403 while the rest of the flow happens out of sight. In one 200-function system he saw, about ten had APIs.

## Testing from inside the account

The alternative he presents connects to the account through a CloudFormation template, discovers resources, triggers and policies, builds a graph of what talks to what, then simulates events against each function and checks the cloud to see whether the attack worked, such as a file written or a table touched. It re-runs on every deployment and can generate least-privilege policies from what the code actually needs. He also mentions his earlier Black Hat demo of hacking a Lambda function by talking to an Alexa device.

For hands-on practice, he points to DVSA, the Damn Vulnerable Serverless Application he created, which deploys in a few clicks. Install it in a throwaway AWS account, never in one holding real data.

## Who should watch

AppSec engineers inheriting a serverless estate, and Lambda developers who copy IAM policies from Stack Overflow. Skip the last ten minutes if product demos are not your thing.

## Related Conf42 talks

- Tal Melamed's follow-up on [serverless security](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security) at Conf42 Cloud Native 2022.
- Gunnar Grosch on [serverless chaos with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) at Conf42 Chaos Engineering 2022.
- Efi Merdler-Kravitz on [CI/CD for serverless](https://www.conf42.com/Cloud_Native_2021_Efi_MerdlerKravitz_cicd_serverless) at Conf42 Cloud Native 2021.

[Watch Tal Melamed's talk](https://www.conf42.com/DevSecOps_2021_Tal_Melamed_serverless_security_testing_secure_apps)

[Watch the talk on YouTube](https://youtu.be/5ymvUCfU-A4).

## Watch the talk

[Automatic serverless security testing: Delivering secure apps continuously](https://www.conf42.com/DevSecOps_2021_Tal_Melamed_serverless_security_testing_secure_apps) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
