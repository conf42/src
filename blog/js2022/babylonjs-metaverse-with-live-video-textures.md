# A browser metaverse in Babylon.js, from hello-world sphere to live video

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/babylonjs-metaverse-with-live-video-textures

In short: Griffin Solot-Kehl (Dolby.io) at Conf42 JavaScript 2022 on building 3D worlds in the browser with Babylon.js, video textures and live streams

You don't need a game engine install or a beefy GPU to put people in a shared 3D space; a browser tab with WebGL will do. At Conf42 JavaScript 2022, Griffin Solot-Kehl, Developer Advocate at Dolby.io, builds up a browser-based metaverse in Babylon.js live in the playground: a lit sphere first, then imported models, animated characters, video on the walls, and finally a sub-second live stream mapped onto a 3D surface.

It is a demo-heavy beginner's tour of Babylon.js, with the last third showing where Dolby.io's streaming and spatial audio plug in.

## What is Babylon.js, and who uses it?

A JavaScript library for 3D rendering on HTML5 and WebGL, backed by Microsoft. Games are the obvious use, but he lists education, blockchain and data visualisation too. The showcase includes a Minecraft recreation, Temple Run, a 3D Space Invaders, a Google Earth-style globe and a virtual art gallery, which is the bit that starts to smell like a metaverse. If it runs HTML5 and WebGL, it runs Babylon.js.

## How does a scene come together?

Everything lives in one `createScene` function, and the playground walkthrough is a good 10-minute primer:

- **Scene** from the engine, with nothing in it yet.
- **Camera**: a `FreeCamera` placed with a `Vector3`. Calling `attachControl` hands it to the mouse, keyboard or a game controller, so you stop editing coordinates and re-running.
- **Light**: a `HemisphericLight`, the usual stand-in for the sun, with an intensity that defaults to 1.
- **Meshes** from `MeshBuilder`: a sphere whose segment count trades smoothness for rendering cost (32 looks round, 2 looks like a rock), a box, a ground plane.

"Lights are very important because without lights, you won't be able to see anything," Griffin Solot-Kehl said at Conf42 JavaScript 2022. Anyone who has stared at a black WebGL canvas for an hour knows he's not joking.

From there he moves to real assets: `ImportMesh` loads a model an artist built in a tool like Maya (his demo is a detailed skull from the community gallery), so nobody has to assemble a face from boxes. The inspector gives you a scene tree, materials and textures, plus screenshot, video, GIF and export tools. Saving a playground gives it a shareable hash URL, which is how the Babylon.js community trades examples.

## Does it do VR?

Yes, out of the box. Playground scenes can be viewed on a Google Cardboard, and WebXR (the replacement for WebVR) covers Oculus, Valve Index and HTC Vive headsets. He shows a car scene with a VR goggles button and flags that its `createDefaultVRExperience` call is the older API: check the docs for the current way.

## Making it move: render loops and video textures

Animation runs through `scene.onBeforeRenderObservable`, a loop inside the render function that reacts to input. His demo character idles, walks and turns from the keyboard and dances on a key press, all without a manual re-render. The slide's practical warning: remember to add a stop command.

Video works the way HTML5 video does, except the output is a texture. `BABYLON.VideoTexture` puts a clip on a plane, a box or someone's head, with play and pause wired to GUI buttons in the scene. In his VS Code walkthrough he scales the 16:9 frame down so it doesn't cost too much to render, and uses the double-side option so the video shows on both faces of the plane.

## Live streams as textures

"I don't think it would be that much of a metaverse if we only had pre recorded videos," he said.

This is the Dolby.io part. Swap the texture's source from a local file to a Dolby.io stream URL (free API credentials, a token for auth) and the same `VideoTexture` code shows a live broadcast; he starts his own camera stream from the dashboard and it appears inside the scene. The pitch is latency: a DJ greeting a virtual crowd reaches them in milliseconds rather than the seconds traditional streaming takes, which matters for concerts, lectures, live sports and auctions. Spatial audio goes one step further: feed object positions from Babylon.js into Dolby's communications SDK and each voice comes from where that avatar stands. He points to odyssey.stream as a customer example.

## Who should watch

Web developers who have never touched 3D and want a gentle, code-on-screen start, and anyone building virtual events who wants to see live video inside a WebGL scene. It's an intro, and the streaming section shows the speaker's employer's product, so evaluate that part alongside alternatives. His self-paced workshop repo is linked at the end.

## Related Conf42 talks

- Dmitrii Ivashchenko on [moving from WebGL to WebGPU](https://www.conf42.com/JavaScript_2023_Dmitrii_Ivashchenko_webgl_to_webgpu) at Conf42 JavaScript 2023.
- Alok Kumar on [building a 3D website with React Three Fiber](https://www.conf42.com/JavaScript_2024_Alok_Kumar_5_3dwebsite_r3f_webdevelopment) at Conf42 JavaScript 2024.
- Sean DuBois on [the secret power of WebRTC](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power) at Conf42 Golang 2021.

[Watch Griffin Solot-Kehl's talk](https://www.conf42.com/JavaScript_2022_Griffin_SolotKehl_babylonjs_create_3d_metaverse_environments)

[Watch the talk on YouTube](https://youtu.be/WLu6NKYqFQs).

## Watch the talk

[Learn BabylonJS to Create Your Own 3D Metaverse Environments](https://www.conf42.com/JavaScript_2022_Griffin_SolotKehl_babylonjs_create_3d_metaverse_environments) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
