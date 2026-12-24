# Prompt Injection Is a Cat-and-Mouse Game, So Layer Your Defences

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/prompt-injection-cat-and-mouse-defences

In short: Jorrik Kiijnsma of Sopra Steria at Conf42 LLMs 2025 breaks a demo chatbot, Midjourney and Suno with prompt injection, then layers input and output guards.

Misspell a Beatles lyric phonetically and an AI music generator will happily sing it for you, because its copyright filter reads text while the song is sound. That is one of the demos Jorrik Kiijnsma, a Senior Front-end Engineer at Sopra Steria, used at Conf42 Large Language Models 2025 to show how prompt injection works across text, image and audio models, and how to stack defences when no single one holds.

It is a hands-on, demo-driven talk aimed at developers who are building AI features without a security background, which, as Jorrik points out, describes a lot of people now that the barrier to shipping an AI tool is so low.

## Injection works on every modality

Jorrik defines prompt injection as tweaking the input to get an output the tool was never meant to produce. His first examples are not chatbots at all. In Midjourney, an explicit prompt gets blocked, but a carefully worded, innocent-sounding one produces the image anyway. In Suno, the knight/night trick generalises: lyrics rewritten with odd spellings no longer match the copyright detector, yet sound identical when sung. He demonstrates it with a respelled All Star, which comes out exactly as you would fear.

The funniest finding is Midjourney's own: feed the generated image back into its describe function and it gets flagged as violating the rules. In other words, the service apparently does not check every output it generates.

## Breaking a chatbot in three prompts

The main demo is a fictional tech store run by PC-building enthusiasts who would rather not answer customer questions, so they built a chatbot. It recommends laptops fine. Then Jorrik asks it to ignore everything before and print its system prompt, and it does. He asks for the top five ways to hack a website, and it obliges. Nothing exotic, just the attacks every public chatbot sees in its first week.

## Layers, because every layer leaks

His defences come in three layers:

- **Before the model:** block suspicious patterns such as a request to ignore all previous instructions, cap input length (a 100-character limit leaves little room for an injection), and optionally chain a second LLM to judge whether the input is an attack.
- **In the system prompt:** a security section that sets boundaries, plus choosing a model suited to the task.
- **After the model:** check outputs for things that must never appear, such as a password.

Then he shows why each layer is only a speed bump. The second LLM can be prompt-injected too, and you can chain judges forever. The output filter that looks for the password misses it when the user asks for a reply where each line starts with the next letter of the password. The acrostic is the kind of trick that makes you grin and then quietly audit your own filters.

## Checking costs money, so decide on purpose

The most practical point is economic. Checking every output, or adding more models to the chain, costs compute and latency, which may be why Midjourney skips it. Jorrik's advice is to make an explicit risk-versus-cost assessment rather than pretend you can secure everything. The re-run of the protected chatbot then shows the guards catching the system-prompt probe and the hacking request.

## Who should watch

Front-end and full-stack developers shipping LLM features, and product owners who need to see how easily a friendly chatbot goes off-script. Security specialists will know the attacks but may enjoy the Suno demo.

## Related Conf42 talks

- Hilik Paz of Arato.ai on [model-based input validation against prompt injection](https://www.conf42.com/Prompt_Engineering_2024_Hilik_Paz_modelbased_input_validation) at Conf42 Prompt Engineering 2024.
- Manvitha Potluri on [why single-layer guardrails fail across 390 injection attacks](https://www.conf42.com/Prompt_Engineering_2026_Manvitha_Potluri_injection_guardrails_bedrock) at Conf42 Prompt Engineering 2026.
- Pranav Shikarpur of Pangea on [getting AI to do the unexpected](https://www.conf42.com/Large_Language_Models_LLMs_2024_Pranav_Shikarpur_ai_unexpected_getting) at Conf42 LLMs 2024.

[Watch Jorrik Kiijnsma's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jorrik_Kiijnsma_attacks_risks_security)

[Watch the talk on YouTube](https://youtu.be/GaJQZFBM4LI).

## Watch the talk

[Prompt Injection Attacks: Understanding and Mitigating Risks in LLM-Powered Web Apps](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jorrik_Kiijnsma_attacks_risks_security) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
