# The 3am log line you need was written months earlier, or never

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/logs-that-help-at-3am

In short: Shyamkumar Kalariya (Zenduty) at Conf42 Observability 2024 on the logging mistakes that hide incidents, and structured logs with trace IDs that don't

Whether a 3am incident takes ten minutes or three hours is mostly decided weeks earlier, by whoever wrote the log lines. At Conf42 Observability 2024, Shyamkumar Kalariya, Software Engineer at Zenduty, an incident management platform, catalogues the everyday logging mistakes that leave on-call engineers blind (missing context, wrong levels, inconsistent fields, mismatched types) and the habits that fix them: structured logs, a trace ID on every line, and alerts built on the logs themselves.

It's a practical talk aimed at application developers, with examples in Python-style code. Seasoned SREs will know most of it; the team members who write the logs you read at 3am may not.

## Why log at all?

Shyamkumar's four reasons: troubleshooting production issues, where logs are often the only record of what a request actually did; monitoring health and performance, down to timing a code block between a start and end timestamp; security auditing and compliance (who logged in from which IP, who did what); and understanding how users move through the application. Under the hood, most logging frameworks have the same four parts: loggers that capture events, handlers that send them to a file or stream, filters that drop or enrich events, and formatters that shape the output, such as JSON.

## Which mistakes hide the incident?

- **No context.** Operation failed feels self-explanatory to the person who just wrote the function. Two weeks later nobody knows which request, which user, which input. Without context the line just takes up storage.
- **Wrong log level.** Everything logged as error means you can't filter for real errors; a genuine error logged as warning gets missed.
- **Inconsistent structure.** One line carries the function name, user ID and IP; the next only a file name and line number. Search by user ID and the second operation vanishes from your results.
- **Type mismatch for the same key.** A field that is the integer 15 in one record and the string 15 in another, or a JSON object in one place and a string in the next. Many log backends reject the mismatched records, and you conclude the request never reached that code. It did.

## What does a good log line carry?

A message someone else can understand, plus metadata: function, line number, the exact error, user, IP. Above all a trace ID or correlation ID on every log line in the request cycle, so one search returns everything the request touched, across microservices, and links logs with metrics and traces. Leave out PII such as card numbers and passwords. Decide the structure once and stick to it.

He also warns against the blanket exception handler. Catching every error as request failed tells you nothing. Think through what can go wrong in the block and catch each case with its own message; if you don't know what can fail, don't catch it at all. Let it fail and let monitoring raise an incident, rather than swallowing a bug that could hurt the company technically or financially.

## Logs as an alerting source

Structured logs make the rest possible: charts and heatmaps of events over time, alerts on event frequency, abnormal durations and specific status codes, and anomaly rules. His example: traffic normally runs at 30 to 40 requests per second, so a jump to 100 or more is worth a page, and as the product grows to a normal 50 to 60, the threshold should move with it, or you train everyone to ignore the alert. Storage matters too: centralise, set retention to what you actually need, move older logs to cold storage, index the fields you search by, and back it all up.

## What does it look like at 3am?

With good charts, most anticipated failures show up in the visualisation before you touch a log search. For the rest, take the request ID from the alert or stack trace and pull every event of that request. His example is Zenduty's phone number verification: each check (already verified, block list, telecom provider, allowed country) is logged, so when a customer says the OTP never arrived, the failing check is one search away.

Big teams, he notes, often run two parallel streams: info (info, warning, error and critical) for developers, and debug for whoever runs operations, handed out when info isn't enough. As he put it at Conf42 Observability 2024, "be careful you don't get lost in the logs". For tooling he lists ELK, EFK (Fluentd in place of Logstash) and Grafana Loki with Promtail, plus Alertmanager for the alerts.

## Who should watch

Developers who write logs but rarely read them under pressure, and team leads writing a logging guideline. If your platform already enforces structured logs with trace IDs, this is a checklist to confirm you're covered.

## Related Conf42 talks

- Leonid Yankulin on [structured logging in Google Cloud](https://www.conf42.com/DevSecOps_2022_Leonid_Yankulin_structured_logging_google_cloud) at Conf42 DevSecOps 2022.
- Phil Wilkins on [logs with Fluentd](https://www.conf42.com/Cloud_Native_2021_Phil_Wilkins_logs_fluentd).
- Alok Ranjan on [unifying fragmented logs](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Alok_Ranjan_fragmented_logs_unified) at Conf42 SRE 2025.

[Watch Shyamkumar Kalariya's talk](https://www.conf42.com/Observability_2024_Shyamkumar_Kalariya_logs_3AM)

[Watch the talk on YouTube](https://youtu.be/qOWFD5jPof4).

## Watch the talk

[Getting the most out of your logs at 3 AM](https://www.conf42.com/Observability_2024_Shyamkumar_Kalariya_logs_3AM) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
