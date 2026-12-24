# Your framework is tech debt, and the browser is the way out

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/web-components-instead-of-a-framework

In short: Andrew Desmarais (Meltwater) at Conf42 JavaScript 2021 on building whole apps with web components, from Shadow DOM and slots to routing and state

Andrew Desmarais opens with a line designed to start arguments: every front end framework you pick is a future rewrite. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), the Principal Software Engineer at Meltwater, a full stack developer of 17 years who started on back ends, made the case for building your next application on web components and the platform alone, then answered the questions people always ask him about routing, styles and state.

It's an opinionated talk, and he means it to be. It's also short on hand-waving: each objection gets a concrete tool or a few lines of config.

## Why treat framework code as debt?

"Every line of front end code is tech debt when it's written in a framework," Andrew Desmarais said at Conf42 JavaScript 2021. His exhibit is AngularJS: the best option of its day, adopted widely for enterprise software, deprecated years later, with end of support set for December 31, 2021. Every one of those apps had to be rewritten into something, and he'd like that something to be web components.

The general charges: frameworks equate to vendor lock-in, upgrade fatigue is real (skip upgrades and you skip security patches and speed improvements), and every framework drags in a dependency tree you don't control, which is how left-pad broke builds across the web. And in the framework wars, he says, you always pick wrong.

## What's actually in the box?

Web components are four pieces of the platform:

- **Custom elements**: your own HTML tags. The only rules are all lowercase and at least one hyphen, so even a tag called `t-` is valid, to his visible dismay. Lifecycle methods (`connectedCallback`, `disconnectedCallback`, `attributeChangedCallback`) will feel familiar to anyone coming from a framework.
- **Shadow DOM**: a miniature DOM isolated from the main document. Styles inside it don't leak out, so you can use plain class names, or even tag selectors, with no build tooling to obfuscate them.
- **Slots**: consumers bring their own content, like content projection in Angular, children in React or slots in Vue. His card component takes a title, image and description and handles the layout.
- **Templates**: predefined HTML cloned quickly for faster rendering.

The documentation, he points out, is MDN, which beats most framework docs.

## Is it enterprise ready?

YouTube is built on web components, which he shows using the Web Component DevTools extension to inspect attributes, properties and slots. The Nintendo web store is too. Browser support covers all major modern browsers, with polyfills for IE11 if you must. And the upgrade problem flips: when something needs patching, the browser vendors ship it.

Delivery can be a single script tag pointing at native ESM, with markup that stays plain, readable HTML. If you want bundling and minification, he shows webpack doing it in nine lines of config and Rollup with Terser in 13.

## But how do I handle templates, routing and state?

The second half is his answer to the people he has to convince:

- **Dynamic templates**: it's just JavaScript, so template literals cover most cases. For more, lit-html at about 6 KB adds template rendering plus data, event, attribute and property binding; µhtml-style libraries at around 2 KB go smaller.
- **Data binding**: a web component is an object like any other, so grab it with a query selector and set complex data on a property.
- **Routing**: the standalone Vaadin Router gives child routes, fallback routes, route parameters, redirects and lazy loading of bundles, for example only loading the second page of a wizard when someone navigates there.
- **Sass**: you need a build step. Webpack does it with sass-loader and raw-loader so the stylesheet imports as text for the shadow root's style tag; Rollup's Sass plugin with output set to false is simpler.
- **State**: keep it simple. He uses singletons, for example one user service instantiated once and referenced anywhere. Redux works but is usually overkill; on GraphQL, Apollo's caching covers it.

## Who should watch

Teams staring at an AngularJS (or any ageing framework) rewrite, and developers building design systems that have to work across several frameworks. If you're happily shipping React, it's still worth half an hour to hear the counter-argument made well.

Related Conf42 talks:

- Ankit Gupta on [the Shadow DOM](https://www.conf42.com/JavaScript_2023_Ankit_Gupta_shadow_dom) at Conf42 JavaScript 2023.
- Tomasz Krajewski on [micro frontends foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations), also at Conf42 JavaScript 2021.
- Kilian Valkhof on [features moving from JavaScript into CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html) at Conf42 JavaScript 2023.

[Watch Andrew Desmarais's talk](https://www.conf42.com/JavaScript_2021_Andrew_Desmarais_app_web_components)

[Watch the talk on YouTube](https://youtu.be/JwnJt9XZl8s).

## Watch the talk

[Build your next app with web components!](https://www.conf42.com/JavaScript_2021_Andrew_Desmarais_app_web_components) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
