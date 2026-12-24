# MusicAgent turns a team of LLM agents into a Sonic Pi band

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/musicagent-multi-agent-electronic-music-sonic-pi

In short: At Conf42 Python 2025, Jan Van Wassenhove of Sopra Steria shows MusicAgent, a Python multi-agent system that writes, codes and records songs in Sonic Pi.

Jan Van Wassenhove, lead architect at Sopra Steria Benelux, can't play an instrument, but he can code. At Conf42 Python 2025 he showed MusicAgent, his open-source Python project in which a set of cooperating LLM agents writes a song, codes it in Sonic Pi, reviews the code, records a WAV and even produces the album cover and a booklet.

It is the most cheerful talk at the event, and underneath the bananas it is a clear case study in how to split a creative job across agents.

## A song is a pipeline, so model it as one

Jan starts by listing what making a track actually involves: songwriting, structure, playing and arranging instruments, recording, mixing and mastering (trimming silences, adding a fade), then packaging. MusicAgent maps those onto a multi-agent system, where each agent has one narrow mission and they hand work along to reach the shared goal.

The phases are explicit. Design produces the concept, lyrics, arrangement (verses, chorus, bridge, solo, outro, which instruments play where) and a choice of samples from your own library. Creation has a Sonic Pi coder agent write a first version, which reviewer agents critique and the coder revises, for as many cycles as you configure. Mastering polishes. Publishing writes the WAV, the cover and a README booklet with the lyrics, the original input and the concept the agents came up with.

He points out the obvious parallel himself: requirements, design, implementation, review, test and deploy. MusicAgent is a software development life cycle with a beat.

## Configuration does the orchestration

The orchestration lives in config files rather than code. An artist config defines the style, the album look and which assistants take part, such as a concept artist or a Sonic Pi coder. A phase config says who does what, in what order, and how outputs flow forward. Agents call OpenAI or Anthropic through LangChain, and the app talks to Sonic Pi over Open Sound Control so you can hear a draft while the agents are still working.

You can drive it from a CLI or a web UI that shows the timeline of phases, the agent-to-agent conversation, logs and the generated code with a play button.

## The hard parts are context, tokens and model choice

Jan is candid about the hurdles. Sonic Pi has a limited set of synths and samples, so the agents need workarounds. Long multi-phase chains build up large contexts and bump into token and character limits, so passing the right outcome to the next agent takes care. And models differ by task: he started on GPT-3.5 and now uses models such as GPT-4o mini and Claude 3.5 Sonnet, finding one better at images and another better at code.

## The banana song, and its limits

The live demo asks for an electro track about bananas at the beach drinking cocktails, inspired by late-90s music, using the default setup with two code-review cycles and no human review to keep it quick. Out comes a folder with the Sonic Pi file, a cover of cocktail-drinking bananas and the booklet.

He doesn't oversell it. Sometimes the result is eclectic or breaks the Sonic Pi code, and the fix is more iterations, more detailed prompts and human feedback in the loop. He closes on Nick Cave's reply to fans sending him AI-written lyrics: the human still sets the direction.

## Who should watch

Anyone designing multi-agent pipelines will find the phase-and-review structure easy to borrow, and the demo makes it concrete. Sonic Pi fans get a new toy. If you want benchmarks or production lessons, this is a hobby project shared with enthusiasm.

## Related Conf42 talks

- [Jayram Palamadai on the technical side of visual generative AI](https://www.conf42.com/Python_2024_Jayram_Palamadai_visual_generative_AI), the image half of MusicAgent's output.
- [Maureese Williams: Your Agent Doesn't Need an LLM to Plan](https://www.conf42.com/AI_Agents_2026_Maureese_Williams_planning_search_graph), a counterpoint on where planning should live.
- [Sharon Yelenik: Personalizing Your Images with AI-Powered Features](https://www.conf42.com/Python_2024_Sharon_Yelenik_personalizing_images_aipowered_features), more Python-driven creative tooling.

[Watch Jan Van Wassenhove's talk](https://www.conf42.com/Python_2025_Jan_Van_Wassenhove_code_music_electronic)

[Watch the talk on YouTube](https://youtu.be/z81O_iZQBQs).

## Watch the talk

[Harmonizing Code and Melody: Making Electronic Music Creatively](https://www.conf42.com/Python_2025_Jan_Van_Wassenhove_code_music_electronic) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
