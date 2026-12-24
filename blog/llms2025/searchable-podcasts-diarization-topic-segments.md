# Make Podcasts Searchable With LLM Diarization and Topic Segments

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/searchable-podcasts-diarization-topic-segments

In short: Waseem Syed at Conf42 LLMs 2025 designs a four-layer system that makes long audio searchable by speaker and topic using Whisper, TF-IDF and LLMs.

You can Ctrl+F a document, but not a two-hour podcast. At Conf42 Large Language Models 2025, Waseem Syed, a Senior Staff Software Engineer who leads generative AI mobile development, designed a system that turns long audio into something you can search by who spoke, what they talked about and when.

It is an architecture talk with pseudo-code: four layers, each with a clear input and output, that you could sketch on a whiteboard and start building. If you have a pile of meeting recordings, lectures or webinars, this is the blueprint.

## Audio is linear, and that is the problem

Waseem's framing is content overload. Podcasts, audiobooks and online courses have exploded, and listeners cannot skim them. Text lets you jump to the paragraph you need; audio makes you scrub. His goal is to close that gap with three capabilities: speaker diarization (who spoke when), topic segmentation (what each part is about) and a search interface that accepts text or voice questions.

## Layer one: transcripts with timestamps on every word

Everything starts with transcription, using OpenAI Whisper or Google Gemini. The detail that matters is word-level timestamps. Without them you can find a phrase in the transcript but not jump to the moment it was spoken. In Waseem's experience Whisper's timing tracked playback accurately, which is what makes "take me to that sentence" possible.

## Layer two: let the LLM decide who is speaking

The most interesting design choice is diarization. Classic diarization relies on acoustic features, and it struggles when voices sound alike or audio is poor. Waseem's approach starts from the transcript instead: chunk it on pauses, then send the chunks to an LLM with a structured prompt that uses context and conversation history to assign speakers, returning JSON. It trades a pure signal-processing problem for a language problem, which is exactly what LLMs are good at.

Topic segmentation uses older tools well. Chunks are converted to TF-IDF vectors, cosine similarity between adjacent chunks detects where the topic shifts, and an LLM such as GPT-4 writes a descriptive label for each segment. Cheap maths finds the boundaries; the expensive model only names them.

## Layers three and four: index once, query forever

The indexing layer stores each segment with its speaker, topic, start and end times, adds full-text search and caching, and optionally a vector database for retrieval-augmented queries. Waseem's point is that after this step queries hit metadata, not media, so they are fast. The interaction layer exposes it through questions like asking what John said about AI ethics, or jumping to every segment where Jill spoke, plus timestamped notes, follow-up links and per-segment ratings, so creators learn which parts of an episode landed rather than relying on one score for the whole thing.

He also flags accessibility: voice queries and structured navigation help listeners who cannot easily scrub through audio.

## Who should watch

Engineers building on meeting recordings, podcasts, lecture capture or call-centre audio. The diarization-by-LLM idea alone is worth the time. It is a design proposal rather than a production post-mortem, so bring your own evaluation plan.

## Related Conf42 talks

- Pratim Bhosale of SurrealDB on [speech-to-text transcription with Go and Whisper](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper) at Conf42 Golang 2023.
- Gobu Natarajan of Amazon on [building, evaluating and observing multimodal conversational agents](https://www.conf42.com/DevOps_2026_Gobu_Natarajan_multimodal_agents_conversation) at Conf42 DevOps 2026.

[Watch Waseem Syed's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Waseem_Syed_multimodal_audio_video)

[Watch the talk on YouTube](https://youtu.be/03HizoTNHmM).

## Watch the talk

[LLM-Enhanced Multimodal AI: Revolutionizing Audio & Video Interaction Technologies](https://www.conf42.com/Large_Language_Models_LLMs_2025_Waseem_Syed_multimodal_audio_video) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
