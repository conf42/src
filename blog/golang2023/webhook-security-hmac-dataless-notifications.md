# Your webhook is a public URL, so sign it and keep it thin

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/webhook-security-hmac-dataless-notifications

In short: Marvin Collins Hosea (AppsLab KE) at Conf42 Golang 2023 on securing webhooks with timestamped HMAC and thin payloads, and scaling them with a broker

A webhook endpoint is a URL anyone on the internet can POST to, and nothing in the mechanism tells either side who is on the other end. At Conf42 Golang 2023, Marvin Collins Hosea, founder of AppsLab KE, walks through the ways to fix that, from one-time tokens to mutual TLS, and lands on a clear default: an HMAC signature with a timestamp, on a payload that carries almost no data.

## Why webhooks instead of polling?

Marvin starts with the basics for anyone new to them. The term goes back to Jeff Lindsay in 2007, and a webhook is a reverse API: the client registers a URL and the provider calls it, usually with a JSON body in an HTTP POST, when something happens. Polling means asking the server over and over whether anything changed, which wastes resources on both sides. Or, as Marvin put it at Conf42 Golang 2023, "webhooks is kind of don't call me, I will call you". His use cases: killing polling, moving data automatically on events, integrating systems, and driving triggers and actions in another application.

## What exactly is insecure about them?

"By default, webhooks does not come with security implementation and this is a big challenge," Marvin Collins Hosea said at Conf42 Golang 2023. The producer can't verify it is sending to the right destination, and the consumer can't verify the message came from the expected source. Anyone can pose as either side and push malicious data into the receiving application. Unlike an authenticated API endpoint, the webhook URL is simply out there, so every request needs proof of origin.

## Five ways to secure a webhook, ranked

Marvin goes through the options in rising order of strength:

- **One-time verification.** The provider issues a token at setup (revocable) and the client checks it on every request. Weak, because the provider can't see how the client stores it, and the endpoint stays exposed to DDoS and server-side request forgery. He names Zoom as a user.
- **Verification token, or shared secret.** A secret sent in a header on every request and compared by the client. Common, and still not enough on its own.
- **HMAC.** The provider computes a hash signature of the body with a shared key and puts it in a header with a timestamp; the client recomputes it and compares. Messages older than the allowed window get dropped, which shuts the door on replay attacks. He points to GitHub, Shopify and Slack.
- **IP allowlisting.** Easy to defeat with IP spoofing, and painful to maintain whenever addresses change.
- **Mutual TLS.** Both sides verify each other's certificates. Very secure (DocuSign uses it, he says), but certificates expire, rotate and get revoked, and every time that means setup work again, which hurts a high-volume webhook service.

## The default he recommends

Which one is best depends on what the payload exposes, Marvin says. For most data, his answer is HMAC with a timestamp plus a thin, dataless notification: the webhook only says that an event happened, and the client fetches the actual resource through the authenticated API. A leaked or forged notification then carries almost nothing worth stealing.

The Go demo is short. A `getSignature` function takes the plain-text body and the shared secret, builds a new HMAC with Go's crypto packages, writes the data and hex-encodes the result. That goes into a signature header on the request (the example names it `Conf42-Signature`), and the receiver repeats the computation over the body with its copy of the key and compares. One thing to add in your own code: compare the two with `hmac.Equal` rather than `==`, so the check runs in constant time.

## Scaling the thing

The scalability list is short and practical: keep payloads minimal, put a load balancer in front, push events through a message broker (he mentions NATS, which his team implemented, as well as RabbitMQ and Kafka) instead of sending straight from the service, cache data that rarely changes so each delivery doesn't hit the database, and monitor response times and errors so you find the bottleneck before your consumers do.

## The parting checklist

Authenticate both ends. Encrypt data where needed and send less of it. Use timestamps against replays. Ship SDKs and good documentation so integrators get the verification right. Log and trace webhook events like any other event-driven flow, and give every event an ID so you can track it back to its origin.

## Who should watch

Developers building a webhook provider for the first time, or consuming one and wondering how much to trust it. It is a survey with a small code sample, not a production implementation.

## Related Conf42 talks

- Mohamed Moussaoui on [NATS as a cloud native alternative to Kafka](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka), the broker Marvin's team used.
- Abhishek Gupta on [Go and Redis](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together) at the same event, for the caching side.
- James Eastham on [building an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system), the bigger picture webhooks sit in.

[Watch Marvin Collins Hosea's talk](https://www.conf42.com/Golang_2023_Marvin_Collins_Hosea_building_secure_scalable_webhooks)

[Watch the talk on YouTube](https://youtu.be/kmaaeJSuhHQ).

## Watch the talk

[Art of building secure and scalable Webhooks](https://www.conf42.com/Golang_2023_Marvin_Collins_Hosea_building_secure_scalable_webhooks) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
