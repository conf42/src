# Your app thinks it's talking to S3. It's talking to Google Cloud

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/cloud2021/cloud-sidecar-translates-aws-to-gcp

In short: Lawrence Finn (Cloud Sidecar) at Conf42 Cloud Native 2021 on breaking vendor lock-in by translating AWS API calls to Google Cloud in a sidecar

The usual answer to a make-us-multi-cloud mandate is an abstraction library per service per language, which is a lot of libraries. At Conf42 Cloud Native 2021, [Lawrence Finn](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar), author of Cloud Sidecar, showed the opposite approach: leave the application alone, point its AWS SDK at a local sidecar, and let the sidecar translate S3, SQS, Kinesis, DynamoDB and Redshift calls into their Google Cloud equivalents.

It is the author presenting his own open source project, so expect enthusiasm, but it comes with a working demo and a production story.

## Why go multi-cloud at all?

The talk opens with a CTO who read an article over breakfast and wants multi-cloud by the end of the half. Past the joke, Larry Finn gives real reasons: rising cloud bills and the leverage of being able to move; redundancy when your provider's status page says everything is fine and half the internet disagrees (though he says multi-region in one cloud is the sensible first step); picking each cloud's best service; and customers who won't work with you because of who hosts you, such as an ad tech prospect that won't touch a vendor on Google Cloud.

He splits the job in two. Infrastructure is mostly solved with Terraform or Kubernetes. Software is the hard part.

## Why not just write an abstraction layer?

Because it multiplies. Wrapping boto and google-cloud-storage behind one interface is fine for one Python app. Now add Go, Scala, Node.js, Java and something esoteric, and services like S3, SQS, Kinesis, DynamoDB and Redshift: n languages times m services worth of wrappers. Then roll that out across 1,500-plus microservices, each using the SDKs slightly differently.

## How does Cloud Sidecar work?

It runs next to the application in the sidecar pattern, on localhost on an EC2 box or as a sidecar container in a Kubernetes pod. The app's own cloud library is configured to talk to localhost. An HTTP router exposes each API on its own port and sends requests to a handler (S3, SQS, Kinesis), which either passes the call through to AWS or translates it to Google Cloud and dresses the response back up as AWS. Because it translates wire APIs, it works with any language that has a cloud library.

He wrote it in Go for a small memory and CPU footprint. "It's not like JVM, which will eat all the memory on your machine," Lawrence Finn said at Conf42 Cloud Native 2021, adding that Go's simplicity also makes the project easier for contributors.

## What does the demo show?

A PNG-to-JPG converter: a Scala Play front end uploads to S3 and drops a message on SQS; a Python worker reads SQS, converts the image and writes the result to S3. Both talk to the sidecar on localhost. With the sidecar pointed at AWS, both files land in the S3 bucket. Restart the sidecar with a GCP config (it can reload config live, the restart is for the demo) and the next upload goes to Google Cloud Storage through Pub/Sub, without touching the Scala app or the worker.

## Where do the clouds disagree?

The interesting part is the gaps. S3 multipart upload has no GCS equivalent, so the sidecar mimics it with GCS compose (combine). Going the other way, GCS resumable upload and combine are faked using S3 primitives. SQS is a worker queue, Kinesis is offset-based like Kafka, and Pub/Sub sits in between with topics feeding many subscriptions. DynamoDB has both query and scan where Datastore has one call, and its nested JSON filter and update syntax has no direct match. For big data the sidecar speaks the Postgres wire protocol, so a JDBC client aimed at Redshift can be translated to BigQuery SQL, with stored-procedure-style plugins for queries that don't translate well.

The community edition covers S3/GCS both ways, SQS and Kinesis to Pub/Sub, plugins and middleware; DynamoDB, Redshift and StatsD/Datadog metrics were in the enterprise edition at the time.

## Does anyone run it?

Yes. His day job is at ActionIQ, a customer data platform that ran on AWS until customers asked for Google Cloud. The sidecar let them support both with very little code change, and they shipped multi-cloud before the deadline. It had been in production for many months by the time of the talk.

## Who should watch

Teams with heavy AWS SDK usage across many services facing a second-cloud requirement. The translation caveats are the real value even if you never run the tool.

## Related Conf42 talks

- Adrienne Tacke on [multi-cloud clusters](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters) at the same event.
- Leonardo Murillo on [GitOps for multi-cloud with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2).
- Arun Pandiyan Perumal on [managing multi-cloud](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Pandiyan_Perumal_managing_multi_cloud) at Conf42 SRE 2025.

[Watch the talk on YouTube](https://youtu.be/2LMFVjv6kJo).

## Watch the talk

[Enabling multi-cloud and breaking vendor lock-in with Cloud Sidecar](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
