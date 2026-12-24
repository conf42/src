# A Node.js service that asks OpenAI for your next workout as JSON

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/openai-workout-suggestions-with-node-express

In short: Anton Kalik (Amenitiz) at Conf42 JavaScript 2023 on a Node.js and Express service that turns user indicators into OpenAI workout suggestions

The interesting part of an LLM feature is rarely the API call; it is the contract you force the model to keep. At Conf42 JavaScript 2023, Anton Kalik, Senior Software Engineer at Amenitiz, builds a sports activity service in Node.js and Express that sends a user's indicators and last workout to OpenAI and gets back a structured JSON plan the client app can render. The prompt does most of the work, and the talk shows exactly how it is set up.

## What does the service do?

The loop is simple. A user has indicators (age, weight, height, lifestyle) and a history of activities. When the client asks for a suggestion, the service reads the indicators and the last activity, builds a prompt, calls OpenAI and returns a new activity with a plan. Accomplish it, ask again, and the next suggestion takes the last one into account. A timer on the client decides the cadence: daily, weekly or monthly.

To keep the model from inventing sports, Kalik gives it a fixed list of activity types and asks it to choose one that fits the indicators and the last session.

## The stack

Nothing exotic, which is the point:

- **Express** for routing and controllers, scaffolded with a Node.js app generator.
- **Postgres** with migrations for three tables: users (name, username, email), indicators (one row per user) and activities (type, duration, user, timestamp).
- A small base model class that the user, indicator and activity models extend, so controllers reuse find-by-user-id and update-by-user-id methods.
- **Redis** for sessions and **JWT** middleware, so Postman calls carry a bearer token after sign-up.
- The official **openai** npm package, version 4 at the time, configured with an API key from an environment file.

There are three routes that matter: auth, GET suggest and an endpoint to update indicators when your weight or lifestyle changes.

## The prompt is the API

The system prompt tells the model it must return JSON and spells out every field: activity type (from the sorted list of allowed activities), duration in minutes, a description, how much water to drink in millilitres, an explanation of why this activity, and a plan array covering how to start, continue and finish. The user message carries the indicators and, if one exists, the last activity.

One of his sample responses suggests 45 minutes of cycling, with an explanation tied to the previous session. Another proposes skiing after a CrossFit day, which prompts the obvious question he asks himself: what if it is summer where the user lives? His answer is that the suggestions are only as good as the prompt, so add region or weather to the context if you need it.

He also explains the request knobs in plain terms. Messages carry roles: system for instructions about how to behave, user for the person, assistant for the model's own replies. Anton Kalik said at Conf42 JavaScript 2023: "Messages are like the back and forth text between you and the AI." Temperature controls how surprising replies are, and he runs at 0.9 for variety; lower values give more predictable output. The model is GPT-3.5 Turbo, which he picks as the cheaper and stable option. Max tokens caps how long the response can be.

## The honest shortcut

The demo inserts the suggested activity into the history as soon as it is generated, as if the user had done it. Kalik flags that this is a presentation shortcut: a real app should record only accomplished activities, ideally confirmed from something like a watch, so the next suggestion is based on what actually happened.

## Who should watch

JavaScript developers wiring an LLM into an ordinary CRUD backend for the first time, who want a concrete example of structured output prompts, roles and temperature in a working Express app. If you already validate model output against a schema and retry on failure, you will be ahead of the talk; it doesn't cover validating the JSON that comes back. The project is on his GitHub to run yourself.

## Related Conf42 talks

- Danielle Maxwell on [AI with JavaScript in the browser](https://www.conf42.com/JavaScript_2024_Danielle_Maxwell_19_ai_browser) at Conf42 JavaScript 2024.
- Alexandre Evangelista de Souza on [LangChain with Go](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain) at Conf42 Golang 2024.
- Darya Petrashka on [building a Hugging Face agent](https://www.conf42.com/Python_2024_Darya_Petrashka_unlock_power_llm_build_huggingface_agent) at Conf42 Python 2024.

[Watch Anton Kalik's talk](https://www.conf42.com/JavaScript_2023_Anton_Kalik_ai_nodejs_custom_sports_activity)

[Watch the talk on YouTube](https://youtu.be/mRSTh1Oaisc).

## Watch the talk

[AI Meets Node js With Crafting a Custom Sports Activity Service](https://www.conf42.com/JavaScript_2023_Anton_Kalik_ai_nodejs_custom_sports_activity) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
