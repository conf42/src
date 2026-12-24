# That feature you built in JavaScript may now be one line of CSS

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/check-if-it-still-needs-javascript

In short: Kilian Valkhof (Polypane) at Conf42 JavaScript 2023 on replacing JS toggles, sliders, accordions, modals and scroll effects with native HTML and CSS

Once you've learned how to build a slider in JavaScript, you never learn it again, and that is the problem. At Conf42 JavaScript 2023, Kilian Valkhof, founder of Polypane, ran through a grab bag of features that used to need JavaScript and now ship in the browser as HTML and CSS: toggles, autosuggest, colour pickers, smooth scrolling, carousels, accordions, modals and container-aware components, plus a look at what was coming next.

He is no JavaScript hater. Polypane, his browser for developers, is built with web technologies, so he writes "a ton of javascript all day, every day." The talk is about checking your assumptions.

## Why prefer HTML and CSS at all?

His argument is the rule of least power: choose the least powerful language suitable for a given purpose, which on the web means HTML over CSS over JavaScript. JavaScript can throw, fail to load, cost resources to download and run, and lock out keyboard and assistive technology users. HTML and CSS are declarative: you tell the browser what you want and let it do the heavy lifting.

The takeaway he wants you to leave with: "just because you know that something needs Javascript, that doesn't necessarily mean that it's still true in modern browsers," Kilian Valkhof said at Conf42 JavaScript 2023. Check every now and then.

## Form controls the browser already wrote for you

- **Custom toggles.** A checkbox inside a label (clicking anywhere on the label toggles it, for free), `appearance: none` so the browser stops treating the input as replaced content and gives you back the `::before` pseudo-element for the nib, and `:checked` to slide it across. Accessibility comes along because it is still a checkbox.
- **Focus styles.** Use `:focus-visible` so the outline appears for keyboard users only. And instead of `outline: none`, use `outline-color: transparent`: it looks identical until someone turns on Windows forced colours mode, where the browser replaces the transparent colour with one they can actually see.
- **Autosuggest.** A `<datalist>` linked to an input through the `list` attribute filters options as you type and still accepts free text.
- **Colour picker.** `<input type="color">` comes with an eyedropper that can pick colours from anywhere on the screen, outside the browser too, something a web page is never allowed to do itself. Add `color-scheme: dark` (or `dark light`) and native controls follow the user's theme.

## Scrolling without a jQuery plugin

The old way was a jQuery snippet animating `scrollTop` to an anchor's offset. The new way is `scroll-behavior: smooth`, and every internal link is upgraded. The same option exists in `scrollTo` and `scrollBy` via `behavior: "smooth"`.

He makes a point of the accessibility catch: for people with vestibular disorders the smooth scroll is what makes them unwell. So the default should be no smooth scrolling, enabled only inside `prefers-reduced-motion: no-preference`.

Two finishing touches: `scroll-margin-top` so the target doesn't land under a fixed header, and the `:target` pseudo-class to highlight the section you just jumped to. Then scroll snap for carousels: `scroll-snap-type` on the parent, `scroll-snap-align` on the children. His demo centres randomly sized cards with one declaration, and he invites you to estimate the JavaScript you'd have written for that instead.

## Accordions and modals are just elements

`<details>` and `<summary>` give you an accordion, with the `open` attribute as the initial state that updates as the user clicks (unlike a JSX prop, it doesn't stay stuck open). His one gotcha: add a pointer cursor and hover state to `summary`, because it doesn't look clickable by default.

`<dialog>` needs a sliver of JavaScript, a call to `showModal()`. In return you get focus trapping, a `::backdrop` you can blur, closing through a form with `method="dialog"`, `returnValue` to tell which button was pressed, and placement in the top layer, so no z-index wars with the chat widget. Unlike `alert` and `confirm`, it doesn't block the main thread.

## Components that know their own size

Container queries let a component change layout based on its parent's width rather than the viewport's, with `cqw` and `cqh` units alongside `vw` and `vh`. It replaces the layout prop you pass depending on where a component lands.

## What was still on the horizon in late 2023

He closes with features that were partly shipped at the time: CSS masonry (behind a flag in Firefox, in Safari Technology Preview), `selectlist`, a fully stylable select that had been renamed from `selectmenu` less than a month earlier, the `:has()` selector (in Chrome and WebKit, in Firefox Nightly), which he uses to reveal a free-text Other field with zero listeners, and scroll-driven animations in Chromium as a replacement for scroll-linked JavaScript animation libraries. Check current browser support before copying those four.

## Who should watch

Frontend developers who learned their patterns before 2020 and haven't revisited them, and anyone reviewing a dependency list that includes a slider, a modal library and a scroll plugin. The accessibility notes alone justify the time.

## Related Conf42 talks

- Ankit Gupta on [Shadow DOM](https://www.conf42.com/JavaScript_2023_Ankit_Gupta_shadow_dom) at the same event.
- Julia Ziebinska on [cutting the carbon cost of frontend code](https://www.conf42.com/JavaScript_2023_Julia_Ziebinska_better_web_reducing_carbon_emissions), also at Conf42 JavaScript 2023.
- Andrew Desmarais on [building apps with web components](https://www.conf42.com/JavaScript_2021_Andrew_Desmarais_app_web_components) at Conf42 JavaScript 2021.

[Watch Kilian Valkhof's talk](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html)

[Watch the talk on YouTube](https://youtu.be/7Anf2Sk9vaA).

## Watch the talk

[Stop using JavaScript for that: moving features from JS to CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
