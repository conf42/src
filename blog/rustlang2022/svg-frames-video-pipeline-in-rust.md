# Render video frames as SVG, encode them with libav, skip the browser

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/rustlang2022/svg-frames-video-pipeline-in-rust

In short: Dmitriy Kovalenko (Lightsource) at Conf42 Rustlang 2022 on building videos from code in Rust with SVG frames, libav encoding and a GPU renderer

The most popular video editors people use for TikTok-style content render their frames through a browser, HTML and CSS. Dmitriy Kovalenko, Lead Software Engineer at Lightsource, used his Conf42 Rustlang 2022 talk to show the alternative he spent about a year and a half building: fframes, a Rust framework where every frame is an SVG, rendering is parallel on the CPU (or tessellated on the GPU), and encoding goes straight through libav instead of a pile of PNGs on disk.

It doubles as a compact primer on how video actually works, which is reason enough to watch it.

## Why Rust for video at all?

His argument is about memory, not fashion. Kovalenko said at Conf42 Rustlang 2022: "you will notice that the main problem of video is memory and garbage collector." A 4K frame is a loop over roughly 8 million pixels, and you do that for every frame. A runtime that pauses to collect garbage mid-render is a runtime that drops frames.

## What is a video file, really?

He walks through it from the container down. MP4 is a container, not a codec; it holds an image stream and an audio stream, each split into frames with separate presentation and decoding timestamps, because an encoder may need the next frame to decode the current one. Audio frames bundle samples, typically 48,000 per second. The codec is the maths for making a sequence of images smaller: HEVC (H.265), his pick for the codec that should be used everywhere, has a specification of over 700 pages.

Nobody wants to implement 700 pages, so libav (the library half of FFmpeg) does it. The lazy path is one FFmpeg command over a folder of numbered PNGs, which is how many free mobile and web editors work. The faster path calls libav's C API from Rust and encodes manually: raw image, convert to YUV, send to the encoder, get a packet, stamp it, write it to the container. The YUV step gets a nice history detour: it is a leftover from analogue TV, where colour had to ride on top of a black-and-white signal without breaking old sets.

## Why SVG for frames?

The frame-rendering problem is where the talk gets opinionated. Kovalenko said at Conf42 Rustlang 2022 that "today, surprisingly, browser is still the most popular way to render any kind of static content." OBS overlays and GitHub's social preview images are both rendered in a browser.

His list of requirements for a frame format: fixed dimensions, easy to animate, GPU-friendly, specified, and above all debuggable. SVG ticks every box. In fframes you write SVG inside a Rust macro, with Rust expressions and animations inline, and the same definition feeds two things: a Wasm bridge that drives a live editor preview, and a renderer that turns frames into images for the encoder. You can design a frame in Figma, copy it as SVG and paste it into the macro.

For rendering he started on resvg, the Rust SVG library with around 1,500 tests that he says renders SVG more precisely than Chrome, and now runs his own fork tuned for sequential frames, so unchanged parts are not re-rendered.

## CPU first, GPU when it blurs

The CPU renderer simplifies SVG ahead of time to plain paths, then uses Rayon to give each core its own chunk of frames; the chunks are encoded so they can be concatenated at the end. That is fast until you hit shadows, gradients and blur, which force multiple passes over every pixel. For those he built a GPU renderer from scratch that tessellates paths into vertices and indices. He is upfront that it was not yet fully compatible with SVG, and that on a simple hello-world video the parallel CPU path is still competitive; the GPU wins on full-page blurred gradients.

Audio gets the same treatment: decode, mix, encode, plus an API that hands you frequency data so you can draw a visualiser. That was how the project started, as a podcast visualiser, and he quotes an hour of podcast video rendered in about 15 minutes on CPU alone.

## Who should watch

Rust developers curious about multimedia, and anyone generating video from data who is currently shelling out to a headless browser. It is part product launch (fframes opened its beta at the talk), part codec primer; the primer stands on its own.

## Related Conf42 talks

- Alfonso Graziano on [creating videos with React](https://www.conf42.com/JavaScript_2023_Alfonso_Graziano_videos_react), the browser-side take on the same idea.
- Giovanni Laquidara on [building a video editing app](https://www.conf42.com/Mobile_2022_Giovanni_Laquidara_develop_video_editing_app_in_5_steps) at Conf42 Mobile 2022.
- Dmitry Kudryavtsev on [Rust native modules versus WebAssembly](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs) at the same event.

[Watch Dmitriy Kovalenko's talk](https://www.conf42.com/Rustlang_2022_Dmitriy_Kovalenko_programmatic_videos)

[Watch the talk on YouTube](https://youtu.be/1m9bZ8ztl6s).

## Watch the talk

[The art of programmatic videos with rust](https://www.conf42.com/Rustlang_2022_Dmitriy_Kovalenko_programmatic_videos) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
