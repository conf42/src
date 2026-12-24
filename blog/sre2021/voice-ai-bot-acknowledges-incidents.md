# The on-call bot that phones you and closes the incident by voice

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/voice-ai-bot-acknowledges-incidents

In short: Arthur Grishkevich (Dasha.ai) at Conf42 Site Reliability Engineering 2021 on a voice AI app that calls on-call engineers and acks Better Uptime incidents

Most paging tools can phone you. Very few let you talk back. At Conf42 Site Reliability Engineering 2021, Arthur Grishkevich, Citizen Developer Advocate at Dasha.ai, demos a conversational voice app built on his company's platform: Better Uptime detects an outage, a webhook triggers a phone call, and the on-call engineer asks for the status of Kubernetes and TLS, acknowledges, notifies the team and resolves the incident, all by voice, with the transcript emailed afterwards.

This is a vendor talk showing Dasha's own tooling, and it is honest about that. What makes it worth a look is the shape of the integration rather than the brand.

## Why talk to your incident tool?

His use cases: get notified, handle incidents on the go when you are away from the keyboard, avoid tab-switching at your desk by asking for the state of vital services out loud, tell the bot to notify all or some colleagues, and dictate notes during the incident that land in your inbox (or wherever you keep incident records). He is clear on why not just use Better Uptime's own voice alerts: those tell you an incident started or was resolved, and that is all.

## What happens in the demo?

Two Node.js servers run locally behind ngrok: a hello-world server that Better Uptime monitors, and a webhook listener that launches the Dasha app. He kills the hello-world server, the webhook fires, his phone rings. He asks for the Kubernetes cluster status (up), then TLS and health checks (certificate active, health checks not responding), confirms an acknowledgement, which the app sets in Better Uptime, asks it to notify team members, and finally confirms a resolve. The script even has an Easter egg for his exclamation mid-call, asking whether he used the wrong terminal again. A transcript of the whole call arrives by email a moment later.

## How is it built?

Three parts. Dasha Studio is a VS Code extension where you write the conversation in DashaScript, a domain-specific language that models the conversation as nodes and states, some of which never speak and only compute or call external functions. The SDK is imported into Node.js for APIs and telephony. The Dasha cloud supplies the speech-to-text, text-to-speech, intent and entity recognition.

The details that transfer to any chatops or voice design:

- **Filter the webhooks.** Better Uptime sends webhooks for every state change; the listener only launches a call when an incident is created, not when it is acknowledged or resolved. Skip that and the bot phones you to say you just fixed it.
- **Digressions for commands.** Resolve, acknowledge and ignore are digressions, nodes reachable from any point in the conversation and triggered by intents, so the engineer does not have to walk a phone menu.
- **Closed entity sets.** Status questions require both a status intent and a named entity from a closed set (Kubernetes, TLS, health check), so the bot only answers about services it knows.
- **Confirm before acting.** Every action asks for confirmation; only then does an external function in `index.js` call the Better Uptime API with the incident ID and a bearer token.

Training data lives in a `data.json` of example phrases per intent, which the platform uses to recognise wording that differs from the examples but means the same thing. Phone number, name and API tokens sit in an env file.

Arthur Grishkevich said at Conf42 Site Reliability Engineering 2021: "Took me probably around five or 6 hours to build this entire thing and I'm not a very experienced software engineer". The source and a README tutorial are on GitHub.

## Who should watch

SREs curious about voice or chatops interfaces to their incident tooling, and anyone who has fumbled for a laptop to acknowledge a page. Expect a short, demo-led product walkthrough rather than a discussion of incident process; the design patterns above are the part to steal.

## Related Conf42 talks

- Austin King on [games that improve incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Austin_King_games_improve_incident_response) at the same event.
- Robert Ross on [pragmatic incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Robert_Ross_pragmatic_incident_response).
- Chris Riley on [incident response, alerts and CloudOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Chris_Riley_incident_response_incident_management_alerts_CloudOps).

[Watch Arthur Grishkevich's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Arthur_Grishkevich_voice_AI_Incident_reporting_monitoring_alerts)

[Watch the talk on YouTube](https://youtu.be/meri-nlSu1s).

## Watch the talk

[How To Use Voice AI For Incident Reporting, Monitoring and Alerts](https://www.conf42.com/Site_Reliability_Engineering_2021_Arthur_Grishkevich_voice_AI_Incident_reporting_monitoring_alerts) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
