# Skip the staging cluster, route by header inside dev

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/one-cluster-dev-test-header-routing

In short: Aleksandr Tarasov and Dmitry Ulianov (Cenomi) at Conf42 DevOps 2024 on merging dev and test into one cluster with header routing, per-branch Pub/Sub and DBs

The obvious answer when the CTO asks where testing happens is another cluster between dev and prod. At Conf42 DevOps 2024, [Aleksandr Tarasov](https://www.conf42.com/DevOps_2024_Aleksandr_Tarasov_Dmitry_Ulianov_cocktail_of_environments_mixtest), Principal Platform Engineer, and Dmitry Ulianov, Director of Platform & Infrastructure, both at Cenomi, argued for the opposite: one physical cluster holding a production-like stable dev plus any number of branch and release-candidate versions, selected per request by a routing header. They cover the three hard parts, request routing, event routing and data isolation, and they are frank about the cost in people's heads.

## What were they trying to fix?

Four goals: an always-stable test environment, a smaller gap between developers and QA (developers ignore a QA-only environment), parallel testing where two testers don't trample each other, and keeping it as simple as possible. The background pressure is microservice sprawl. "If you have hundreds of microservices, it's becoming quite tricky and hard to keep it stable," Aleksandr Tarasov said at Conf42 DevOps 2024.

The design has one physical cluster with several logical environments. **Stable dev** always runs every service at its production version and receives all default traffic. **Branch dev** lets each developer deploy a feature branch next to it. **Release candidate dev** holds every new release before it moves on.

## How does a request find your branch?

Through a header, `x-service-route`, carrying the service name and a reference: `payment-service:mp-101` sends payment calls to the branch built from feature MP-101, while every other hop in the call chain goes to stable. Front-end testers use a cookie of the same name, which Nginx unpacks into the header. Chain several pairs to test multiple branches at once, and QA uses the fixed reference `rc` for release candidates.

They implement it with Istio. Each stable service ships an Istio VirtualService through the common Helm chart. The snag is that branches and release candidates are separate Helm releases and cannot all manage one VirtualService, so they use a VirtualService merge operator: every branch deploys a small patch resource that adds its header-match route to the target VirtualService.

## What about webhooks from the outside world?

Third parties know nothing about your branches. Changing the webhook URL on the provider side would break the stable version. A fake of the external service works and makes tests independent of the provider being up. They chose a smart proxy instead: outbound calls go through it, it stores a correlation ID (an order or payment ID) in an in-memory key-value store, and routes the callback to the right branch or release candidate. That keeps genuine end-to-end tests against the real provider.

## Events are the harder half

Background events from cron jobs and producers don't carry HTTP headers, and the test matrix doubles: a new consumer version may need events from a stable producer, and a new producer version may need a stable consumer.

Their answer is still one topic, but subscriptions per release candidate and per branch, since a shared branch subscription would let developers interfere. Release candidate subscriptions are static, created by changing the Pub/Sub module in their service catalog's state machine. Branch subscriptions are dynamic: a service they call Environment Hub registers the branch on its first pipeline run, the Pub/Sub module is reapplied, and deregistering on branch deletion removes it again.

A shared library does the clever part in every service. It copies the routing header from the request context into message attributes, decides before deserialising whether this instance should process or skip the message, and puts the header back into the client context so the call chain continues through events as well as HTTP and gRPC. The tricky case is stable: a message tagged `mp-102`, where no MP-102 version exists, must still be processed by stable or data goes missing. So the library fetches the live list of versions from Environment Hub.

## Isolation that is good, not perfect

A developer's migration can break a shared database, so each branch gets its own logical database on first deployment, imported by a Terraform module from nightly exports of stable dev data to GCS. Large databases make that slower, and data across services can be inconsistent: a branch payment service may face orders with no payment. After talking to the engineering teams they accepted that risk, since microservices should tolerate some data skew anyway.

Combine all of this and you get ephemeral environments: one service branch, several branches under one route, or custom environments per squad or per domain such as warehouse.

## Is it worth it?

Benefits: no silo between dev and QA, on-demand environments, fewer clusters and a cost saving they estimate at maybe 10 to 20% of infrastructure, plus more consistent configuration. Drawbacks: high cognitive load, real time investment, and isolation that is not entirely fair, with shared GCS buckets as one example. One colleague, they joke, responded to the LinkedIn announcement with a remark about his antidepressant budget. You need dynamic infrastructure, an internal developer portal and comfort reading distributed traces.

## Who should watch

Platform teams with dozens or hundreds of microservices whose staging environment is always broken, and anyone evaluating preview environments on Istio and Pub/Sub.

## Related Conf42 talks

- Natalie Lunbeck on [ephemeral environments](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments) at Conf42 Cloud Native 2024.
- Lucas da Costa on [a blueprint for staging environments](https://www.conf42.com/Cloud_Native_2023_Lucas_da_Costa_staging_environments_blueprint_preproduction) at Conf42 Cloud Native 2023.
- Rob Richardson on [service mesh](https://www.conf42.com/Kube_Native_2023_Rob_Richardson_service_mess_service_mesh) at Conf42 Kube Native 2023.

[Watch the talk on YouTube](https://youtu.be/wNZB2QYASl0).

## Watch the talk

[Cocktail of Environments: How to Mix Test and Development Environments and Stay Alive](https://www.conf42.com/DevOps_2024_Aleksandr_Tarasov_Dmitry_Ulianov_cocktail_of_environments_mixtest) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
