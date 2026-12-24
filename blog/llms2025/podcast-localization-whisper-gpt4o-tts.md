# Translating podcasts end to end with Whisper, GPT-4o and TTS

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/podcast-localization-whisper-gpt4o-tts

In short: Rustam Musin at Conf42 LLMs 2025 builds a Kotlin pipeline that turns English podcasts into Russian ones, and is candid about what still sounds off.

Turning an English podcast into a Russian one takes three OpenAI models, a pile of glue code and some patience with MP3 files. At Conf42 Large Language Models 2025, software engineer Rustam Musin walked through a Kotlin pipeline that downloads episodes, transcribes them with Whisper, cleans and translates the text with GPT-4o, voices it with the TTS model and publishes a new RSS feed, and he was refreshingly open about the parts that aren't done.

## The pipeline, one step at a time

The architecture is a straight line of independent stages, which is what makes it easy to fix one part without touching the rest:

1. **Download.** Podcast4j fetches episode metadata and MP3 files from podcastindex.org.
2. **Transcribe.** The MP3 goes to the Whisper API, which returns text.
3. **Clean up.** GPT-4o fixes grammar and punctuation, and finds where the podcast actually starts.
4. **Translate.** A second GPT-4o call translates to Russian, asked to keep tone and style close to the original.
5. **Speak.** The TTS model voices the Russian text.
6. **Assemble and publish.** Audio chunks are merged and an RSS feed, built with the Java XML APIs, tells podcast platforms a new episode exists, with titles and descriptions translated too.

The supporting cast is Kotlin, Ktor for HTTP and Jackson for JSON.

## The limits shape the design

Two API limits drive most of the engineering. Whisper only accepts files under 25 MB, so long episodes get split and transcribed in pieces. The TTS model takes about 4,000 characters at a time, so the translated text is chunked, voiced piece by piece and merged. Most podcasts they tried fit under the Whisper limit; the long ones are why the chunking exists.

Merging is where it gets messy. Right now the MP3 files are simply concatenated byte by byte. Played start to finish, that works. Jump into the middle and some players get confused, because each file carries its own metadata, including the track length. Different bitrates and volume levels between chunks are also an issue. The plan is FFmpeg to merge metadata properly and level the audio. Every engineer has shipped a "works if you don't seek" feature at least once.

## Prompts for messy, mixed-language speech

The prompt work is the most transferable part. The clean-up prompt tells GPT-4o it's looking at a podcast transcript, to fix grammar and punctuation, translate anything not in English into English, find where the podcast starts and cut unrelated content, and output only the text. Translating everything to English first, then from English to Russian, worked better than translating a mix directly.

His example is a speaker mixing "AI is cool" with the Russian word for cool, which Whisper renders in English letters; the two-step approach produces a natural Russian sentence that keeps the casual tone. Ads, intros and outros are translated as part of the episode for now.

## What still needs work

Musin plays a before-and-after sample and doesn't hide the flaw: the Russian voice carries a slight American accent. The translation is close and understandable, but it doesn't yet sound native. Quality checking is manual review today, which won't scale; the plan is automated scoring such as BLEU plus native-speaker evaluation. Next steps include automated episode splitting, FFmpeg merging and custom-trained TTS voices.

## Who should watch

Anyone building a multi-model media pipeline, especially speech in and speech out, who wants a realistic picture of the seams. The code snippets are simple; the value is in the limits and the prompt design.

## Related Conf42 talks

- [Whispering into the Future: Reinventing Speech-to-Text Transcriptions with Go and Whisper](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper) by Pratim Bhosale (SurrealDB) at Conf42 Golang 2023.
- [Building Voice AI for People Who Don't Trust AI](https://www.conf42.com/Large_Language_Models_LLMs_2026_Pavel_Shchekotov_voice_ai_trust) by Pavel Shchekotov (Denk Solutions) at Conf42 LLMs 2026.
- [Multilingual Natural Language Processing using Python](https://www.conf42.com/Machine_Learning_2021_Gajendra_Deshpande_Multilingual_Natural_Language_Processing) by Gajendra Deshpande (KLS Gogte Institute of Technology) at Conf42 Machine Learning 2021.

[Watch Rustam Musin's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Rustam_Musin_automated_content_localization)

[Watch the talk on YouTube](https://youtu.be/dvenEypvkyA).

## Watch the talk

[From Podcast to Podcast: Automated Content Localization Using OpenAI API Stack](https://www.conf42.com/Large_Language_Models_LLMs_2025_Rustam_Musin_automated_content_localization) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
