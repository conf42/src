# An error nobody traces is both happening and not happening

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/unobserved-errors-still-happen

In short: DeveloperSteve Coochin (Lumigo) at Conf42 DevSecOps 2022 on tracing a Flask app from local debugging to OpenTelemetry on AWS ECS

If a deployed app throws an error and nobody is watching, your users still see it; they just assume that's how the app works. DeveloperSteve Coochin, Senior Developer Advocate at Lumigo, built his Conf42 DevSecOps 2022 talk around that idea, which he calls Schrödinger's rules of observability, and demonstrated it with a small Flask app that throws errors on purpose, first locally and then on AWS ECS with OpenTelemetry tracing.

Two notes on scope. The abstract mentions Node.js, but the demos are in Python; a Node.js version of the tracer exists and gets a mention. And the cloud demo uses Lumigo's own OpenTelemetry distribution and free tier, so it doubles as a product walkthrough.

## Build small, with big ideas

Before the code, a lesson from years in digital agencies (organised chaos, in his words): scale has to be designed in early. "And so you might be building that application for only ten users now, but you have to build small now, but with big ideas later." Skipping that is how tech debt starts.

He pairs it with his Friday night rule: you are halfway through a game when the message arrives that something in production is down. Avoiding that message is the whole job. Murphy's law says it arrives then or at 2am, and probably both.

## Local debugging is the easy part

On a laptop you have plenty of tools: `print()`, `logging.warning()`, `pdb`, `pprint()` and the debuggers in VS Code or Eclipse. The demo app, Schrödinger's App, is a Flask to-do list on SQLAlchemy with get, post, update and delete routes, plus a few traps. Add a to-do called cat and you get a button that steps through the 4xx HTTP status codes one click at a time. There is also a route that returns 418, I'm a teapot, his favourite status code.

The live demo misbehaved for a moment, a 400 that did not appear when it should have, which he put down to browser caching. It made his point better than a script would have: even locally, you need to see what was actually returned.

## Why does the cloud change everything?

Locally you caused the error, so you know where it came from. A deployed cloud native app touches many managed services that change underneath you, and it-was-working-on-my-machine stops being a defence. Distributed tracing turns one transaction into a map across every service it touched, and it can now be done agentless, without running an extra monitoring service on your infrastructure.

The standard that makes this portable is OpenTelemetry, around since 2019 and part of the Cloud Native Computing Foundation. Its main selling point for him is vendor neutrality: the instrumentation is the same whichever backend you send traces to, so you are not locked in to an observability vendor.

## Three steps, no code changes

Setting up the Lumigo OpenTelemetry tracer for Python is short: install it with pip, reference it in the code, and set two environment variables, `OTEL_SERVICE_NAME` and `LUMIGO_TRACER_TOKEN`. Beyond importing the library, he added no tracing code.

The second demo runs the same app containerised on ECS, with an extra to-do (meow) that sends messages to Amazon SQS. In the UI the meows appear to work fine. In the transactions view, the simulated 401s and 402s show up as errors, and the meow requests show the full path from the Flask app into SQS. The same view would show calls out to email, SMS or payment services like Stripe, which is where e-commerce apps hide their most expensive failures.

## Who should watch

Python developers about to deploy their first containerised service, and anyone still debugging production by grepping logs. If you already run OpenTelemetry in production, this is an introduction you can skip. The demo app is on GitHub as developersteve/Schrodingers-Python-App if you want something that fails on demand.

## Related Conf42 talks

- Roni Dover on [OpenTelemetry from code to prod](https://www.conf42.com/DevSecOps_2022_Roni_Dover_observant_developer_opentelemetry_from_code_to_prod) at the same event.
- Leonid Yankulin on [structured logging in Google Cloud](https://www.conf42.com/DevSecOps_2022_Leonid_Yankulin_structured_logging_google_cloud).
- Arfan Sharif on [log management skills](https://www.conf42.com/DevSecOps_2022_Arfan_Sharif_log_eat_log_world_crucial_log_management_skills).

[Watch DeveloperSteve Coochin's talk](https://www.conf42.com/DevSecOps_2022_DeveloperSteve_Coochin_debugging_schrodingers_app)

[Watch the talk on YouTube](https://youtu.be/rjG2p_nW6D8).

## Watch the talk

[Debugging Schrodinger's App](https://www.conf42.com/DevSecOps_2022_DeveloperSteve_Coochin_debugging_schrodingers_app) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
