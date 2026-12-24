# When Apex is too slow, Salesforce Functions bring Node and Java

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/salesforce-functions-elastic-compute

In short: Alba Rivas (Salesforce) at Conf42 Cloud Native 2022 on Salesforce Functions, elastic Node.js and Java compute built on Kubernetes and Buildpacks

Finding the five schools closest to a point, out of a JSON file with thousands of them, is the kind of job you don't want running inside a CRM transaction. At Conf42 Cloud Native 2022, Alba Rivas, Principal Developer Advocate at Salesforce, showed how Salesforce Functions moved that kind of compute-heavy work out of Apex into elastic Node.js and Java functions that still run next to your Salesforce data. It's a clean, demo-led walkthrough: anatomy, invocation, deployment.

## What is a Salesforce Function?

She starts with the generic definition: "A function is a short lived executable that is invoked on demand." Serverless, so nobody manages servers, and elastic, so it takes more or fewer resources as demand changes.

For non-Salesforce people she adds the context. Salesforce is a CRM (sales, service, marketing, commerce) and an application platform. You build on it with low-code tools or with code: Lightning Web Components in JavaScript on the front end, and Apex, an object-oriented, Java-like language, on the back end. Functions, available since late 2021, added a second back-end option.

Three things set them apart, in her telling. They run inside the Salesforce trust boundary and work with your records (accounts, leads, whatever you store) through an SDK. Alba Rivas said at Conf42 Cloud Native 2022: "Your data never goes out from Salesforce, which means that it's going to be safe." And you write them in JavaScript or Java instead of Apex.

## What's it built on?

The interesting part for a cloud-native crowd: open source all the way down. Kubernetes runs the containers, Cloud Native Buildpacks turn function source code into container images, and the CloudEvents specification standardises the event payloads.

## Anatomy of a function

The Node.js demo's entry point is index.js. It loads the JSON of schools with latitude and longitude, then exports an async function taking three parameters:

- **event**: the payload the function was invoked with, here a latitude and longitude.
- **context**: the link back to Salesforce, used to query or write records.
- **logger**: logging, which can feed a log drain.

The function computes the nearest schools and returns them. The Java version is near-identical: override an apply method that takes the event and context, with Log4j handling logging.

Why a function and not Apex? Because finding the nearest points is compute-intensive, which is the reason she gives for doing it outside Apex.

## How do you invoke and deploy one?

Functions are invoked from Apex, synchronously or asynchronously; at the time that was the only entry point, with more planned. Synchronous: instantiate the function by project and function name, call invoke with a payload, get the result. Asynchronous: the same call with a callback that runs when it finishes. A Lightning Web Component or a low-code screen calls the Apex.

Deployment uses the Salesforce CLI and VS Code extensions:

1. Create a scratch org, an ephemeral development environment.
2. Create a compute environment, the Salesforce-managed Kubernetes and Buildpacks infrastructure where functions run, linked to the org.
3. Commit to git, since deploys use git-tracked changes, much like Heroku.
4. Run sf deploy functions against the org.

In the demo, a Lightning Web Component takes her current location and returns the ten nearest schools. Functions also run locally for testing, which saves a lot of deploy-and-wait.

## Who should watch

Salesforce developers who have hit Apex limits, and platform engineers curious how a SaaS vendor packaged Kubernetes, Buildpacks and CloudEvents into a FaaS product. A note from the present: Salesforce has since retired Functions, so watch this for the design and the integration pattern rather than as a getting-started guide. The sample code lived in the Functions Recipes repo under trailheadapps on GitHub.

## Related Conf42 talks

- Tal Melamed on [the serverless security top 10](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security), at the same event.
- Luciano Mammino on [writing Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.
- Karan Jagtiani on [DevOps and serverless with Knative](https://www.conf42.com/Kube_Native_2023_Karan_Jagtiani_devops_serverless_knative).

[Watch Alba Rivas's talk](https://www.conf42.com/Cloud_Native_2022_Alba_Rivas_elastic_compute_salesforce_functions)

[Watch the talk on YouTube](https://youtu.be/nC2Rrfhol1s).

## Watch the talk

[Elastic Compute with Salesforce Functions](https://www.conf42.com/Cloud_Native_2022_Alba_Rivas_elastic_compute_salesforce_functions) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
