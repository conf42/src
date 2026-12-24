# A production-ready AWS app for about $3 a month

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ultra-budget-aws-lambda-postgres-ec2-perelyn

In short: Maksymilian Kalek of Perelyn at Conf42 Cloud Native 2025 on a cheap AWS stack with S3, CloudFront, Cognito, Lambda Powertools and Postgres on EC2.

The cheapest AWS resource is the one that is not running. At Conf42 Cloud Native 2025, Maksymilian Kalek, a full-stack AI software engineer at Perelyn, showed the stack his team uses to run real applications for pennies, and closed with an AWS bill for an app in its MVP phase that came to about $3 for the month.

It is a practical, opinionated talk for indie developers, startups, side projects and any cost-conscious team building an MVP. Maksymilian is clear that a multinational will not notice the savings; a two-person team will.

## The stack, from the browser down

The architecture is deliberately modular, and he contrasts it with AWS Amplify, which he finds locks you into a specific service rather than just a vendor.

- **Deploy:** GitHub Actions for pipelines and AWS CDK for infrastructure as code, so nobody clicks around the console.
- **Frontend:** a React build in an S3 bucket behind CloudFront, which gives you HTTPS and global caching without a custom domain, priced per traffic volume you are unlikely to hit.
- **Auth:** Cognito, called from the frontend with the Amplify JavaScript libraries (not the Amplify service, he is careful to point out).
- **API:** API Gateway as a proxy and authorisation layer in front of a single Lambda.
- **Data:** DynamoDB where it fits, and PostgreSQL on a small EC2 instance where you need SQL.

## Lambda Powertools beats a wall of if-statements

When API Gateway proxies every request to one Lambda, something has to route by method and path. Maksymilian admits he once did that with a long chain of if-else checks on path strings and regrets it. Running Flask or FastAPI inside Lambda through wrapper libraries works, but he calls it a messy workaround that drags in a framework built for long-running servers.

His answer is AWS Lambda Powertools for Python: Flask-style route decorators designed for Lambda's event model, plus logging, tracing, validation, parsing and typing. Event handling is his favourite feature, and the one that makes a single-Lambda API maintainable.

The trade-offs he lists are honest: cold starts of a couple of seconds for large functions that have been idle, stateless execution, and deployment size limits.

## Skip RDS, run Postgres yourself

The database advice is the spiciest. DynamoDB is his default: pay per request and storage, low latency, a flexible schema (keep the model in your application code; migrations become Python scripts). When you need relational data, RDS costs at least 15 to 20 a month even while idle. A small self-managed EC2 instance running PostgreSQL costs a few dollars a month and can host extras such as vector stores. The price is that backups and maintenance are your job, which he thinks is worth it for low-traffic apps once it is set up.

## The bill

The closing slide is an AWS bill for one of Perelyn's applications, totalling about $3 for the month. Maksymilian's caveat is fair: more traffic means a bigger bill, but nothing like a production RDS cluster unless you suddenly scale to hundreds of thousands of active users. His rule: use serverless services as much as possible, except the ones that charge you around the clock just for existing.

## Who should watch

Builders of MVPs, side projects and internal tools on AWS, and anyone whose RDS line item is larger than their traffic justifies. If you run at enterprise scale with strict operational requirements, the self-hosted Postgres advice will not apply to you.

## Related Conf42 talks

- [Sam Williams (Complete Coding) on building a serverless-first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days) at Conf42 Cloud Native 2023.
- [Durgaprasad Budhwani (Tech9) on cost-effective apps with gqlgen and AWS Lambda](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda) at Conf42 Golang 2023.
- [Ran Isenberg (CyberArk) on smart AWS feature flags in CI/CD](https://www.conf42.com/DevSecOps_2022_Ran_Isenberg_level_up_cicd_smart_aws_feature_flags) at Conf42 DevSecOps 2022.

[Watch Maksymilian Kalek's talk](https://www.conf42.com/Cloud_Native_2025_Maksymilian_Kalek_aws_cost_efficiency), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/Sss_IEr8PWA).

## Watch the talk

[Ultra-Budget AWS: Running Scalable Apps for Pennies](https://www.conf42.com/Cloud_Native_2025_Maksymilian_Kalek_aws_cost_efficiency) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
