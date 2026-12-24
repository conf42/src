# Two lines of JavaScript to prompt an LLM that lives in Chrome

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/gemini-nano-prompt-api-in-chrome

In short: Mohamad Shiralizadeh (ING) at Conf42 JavaScript 2024 on prompting Chrome's built-in Gemini Nano model from JavaScript, no ML skills needed

What if the LLM was already installed, sitting inside the browser your users have open anyway? At Conf42 JavaScript 2024, Mohamad Shiralizadeh, Software Engineer at ING, demoed Chrome's experimental built-in AI: a Prompt API backed by the on-device Gemini Nano model. Create a session, call `prompt`, and get an answer without a network call, an API key or a single line of machine learning code.

It is a short, upbeat talk with a live-coding segment that goes wrong in the instructive way live coding usually does. Note that it covers an early preview: the API shape he shows (`window.ai.assistant.create`) is the one from Chrome's 2024 developer preview.

## Local or cloud LLM?

He opens with the trade-off. A local LLM runs on your machine, so you are capped by its hardware, but you get privacy (the data stays put), low latency (no network) and low cost (no subscription). A cloud LLM brings the bigger, better-trained model, and with it network latency and the bill from your cloud provider. Put a local model in the browser, which is already on every machine your web app reaches, and you get the first column for free.

## What does the API look like?

His disclaimer: no machine learning and no AI expertise required. You `await` a session from the `ai` object on `window`, then call `session.prompt()` with a question such as where Amsterdam is. His test returned "Amsterdam is the capital city of Netherlands." As Mohamad Shiralizadeh said at Conf42 JavaScript 2024: "So with two lines of code, I could ask LLM something."

The second call is `promptStreaming`, which returns a standard browser stream so you can render tokens as the model predicts them instead of waiting for the full response.

Prompt engineering still pays off. He shows N-shot prompting: a session created with `temperature` and `topK`, a system prompt that casts the model as a tour guide, and two examples (Netherlands gets the Rijksmuseum, Italy the Colosseum). Ask about Iran and the model picks up the pattern and suggests the Grand Bazaar.

## The live demo: tags for a blog post

The demo is a blog post form that suggests tags as you type. On every input event it prompts the local model to act as an author helping people find tags and to return JSON, with the text wrapped in XML-style tags because, in his experience, models parse that better.

The real-world wrinkles show up fast. The model returns its JSON wrapped in a Markdown code fence, so he strips the backticks with a regex before `JSON.parse`. The result is an object with a `tags` property rather than a bare array, which costs a round of debugging on stage. And prompting on every keystroke floods the model, which is your laptop, so he adds Lodash `debounce` at a few hundred milliseconds. For a sentence saying AI is awesome and he is presenting at a conference, the suggestions came back as conference, technology and artificial intelligence. The whole feature took about 30 lines.

## How to switch it on

The setup at the time: Chrome Canary or Dev, `chrome://flags/#prompt-api-for-gemini-nano` set to Enabled, `chrome://flags/#optimization-guide-on-device-model` set to Enabled BypassPrefRequirement, then `chrome://components` and Check for Update on Optimization Guide On Device Model to download the model. The internet connection is needed once, for that download. He also urges joining Google's built-in AI early preview program, because the API is not stable and he still hits issues himself.

His list of use cases: classification, tagging and keyword extraction, helping users compose text, summarising articles and chat logs, generating headlines, answering questions over the unstructured content of a page, translation and proofreading.

## Who should watch

Web developers curious about on-device LLMs who want to see the smallest possible working feature, warts included. If you need production guarantees today, treat this as a preview of where browsers are heading, not a dependency.

## Related Conf42 talks

- Danielle Maxwell on [AI with JavaScript in the browser](https://www.conf42.com/JavaScript_2024_Danielle_Maxwell_19_ai_browser) with TensorFlow.js and Transformers.js, at the same event.
- Aleksandr Tkachenko on [letting the browser breathe with scheduler.yield()](https://www.conf42.com/JavaScript_2025_Aleksandr_Tkachenko_let_browser_take).
- Francesco Leardini on [browser Web APIs](https://www.conf42.com/JavaScript_2021_Francesco_Leardini_browser_web_APIs).

[Watch Mohamad Shiralizadeh's talk](https://www.conf42.com/JavaScript_2024_Mohamad_Shiralizadeh_40_aibrowsers_builtin_future)

[Watch the talk on YouTube](https://youtu.be/AN7BjP28QSg).

## Watch the talk

[Unlock the future: Built-in AI in browsers](https://www.conf42.com/JavaScript_2024_Mohamad_Shiralizadeh_40_aibrowsers_builtin_future) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
