# Diffusion models still can't serve ramen without chopsticks

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/diffusion-cannot-skip-the-chopsticks

In short: Jayram Palamadai (University of Chicago) at Conf42 Python 2024 on how diffusion models work, where they still fail, and how C2PA could tag AI media

Ask DALL-E for a bowl of ramen without chopsticks and you will get chopsticks, every time. At Conf42 Python 2024, Jayram Palamadai, an AI researcher at the University of Chicago, uses that failure to explain what diffusion models really learn, after a tour of how they work, the research pushing them into video and 3D, and the provenance standards meant to keep photorealistic fakes in check.

Honest scope: the abstract mentions his own text-to-3D research, but the talk is a broad survey of visual generative AI rather than a walkthrough of it. It is also a snapshot of early 2024, recorded just after OpenAI showed Sora, which forced him to rewrite part of the deck.

## How does diffusion actually work?

Two processes. The forward process adds noise to an image step by step (x0, x1, x2...) until only noise is left, with a schedule controlling how much noise each step adds. A linear schedule adds the same amount every time; he points to OpenAI researchers using a non-linear schedule that preserved image quality for longer. Each step depends only on the previous one, which makes it a Markov chain.

The reverse process is where the model earns its keep. It takes a noisy image, predicts the noise separating it from the original, subtracts it, then, counterintuitively, adds some noise back to land on an intermediate step, and predicts again. Repeat, and the approximation keeps improving. Combined with text encoders, this is the basis of DALL-E 3, Stable Diffusion and Imagen.

## What is the research doing with it?

He picks a handful of recent projects:

- **NVIDIA Picasso**, for enterprises training custom visual models on their own libraries through the Edify platform, with Shutterstock, Getty Images and Adobe among the early adopters.
- **Live Portrait 3D**, an NVIDIA project that turns a single face portrait into a neural radiance field (NeRF) in real time, at 24 frames per second on consumer hardware. A NeRF maps a 5D input (x, y, z plus two viewing-direction coordinates) to colour and opacity.
- **Simulated tennis** learned from broadcast video, using hierarchical policy networks that chain shots into rallies with realistic physics and no annotations of stroke types.
- **Diffusion for 3D models** from Tsinghua University researchers, producing objects you can manipulate in six degrees of freedom.

## Where do the models still fall over?

The ramen test is the memorable one: the training data seems to have chopsticks in every ramen photo, so the model cannot imagine the bowl without them. That raises his real question, whether AI can be creative or only reflects the creativity of its training data, which matters in the fight between AI companies and artists.

He also ran Winograd schemas, sentences that need context to resolve, through DALL-E. A bowling ball breaking a table worked. A trophy too large for a suitcase worked. The prompt "the large ball crashed right through the table because it was made of styrofoam" failed: everything in the room came out as styrofoam. Physics and object interaction remain weak in video too; in Sora clips he points out a chair that floats and morphs, a flame that ignores the wind, and wax that melts the wrong way.

Then a twist: one clip he shows as AI footage is a real drone flight over Chicago, and it does not look out of place.

## How do we tell what is real?

He expects fakes to become impossible to spot with the naked eye within a couple of years, and lists the risks: tampered security footage and evidence, ads for products that do not exist, propaganda dressed up as educational video. His optimism rests on C2PA, a proposed specification recording the origin and edit history of media, from camera to Photoshop to YouTube. "This would ensure that every pixel edited would leave a footprint," Jayram Palamadai said at Conf42 Python 2024. He notes that OpenAI pledged to adhere to C2PA once Sora is released.

The second safeguard is, in his words, "the solution turns out to be more AI": TikTok requires users to tag AI-generated content, which builds a labelled dataset for training media classifiers.

## Who should watch?

Developers who use image models but never looked under the hood, and anyone who wants a quick map of the provenance debate. If you want code or the text-to-3D work from the abstract, this is not that talk.

## Related Conf42 talks

- Kevin Scott on [image super resolution](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution) at Conf42 JavaScript 2020.
- Ritvi Mishra on [generative art](https://www.conf42.com/Observability_2023_Ritvi_Mishra_generative_art_rising_wave) at Conf42 Observability 2023.
- Manuel Heinkel and Puria Izady on [generative AI security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security) at Conf42 Large Language Models 2024.

[Watch Jayram Palamadai's talk](https://www.conf42.com/Python_2024_Jayram_Palamadai_visual_generative_AI)

[Watch the talk on YouTube](https://youtu.be/zHdHgcOugGk).

## Watch the talk

[Decoding Algorithmic Artistry: Navigating the Technical Landscape of Visual Generative AI](https://www.conf42.com/Python_2024_Jayram_Palamadai_visual_generative_AI) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
