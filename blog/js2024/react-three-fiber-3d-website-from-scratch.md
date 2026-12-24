# A spinning box to a flying bird in one React Three Fiber session

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/react-three-fiber-3d-website-from-scratch

In short: Alok Kumar (UtkalLabs) at Conf42 JavaScript 2024 on building a 3D scene with React Three Fiber and Drei, from mesh basics to models and Netlify deploys

Three.js has a reputation for boilerplate, and React Three Fiber is the argument that most of it can go. At Conf42 JavaScript 2024, Alok Kumar, Software Engineer at UtkalLabs, live-coded a 3D scene in a Vite and React project, from a single mesh through lights, shadows, animation and an imported glTF model, and then deployed it like any other static site.

It is a beginner-friendly, hands-on session. If you know React and have never touched WebGL, this is the on-ramp.

## What sits under R3F?

He builds the stack bottom-up. WebGL is the JavaScript API that gives the browser low-level GPU access for 2D and 3D graphics. Three.js abstracts it into a scene graph with geometries, materials, textures, lighting and animation. React Three Fiber (R3F) then brings React's declarative model to Three.js: JSX and hooks to manage the scene, reusable components for 3D objects, and easy integration into existing React apps. Drei, a community collection of ready-made helpers for R3F, covers the rest.

For motivation he shows NASA's interactive solar system, where you can zoom to a satellite and orbit it, and his own portfolio: a laptop model with his résumé scrolling on its screen.

## How much code does R3F save?

The vocabulary comes first: a scene is the stage, objects are the actors, a camera is the point of view, and a renderer draws the scene from that camera. An object is a mesh, which combines a geometry (shape) with a material (look).

The native Three.js version needs a canvas element, a `querySelector`, a scene, a `BoxGeometry`, a `MeshBasicMaterial`, a mesh added to the scene, a `PerspectiveCamera` and a `WebGLRenderer`. The R3F version is a `<Canvas>` wrapping a `<mesh>` with a geometry and a material inside. Alok Kumar said at Conf42 JavaScript 2024 that "Canvas comes prebuilt with camera, renderer, and everything." Defaults you can override when you need to.

## From flat to 3D

A torus knot with a basic material looks like a 2D sticker. Swapping in a normal material, which maps normal vectors to RGB colours, makes the curvature visible. Then come two Drei helpers: an axes helper to show X (red), Y (green) and Z (blue), and `OrbitControls`, which lets you rotate and zoom the camera instead of staring at the front of the object. Position, rotation and scale props handle transformations.

## Why animate with delta?

Animation runs through the `useFrame` hook, which fires on every rendered frame and passes the scene state and `delta`, the time since the last frame. Attach a ref to the mesh and change its position or rotation per frame. Add a fixed amount per frame, he points out, and the object travels twice as far per second on a 60 FPS screen as on a 30 FPS one. So "instead of going with plain units, we'll be using Delta for our animations": the motion is smoother on the faster screen, but both objects end up in the same place after a second.

## Lights, shadows, backgrounds

Standard materials react to light, so his purple box turns black until he adds one. He walks through ambient light (everything lit equally), directional light (sun-like), point light and spotlight. Shadows need three opt-ins: `shadows` on the canvas, `castShadow` on the light and the box, and `receiveShadow` on a ground plane. His performance warning is worth keeping: a moving object's shadow is recomputed every frame, so only add shadows to objects that actually need them. A Drei `Environment` component turns a photo into a background, with visible seams if the image wasn't shot for 360 degrees.

## Models and deployment

Real scenes use models, typically made in Blender and exported as glTF or GLB (Three.js also supports OBJ and FBX). He loads a licensed bird model with Drei's `useGLTF`, renders it through a `primitive` component, scales it down to 0.03 after some trial and error, and reuses the same ref and `useFrame` code to make it fly. Deployment is anticlimactic in the best way: `npm run build`, then ship the `dist` folder to Netlify, Vercel or GitHub Pages like any static site.

## Who should watch

React developers who want a first 3D scene on a page, and anyone who bounced off raw Three.js. People already shipping production R3F won't learn much new, though the shadow-cost reminder is a good one.

## Related Conf42 talks

- Griffin Solot-Kehl on [creating 3D environments with BabylonJS](https://www.conf42.com/JavaScript_2022_Griffin_SolotKehl_babylonjs_create_3d_metaverse_environments) at Conf42 JavaScript 2022.
- Dmitrii Ivashchenko on [migrating from WebGL to WebGPU](https://www.conf42.com/JavaScript_2023_Dmitrii_Ivashchenko_webgl_to_webgpu) at Conf42 JavaScript 2023.
- Ivan Chiou on [a ROS environment with Python and Three.js](https://www.conf42.com/Python_2024_Ivan_Chiou_virtualphysical_ros_python_threejs) at Conf42 Python 2024.

[Watch Alok Kumar's talk](https://www.conf42.com/JavaScript_2024_Alok_Kumar_5_3dwebsite_r3f_webdevelopment)

[Watch the talk on YouTube](https://youtu.be/WpLtUz5Mqz8).

## Watch the talk

[3D-fying Your Website Using R3F](https://www.conf42.com/JavaScript_2024_Alok_Kumar_5_3dwebsite_r3f_webdevelopment) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
