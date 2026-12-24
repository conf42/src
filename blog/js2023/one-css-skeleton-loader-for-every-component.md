# One CSS skeleton loader that borrows your component's layout

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/one-css-skeleton-loader-for-every-component

In short: Aleksandr Tkachenko (Playtech) at Conf42 JavaScript 2023 on Skeleton Mammoth, a pure-CSS skeleton loader driven by three classes and a data attribute

Most skeleton loader tutorials have you build a grey twin of every component, and then maintain both forever. At Conf42 JavaScript 2023, Aleksandr Tkachenko, senior software engineer at Playtech, shows Skeleton Mammoth, his open-source library that does it in pure CSS: three classes on your existing markup, and the skeleton inherits the component's own layout and dimensions.

## Why skeletons, and what's wrong with the existing ones?

A skeleton loader (also called a skeleton screen or content placeholder) mimics the page layout while data loads, the way YouTube and LinkedIn do. His case for them: better perceived performance, lower bounce rates, smoother transitions, and attention on progress rather than on waiting.

His survey of existing solutions found five recurring problems. Limited customisation, so the skeleton doesn't match the real design. Little support for screen reader users. Poor reusability: you either write a separate placeholder copy of each component or restructure the component itself, and both cost a lot of extra code. Maintenance burden as the content evolves. And framework lock-in: to use one skeleton from a big library such as MUI you still install its core.

He also weighs the alternatives and finds them wanting as replacements. Spinners are simple and universally understood but say nothing about what is loading and feel like the whole site is loading. Progress bars give precise feedback for uploads or full-page loads but lack context and are tricky to animate accurately. Showing nothing costs no effort and makes the site look slower.

## Pure CSS, no JavaScript, on purpose

His requirements were reusable across components and frameworks, configurable, feature-rich and dependency-free. That pushed him to plain CSS, written in SCSS for development but compiled to pure CSS with no runtime. The idea he keeps returning to: the skeleton should inherit the layout of whatever it is applied to.

The demo uses a React card (image, title, subtitle), though nothing is React-specific. Add `sm-loading` to the card while the data state is loading, `sm-item-primary` to the image wrapper and `sm-item-secondary` to the two text fields. That's it. The base styles hide the children's real content and visual extras like borders, and draw the skeleton in the space the element already occupies, so you never set a width or height. An empty element still renders, because the styles guarantee at least a non-breaking space. The base styles also include a part that tells screen reader users the content is loading. Remove `sm-loading` and the real card appears; the transition between the two is yours to design.

## How do you configure CSS without arguments?

CSS can't take parameters the way a JavaScript function does, and adding JavaScript would break the whole premise. His workaround is data attributes. Pass a JSON-stringified object such as `{ animation, theme, opacity }` to `data-sm-config` next to `sm-loading`, and attribute selectors match on its values and apply the right styles.

Aleksandr Tkachenko said at Conf42 JavaScript 2023: "Thus, using an attribute selection, we match elements that have an explicitly specified attribute and its values." A neat trick to steal for any CSS-only component.

## The extras that make it usable

- **Dark mode** through `prefers-color-scheme`, applied automatically unless you set a theme explicitly.
- **Reduced motion** through `prefers-reduced-motion`. Animation is on by default, but users with vestibular motion disorders who have that setting enabled get none.
- **Animations**: none, wave, wave-reverse and pulse.
- **Opacity**, so you can fit the default colours to your design without overriding them.
- **Custom properties**: every colour and animation value (duration, timing function and so on) lives in a variable on `:root`. Override the matching variables in your own stylesheet to restyle the primary item or slow the wave; the documentation lists them all.

## Who should watch

Front-end developers tired of maintaining placeholder twins of every card, and anyone building a small CSS-only library who wants to see how far classes, custom properties and attribute selectors can stretch. It is a short, focused talk about one library by its author, with a fair look at when a spinner or progress bar is the better tool.

## Related Conf42 talks

- Kilian Valkhof on [moving features from JavaScript to CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html) at Conf42 JavaScript 2023.
- Martin Alvarez-Espinar on [Quick Apps and frictionless UX](https://www.conf42.com/JavaScript_2021_Martin_AlvarezEspinar_Quick_Apps_frictionless_UX) at Conf42 JavaScript 2021.
- Taslan A. Graham on [automated accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.

[Watch Aleksandr Tkachenko's talk](https://www.conf42.com/JavaScript_2023_Aleksandr_Tkachenko_skeleton_mammoth_reusable_loaders)

[Watch the talk on YouTube](https://youtu.be/OFuPyFoiD9o).

## Watch the talk

[Skeleton Mammoth - or how I've been solving the problem of reusable Skeleton Loaders](https://www.conf42.com/JavaScript_2023_Aleksandr_Tkachenko_skeleton_mammoth_reusable_loaders) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
