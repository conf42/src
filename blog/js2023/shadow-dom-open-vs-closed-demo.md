# Shadow DOM in six minutes, and what closed mode really hides

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/shadow-dom-open-vs-closed-demo

In short: Ankit Gupta (Intelekt AI) at Conf42 JavaScript 2023 on Shadow DOM encapsulation, open vs closed roots, and using it in React, Angular and web components

Global CSS is a shared apartment: sooner or later somebody's `button { }` rule ends up in your kitchen. At Conf42 JavaScript 2023, Ankit Gupta, a founding member and tech lead at Intelekt AI, gave a short, demo-driven introduction to Shadow DOM, the browser feature that puts a wall around a component's markup and styles, and showed what the difference between open and closed shadow roots looks like in practice.

This is a lightning-length 101, around six minutes. Watch it if Shadow DOM is still on your someday list; skip it if you already ship web components.

## What is Shadow DOM for?

Ankit Gupta said at Conf42 JavaScript 2023 that "it is a fundamental web technology that helps you encapsulate your web components and styles, making them immune to global scope." He calls it a protective shell: your component's code won't interfere with the rest of the page, and the rest of the page won't interfere with it.

He points to production users to show it isn't a toy: YouTube uses it for the video player so that custom page styles don't break the player's layout, Google Maps uses it to encapsulate the map component, and Material UI appears on the list too.

## Open or closed: who gets the key?

Shadow DOM comes in two modes, and the distinction, in his words, is how much each exposes to the outside world. You pick the mode when you call `attachShadow` on the host element.

The demo is where the talk earns its slot. He builds a page with a `custom-button` element, attaches a shadow root in closed mode, adds a style block and a single button inside it. Then he tries the obvious thing: a page-level style setting the button's background to green. Nothing happens.

The useful bit is the next step. He switches the mode to open and the page style still does nothing. Open mode doesn't let global CSS leak in; the encapsulation holds either way. What open mode gives you is a JavaScript handle. With a script that grabs the host by id, goes through its `shadowRoot`, runs `querySelector` on the button and sets the background colour, the button turns green.

Flip the mode back to closed and the button reverts to blue, and the console reports "cannot read properties of null": the `shadowRoot` property returns nothing to outside code. DevTools still shows the shadow root, labelled closed, with its styles and button visible to you as the developer. Closed hides the internals from other scripts on the page, not from the person with the inspector open.

That is the cleanest takeaway for anyone deciding between the two: both modes isolate styles, and the mode only decides whether outside JavaScript can reach in.

## Does it work with my framework?

He shows three routes:

- **React**: call `attachShadow` on the reference of a JSX element, via a ref.
- **Angular**: Shadow DOM sits at the core of Angular's component encapsulation, switched on with the `encapsulation` property in the component decorator.
- **Plain web components**: `attachShadow` inside the custom element, no framework needed.

The talk stays at the show-the-call level for each; it doesn't go into theming, slots, event retargeting or how form controls behave across the boundary. Treat it as the starting point, then read up on CSS custom properties and `::part` when you need to let consumers style your component on purpose.

## Who should watch

Frontend developers who have heard of Shadow DOM but never opened a shadow root in DevTools, and React or Angular developers curious about what the browser does natively. It is short enough to watch before your next stand-up, and the open-vs-closed demo clears up a common misunderstanding. The code is linked from his final slide.

## Related Conf42 talks

- Andrew Desmarais on [building apps with web components](https://www.conf42.com/JavaScript_2021_Andrew_Desmarais_app_web_components) at Conf42 JavaScript 2021.
- Kilian Valkhof on [moving features from JavaScript to CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html) at the same event.
- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.

[Watch Ankit Gupta's talk](https://www.conf42.com/JavaScript_2023_Ankit_Gupta_shadow_dom)

[Watch the talk on YouTube](https://youtu.be/zHAIGpVwRF0).

## Watch the talk

[Unlocking the Power of Shadow DOM](https://www.conf42.com/JavaScript_2023_Ankit_Gupta_shadow_dom) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
