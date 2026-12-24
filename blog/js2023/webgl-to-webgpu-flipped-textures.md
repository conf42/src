# Moving from WebGL to WebGPU, and why your textures come out upside down

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/webgl-to-webgpu-flipped-textures

In short: Dmitrii Ivashchenko (MY.GAMES) at Conf42 JavaScript 2023 on porting WebGL code to WebGPU pipelines, WGSL shaders and new coordinate conventions

Port a WebGL renderer to WebGPU and the first bug report is usually the same: everything is upside down, and half the scene vanishes too early. At Conf42 JavaScript 2023, Dmitrii Ivashchenko, lead Unity developer at MY.GAMES, walked through what actually changes between the two APIs (devices instead of contexts, pipelines instead of programs, WGSL instead of GLSL, uniform buffers only) and the convention differences that explain those two bugs.

It is a dense, code-first tour aimed at people who already know WebGL. If you've never bound a buffer, start elsewhere.

## Why move now?

WebGL 2.0 (2017) still sits on OpenGL ES 3.0, while native graphics moved on to Vulkan, Direct3D 12 and Metal, which give developers lower-level control, and those three are the foundation WebGPU is built on.

At the time of the talk, WebGPU had shipped in Chrome 113 and Edge 113, with Firefox and Safari in development. On the engine side Babylon.js had full support, Three.js experimental support, PlayCanvas was in development, Unity had announced early experimental support in the 2023.2 alpha and Cocos Creator officially supported it. His conclusion: it's a wise move to start migrating, or at least to prepare projects for it.

## What replaces the WebGL context?

In WebGL you get a context from a canvas, and it is tied to that canvas. WebGPU starts with an adapter from `navigator.gpu.requestAdapter()`, which represents a GPU (possibly a software one such as SwiftShader) and can be chosen by power preference. From the adapter you request a device, the main interface for creating textures, buffers and pipelines, then configure a canvas context against that device. One device can render to several canvases, or to none.

Features (such as `texture-compression-bc` or `timestamp-query`) and limits (such as `maxTextureDimension2D` or `maxBindGroups`) are the rough equivalent of WebGL extensions, with one catch: you only get what you ask for when requesting the device, otherwise you're on the baseline defaults.

Commands are recorded through a command encoder into render and compute passes, finished into a command buffer and submitted to the device's queue, which at the time was the only queue available.

## Programs out, pipelines in

The biggest conceptual shift is state. A WebGL program combines vertex and fragment shaders, and everything else (blending, vertex layout and so on) is global state you set before each draw call. That is flexible and, on large projects, error-prone.

A WebGPU render pipeline bundles the shaders with the rendering state into one object. Building one looks more verbose, but as Dmitrii Ivashchenko said at Conf42 JavaScript 2023, "WebGpu encapsulates more aspects of rendering into a single object," which makes rendering more predictable and harder to get wrong.

## Uniform buffers, and only uniform buffers

Plain WebGL sets uniforms one API call at a time. WebGL 2 added uniform buffers, with `bindBufferRange` to bind slices of a large one; WebGPU does the same with dynamic offsets passed to `setBindGroup`. The difference is that WebGPU has no individual uniforms at all. Modern GPUs prefer one big block of data over many small ones, so his advice is one large buffer, with different parts used for different draw calls, instead of recreating and rebinding small ones.

That also suggests the migration path: move to WebGL 2 and uniform buffers first, and the jump to WebGPU gets smaller.

## WGSL instead of GLSL

WGSL is more verbose than GLSL but recognisable, with stricter typing and explicit data sizes. Vertex and fragment entry points can live in the same shader module as long as their function names differ. For converting existing shaders he points to Naga, a Rust library that translates GLSL to WGSL and runs in the browser through WebAssembly.

## Why is everything flipped, and why is it clipped?

Two conventions bite almost everyone:

- **Texture origin.** OpenGL and WebGL put the first pixel at the bottom left; Direct3D and Metal use the top left, and WebGPU follows them. If your WebGL code reads pixels from the framebuffer, a `y = 1 - y` adjustment fixes the coordinates.
- **Clip-space depth.** WebGL uses -1 to 1; WebGPU uses 0 to 1, like Direct3D, Metal and Vulkan. Objects disappearing or clipping too soon is the symptom. Generate a 0-to-1 projection matrix (gl-matrix has `perspectiveZO`), or pre-multiply an existing projection matrix with one that remaps the range.

## Performance tips

Keep the number of pipelines small, since every extra pipeline is more state. Don't create a pipeline and use it immediately: creation finishes on another thread and the queue stalls waiting for it, causing visible jank. Leave time between creation and first use, or better, use `createRenderPipelineAsync`. And use render bundles, prerecorded reusable chunks of a render pass, to cut JavaScript overhead; GPU performance is the same either way.

## Who should watch

Graphics and game developers with a WebGL codebase deciding when to migrate, and engine contributors who want the conceptual map before diving into the spec.

## Related Conf42 talks

- Renaldi Gondosubroto on [building a custom graphics library](https://www.conf42.com/JavaScript_2020_Renaldi_Gondosubroto_custom_graphics_library) at Conf42 JavaScript 2020.
- Victor Lebrun on [canvas pixel transformation](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) at Conf42 JavaScript 2020.
- Andrey Makarov on [a battleship game](https://www.conf42.com/JavaScript_2023_Andrey_Makarov_battleship_game) at the same event.

[Watch Dmitrii Ivashchenko's talk](https://www.conf42.com/JavaScript_2023_Dmitrii_Ivashchenko_webgl_to_webgpu)

[Watch the talk on YouTube](https://youtu.be/KOuzoUQhhrE).

## Watch the talk

[Migration from WebGL to WebGPU](https://www.conf42.com/JavaScript_2023_Dmitrii_Ivashchenko_webgl_to_webgpu) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
