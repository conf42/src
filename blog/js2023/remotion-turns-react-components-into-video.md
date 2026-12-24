# A video is just 30 screenshots a second, so React can edit one

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/remotion-turns-react-components-into-video

In short: Alfonso Graziano (NearForm) at Conf42 JavaScript 2023 on building a JSON-driven video render engine with Remotion, and rendering it at scale on AWS Lambda

If a video is a sequence of images plus an audio track, then a browser viewport screenshotted 30 times a second is a video waiting to happen. At Conf42 JavaScript 2023, Alfonso Graziano, senior software developer at NearForm, shows how Remotion turns React components into MP4s, builds a small render engine driven by a JSON timeline on top of it, and pushes the rendering out to AWS Lambda.

He opens as a sceptic. Alfonso Graziano said at Conf42 JavaScript 2023: "The first time I heard someone saying, hey, you know you can create a video with react, my reaction was like, what is this useful?" The rest of the talk is his answer.

## How does Remotion actually make a video?

The pipeline is refreshingly unmagical. You write the video as React code. Puppeteer screenshots the viewport frame by frame, and FFmpeg stitches the frames together and lays the audio on top. Around that core, Remotion ships the library with its abstractions (compositions, sequences, audio and video components), a Player component that previews a video live without rendering it, Remotion Studio for scrubbing a timeline and tweaking props, and Remotion Lambda for rendering in the cloud. Getting started is `npm init video`.

The use cases he lists are the ones that make the idea click: parameterised videos where only a few inputs change, automated workflows (a GitHub Action renders a clip and posts it to Slack or YouTube), and video SaaS products built on top, such as trimming or subtitling tools.

## A timeline is just a JavaScript object

The interesting design choice is not using Remotion directly. Graziano adds a layer: a video editor (out of scope for the talk) produces a JSON video description, and a render engine built on Remotion turns that description into a video. The JSON looks like what anyone who has opened DaVinci Resolve or Adobe Premiere Pro would expect: project settings such as FPS and name, then a timeline holding multiple video and audio tracks, each holding assets.

In code, the composition renders a timeline component that loops over the tracks. Each track becomes a Remotion sequence, and each asset gets its own sequence with a start frame and a duration in frames. Audio tracks hold audio; video tracks can hold video, images, text and even a CSS container for your own styles. The whole description is validated by a Zod schema, which pays off in Remotion Studio: the props panel becomes a form. His example is a social media manager who types in the score and the scorer's name after each goal, clicks render and has a clip ready to post. The demo is a birthday video with animated text, an image slideshow and a fade, and the project is on GitHub as alfonsograziano/create-videos-with-react-talk.

## What about rendering thousands of videos?

Two options. Render locally, meaning on any machine you own or rent, and at volume that becomes a pool of workers pulling jobs with autoscaling. Or render on Lambda, which he clearly prefers: cheap, parallel enough to render a long video in minutes, and quick to set up: "If you have an AWS account, it just takes five minutes, more or less." The catch, per the docs at the time, is that Lambda only renders videos under 30 minutes, so his pattern is Lambda by default with a fallback to a local machine for long ones.

The Lambda demo is a short script: load the deployed function's name, call `renderMediaOnLambda` with the props (the same video, with Goku swapped in for SpongeBob), then poll the render ID in a loop until the render finishes, printing progress along the way, and then show the S3 URL of the finished file.

## Who should watch

React and Node.js developers who have ever been asked to produce the same video with different names on it a few hundred times, and anyone curious how far a component model stretches. It is an introductory, demo-led talk; the value is in seeing the JSON-to-timeline layer, which is the part you would build for a real product.

## Related Conf42 talks

- Victor Lebrun on [pixel transformation with canvas](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) at Conf42 JavaScript 2020.
- Luciano Mammino on [AWS Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.

[Watch Alfonso Graziano's talk](https://www.conf42.com/JavaScript_2023_Alfonso_Graziano_videos_react)

[Watch the talk on YouTube](https://youtu.be/bbn7qJfOWLs).

## Watch the talk

[Creating videos... with React!](https://www.conf42.com/JavaScript_2023_Alfonso_Graziano_videos_react) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
