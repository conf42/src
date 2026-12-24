# JSX is the scene file the web never had

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/jsx-is-the-scene-file-of-the-web

In short: Steven Schkolne (MightyMeld) at Conf42 JavaScript 2023 on why browser dev tools show the DOM, not your code, and how a JSX-aware tool closes the gap

Game developers in Unity drag a button onto a screen, wire its click handler to real C# code and pause the running game to inspect it. Web developers open Chrome DevTools and stare at a DOM that looks less like their code every year. At Conf42 JavaScript 2023, Steven Schkolne, founder of MightyMeld, asks why, and argues that JSX finally gives the web what Unity, Interface Builder and Flash always had: a visual part of the code that a tool can safely edit. The second half demos MightyMeld, his product built on that idea.

## Why don't we have this already?

Schkolne gives the history three answers. The first is the one every old-timer offers: we tried it, it was called Dreamweaver. He pushes back on the folklore. Steven Schkolne said at Conf42 JavaScript 2023: "Dreamweaver actually didn't fail. It was a really successful product in terms of as maybe the first no code tool". What it never managed was the round trip. The more you worked visually, the messier the code got, and hand-written JavaScript confused it, so the back-and-forth between design and code fell apart. Its descendants (Wix, Squarespace, Webflow) are great for people who don't code and still don't go the other direction.

The second answer: we had it, it was Flash. Flash really did unify visuals and code, but it took a shortcut, a single box on the page where everything lived, much like a canvas today. It never made the jump to the open, dynamically loaded document model of the web, and it didn't survive mobile.

## Every good visual tool has a scene file

The third answer is the heart of the talk. Unity has `.unity` files, Interface Builder has `.xib`, Flash had `.fla`: files that hold layout and geometry separate from behaviour, inside environments owned by one company. The web has neither a scene file nor an owner. Early HTML was close to one, which is why Dreamweaver worked on plain pages. Then CSS and JavaScript tangled visuals with function, and MVC template layers were too shallow to help. JSX, about ten years old at the time of the talk, is his candidate: a clean separation between what appears on screen and what doesn't, bundled into components. In his words, "the time is right for web devtools to start to understand your code and allow you to work visually with it."

## What does a code-aware dev tool look like?

The demo is a React app built with Chakra UI, with the MightyMeld runtime added as a Vite plugin and a config file holding the dev server command. `npx mightymeld` opens the app in an iframe inside MightyMeld Studio. In edit mode, clicking an element shows the JSX that drives it rather than the DOM: a `NavLink` inside a `map` is one node in the tree and four things on screen. Props show up and can be edited. From there he renames text, duplicates and deletes elements, drags one above a title, tweaks a gap, drops in a JSX snippet as a building block, and tries an AI prompt to make a background green. Each change lands as a small, targeted edit in the source on disk, which you can commit from the tool or from your usual git setup. He contrasts that with the big blobs of generated code older design-to-code tools produced.

## How the pieces talk

Three components make it work across Next.js, Vite and other setups without dictating how you run your app. The Envoy runs locally beside the app: it starts your dev server with your own command, instruments the build so DOM nodes know where they came from in code, and injects a browser API. The Scribe receives the front-end code you include in the config and builds representations of components, JSX and styles. The Studio combines the two: the browser API says what you clicked, the Scribe says what code that is. An edit goes Studio to Scribe, which computes the new code, sends it to the Envoy and hot reload refreshes the app. Git operations travel the same path, since the Envoy sits on the local disk.

His closing twist: hot module reloading means the web can beat Unity here, since Unity, at least when he used it, couldn't edit on the fly.

## Who should watch

React developers who spend their days mapping DOM nodes back to components, and anyone who remembers Dreamweaver and wants a fair account of why it stalled. It is a founder demoing his own product, but the history and the scene-file argument stand on their own.

## Related Conf42 talks

- Kilian Valkhof on [moving features from JavaScript to CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html) at Conf42 JavaScript 2023.
- Francesco Sciuti on [browsers made by others](https://www.conf42.com/JavaScript_2023_Francesco_Sciuti_browsers_made_by_others) at Conf42 JavaScript 2023.
- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.

[Watch Steven Schkolne's talk](https://www.conf42.com/JavaScript_2023_Steven_Schkolne_browser_dev_tools_code)

[Watch the talk on YouTube](https://youtu.be/xax7Dt7MauA).

## Watch the talk

[Why don’t browser dev tools understand your code?](https://www.conf42.com/JavaScript_2023_Steven_Schkolne_browser_dev_tools_code) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
