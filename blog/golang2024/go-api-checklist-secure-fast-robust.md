# Secure, fast, robust: an SRE's checklist for Go APIs

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/go-api-checklist-secure-fast-robust

In short: Prabesh Thapa (Capsule) at Conf42 Golang 2024 on a checklist for Go APIs, from auth, passwords and rate limits to caching, health checks and retries

Most API incidents trace back to something on a checklist nobody ran. Prabesh Thapa, Senior SRE at Capsule and a Docker Captain, turns his Conf42 Golang 2024 talk into exactly that checklist: what a Go API needs to be secure, fast and robust, each item with a short Go snippet. None of it is exotic. All of it is the stuff that shows up in postmortems.

## What does secure mean for an API?

The longest section, and the most opinionated.

- **Tokens, chosen on purpose.** Know whether you need an access token or an ID token. If you use JWTs, sign them with a strong algorithm and secret, and know that misconfiguration is their usual failure; he points to PASETO as a more opinionated alternative with less room for error. OAuth 2.0 with the right flow for SSO, access plus refresh tokens for microservices.
- **CORS and cookies.** Don't leave CORS on defaults. Cookies get `Secure` and `HttpOnly`, an HMAC with a strong secret, and a SameSite policy that doesn't stay on the relaxed local-development setting in production.
- **Re-authenticate before critical changes**: email, password, profile, even for a logged-in user, checking both that they are authenticated and that they are authorised.
- **Validate and sanitise everything** with go-playground's validator and bluemonday rather than home-made helpers, against SQL, NoSQL and XSS injection.
- **Audit trails with a baseline**: define what each role should do and alert on activity outside it, such as a customer account poking at the admin portal.
- **Boring error messages.** A response that says the user does not exist is an enumeration oracle. Return one generic message instead.
- **Passwords**: bcrypt; reject passwords containing runs of characters from the user's email or username; reject anything on a common-passwords list (his slide links the SecLists top 10k); check length and complexity.

His least conventional advice is about secrets. Prabesh Thapa said at Conf42 Golang 2024: "Personally I don't like using environment variables." Any code in the process can read them with `os.Getenv`. He prefers a config file protected by filesystem permissions, loaded once and passed explicitly into a server struct, so secrets reach only the code that needs them.

The section closes with masking or tokenising sensitive fields, rate limiting with per-endpoint policies (a password reset endpoint should not share a budget with list-orders) and limit, remaining and reset time in the response, native TLS support for when no proxy terminates it, and Snyk, Dependabot and Wiz to keep dependencies patched.

## What makes it fast?

The usual suspects, done properly. Stop writing `SELECT *` and fetch only the columns you need; index the columns you filter on; cut redundant queries. Cache repeated reads in memory or Redis, send `ETag` and `Cache-Control` so clients can cache too, and put static content on a CDN. Paginate (offset or cursor) because it reduces data transfer and latency, not just to make the UI tidy. Reuse connections with a pooled HTTP client.

On microservices he is refreshingly blunt: they are a double-edged sword, and only warranted when separate teams own separate business domains like payments or fulfilment.

## What makes it robust?

- **Fail early, fail fast**: check config and dependencies at startup and exit with a clear error rather than failing later on the first request.
- **Status codes that mean something**: 403 Forbidden when the user is logged in but not allowed, 401 when they aren't authenticated, balanced against not leaking too much.
- **Errors with context.** In his words, "don't just check errors, handle them gracefully": wrap with `fmt.Errorf`, return them up the stack, and only panic in `main`.
- **A request ID on everything**, for log correlation, Sentry and Jaeger, and idempotency: a retried POST with an ID you have already processed can be ignored.
- **Transactions** for multi-step writes (his example is a MongoDB session with snapshot reads and majority writes), so a failed checkout rolls back the charge.
- **Structured JSON logs**, split into transport logs and application logs, ready for Loki.
- **Liveness and readiness endpoints**, the first returning commit, branch and tag, the second checking the database and Redis.
- **Retries without storms**: exponential backoff on the client, 429 or 503 plus a `Retry-After` header from the server.
- **Metrics and versioning**: time series for baselines, anomaly detection and capacity planning, and versioned endpoints for clients that won't upgrade.

He closes by comparing API tuning to fiddling with an old nineties TV until brightness, picture and sound are all acceptable at once.

## Who should watch

Developers building or reviewing their first production Go API, and leads who want a list to hold a code review against. Each item gets only a minute or two, so treat it as an index of what to look up next rather than a tutorial on any one topic.

## Related Conf42 talks

- Ivan Lemeshev on [rate limiting and load shedding in Go](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes) at the same event.
- Kirill Parasotchenko on [simple but common system design mistakes](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes), idempotency and backoff included.
- Mohammad Shahbaz Alam on [API authorization](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization) at Conf42 Golang 2021.

[Watch Prabesh Thapa's talk](https://www.conf42.com/Golang_2024_Prabesh_Thapa_optimizing_performance_security)

[Watch the talk on YouTube](https://youtu.be/SaU7skLcpUQ).

## Watch the talk

[Optimizing Performance and Security: Crafting Robust APIs with Go](https://www.conf42.com/Golang_2024_Prabesh_Thapa_optimizing_performance_security) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
