# A production front end on AWS, written in TypeScript with CDKTF

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/cdktf-typescript-frontend-on-aws

In short: Denis Artyuhovich (DAZN) at Conf42 JavaScript 2021 on building S3, Route 53, CloudFront and ACM hosting for a JS app with CDK for Terraform in TypeScript

For a lot of front end engineers, infrastructure as code is still something the platform team does in a language they never learned. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Denis Artyuhovich, Senior Software Engineer at DAZN, set out to change that: in one talk, he builds production-ready hosting for a React app on AWS, in TypeScript, using CDK for Terraform (CDKTF), and explains each AWS service as it goes in.

It's a live, step-by-step build. By the end the app sits in a private S3 bucket behind CloudFront, on a custom domain with an SSL certificate, with Terraform state stored remotely.

## Why automate the clicks at all?

At DAZN, a sports streaming service running on smart TVs, phones, laptops and consoles, he describes hundreds, probably thousands of features and infrastructure changes that can land several times a day. Doing that by hand means someone forgets to document a checkbox, or the AWS console UI changes and someone ticks the wrong box and the site goes down. "It's increasingly crucial to automate literally everything, what can be automated," Denis Artyuhovich said at Conf42 JavaScript 2021.

He contrasts imperative scripts (full control, but you maintain every step, and it scales badly) with declarative tools, where you describe the end state and providers do the work. Terraform is the declarative one, with more than 1,000 providers, and CDKTF lets you write it in TypeScript.

## Step one: a bucket, deliberately insecure

The project starts with Create React App and the TypeScript template, then `cdktf init` with the TypeScript template in a terraform folder. The first errors come from the React project's types and go away with `skipLibCheck` set to true in the tsconfig. The AWS provider goes into `cdktf.json`, and `main.ts` holds a class extending `TerraformStack`.

The first resource is an S3 bucket named after the domain, configured as a website with an index document and a public-read ACL, "because who cares about security, right?" he jokes, promising to fix it later. He does. The loop is build, synth, then `terraform init` once and `plan` and `apply` thereafter. Deployment of the app itself stays separate: an `aws s3 sync` of the build folder, because deploys happen far more often than infrastructure changes and usually belong to CI or a deploy dashboard.

## Why did the DNS step fail on purpose?

Next comes Route 53: a hosted zone for a subdomain and an A record aliasing to the bucket. The apply fails at validation, intentionally. He bought the domain from a different registrar, which he calls a common case, so the hosted zone's NS values have to be copied to that registrar by hand (his has no API and no Terraform provider). Wait for the name servers to update, rerun apply, done.

## CloudFront, a wildcard certificate and no public bucket

A bucket in us-east-1 is slow for users far away, and there's no HTTPS. So he adds an ACM wildcard certificate with its DNS validation record and validation resource. ACM for CloudFront requires the us-east-1 region, so if your bucket lives elsewhere you need a second provider. Then a CloudFront distribution with the bucket as origin, a default root object, no geo restrictions yet, default cache behaviour for GET, HEAD and OPTIONS only, a redirect to HTTPS and a default TTL of one day. Ordered cache behaviours can override that per path, for example to never cache `index.html`. Route 53 now aliases to the distribution.

Finally, security: an origin access identity, a policy document allowing it to get and list objects, and a bucket policy attaching it. Redeploy the files without the public ACL, and the S3 URL returns access denied while the domain keeps working through CloudFront.

## State belongs in a remote backend

Working alone, local state is fine. With a team it needs a shared home, and not GitHub, since state holds sensitive information. Terraform supports DynamoDB, S3 and its own cloud. He adds an S3 backend with three parameters (a separate bucket, a key and a region), runs `terraform init` again, and lets it copy the local state over.

## Why TypeScript instead of HCL?

No new language to learn; autocomplete and typings that replace trips to the Terraform docs; real modules, functions and array methods instead of one folder of HCL where you can't tell what depends on what; sharing through npm; and tests in the same language. He also wants front end teams to own monitoring and alerting as code (New Relic, Sentry, PagerDuty).

His caveat is fair: Terraform is mature, but CDKTF was still in beta at the time. The synthesized Terraform JSON is the stable part. If minor CDK issues are unacceptable, stay on HCL and migrate later.

## Who should watch

Front end developers who deploy to AWS and want to understand what's underneath, and teams that want infrastructure in the same language as their app. If you already run Terraform, the CDKTF workflow and TypeScript structure are the new parts.

Related Conf42 talks:

- Roy Tal on [infrastructure as code with the CDK](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac) at Conf42 Cloud Native 2022.
- Robert Hoffman on [cdk8s instead of YAML engineering](https://www.conf42.com/JavaScript_2022_Robert_Hoffman_stop_being_yaml_engineer_cdk8s) at Conf42 JavaScript 2022.
- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices) at Conf42 Cloud Native 2023.

[Watch Denis Artyuhovich's talk](https://www.conf42.com/JavaScript_2021_Denis_Artyuhovich_IAC_AWS_TypeScript)

[Watch the talk on YouTube](https://youtu.be/8VOTE2FfrDo).

## Watch the talk

[Infrastructure As Code for JS applications on AWS with TypeScript](https://www.conf42.com/JavaScript_2021_Denis_Artyuhovich_IAC_AWS_TypeScript) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
