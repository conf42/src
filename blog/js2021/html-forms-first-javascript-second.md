# Your fake checkbox div needs more JavaScript than the real thing

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/html-forms-first-javascript-second

In short: Austin Gil (Reveal Biosciences) at Conf42 JavaScript 2021 on enhancing native HTML forms with JavaScript instead of rebuilding them, so they work without it

The best JavaScript for a form is the JavaScript that builds on the form the browser already gave you. At Conf42 JavaScript 2021, Austin Gil, Senior Full Stack Developer at Reveal Biosciences, distils a year of writing about HTML forms into one rule: use JavaScript only for improvements that don't break native functionality, accessibility, semantics, performance or security. Progressive enhancement, with working code.

He opens with the line the rest of the talk hangs on: "the first rule of JavaScript is knowing when to use it, and therefore knowing when not to use it." JavaScript costs extra requests, more bytes, render blocking, runtime work and the chance of an error that stops everything, and it may be disabled or blocked entirely.

## What does HTML already give you for free?

A lot: input state, clickable labels, keyboard navigation and focus, screen reader support, consistent behaviour across browsers, implicit submission on Enter, and validation through required, minlength, maxlength, min, max, type and pattern. "validation built into HTML costs us zero," Austin Gil said at Conf42 JavaScript 2021. There are 24 kinds of form control to pick from.

So why do we still see a div pretending to be a checkbox? Styling, mostly. He cites Greg Whitworth's 2019 survey of 1,400 respondents: styling was the top reason people rebuild native controls, and the select was the control they rebuilt most. Making the fake one accessible means a role, aria attributes, a tabindex and separate click and keydown handlers, against an input and a label. CSS has caught up a lot (pseudo-classes such as valid, invalid and focus-within, appearance none, the visually hidden input plus sibling selector trick), and Open UI is working on proposals to make select, checkbox and file inputs styleable.

## How do you customise validation without losing the native behaviour?

The browser's ValidityState API, one of his favourites, sits on every input's validity property: a set of true/false flags matching the HTML attributes. His recipe:

- Add the novalidate attribute from JavaScript, so the native popup is suppressed only when the script is running.
- On submit, call checkValidity on the form; if it fails, focus the first invalid input, which also scrolls to it, just like the native behaviour.
- Toggle aria-invalid, and attach error messages with aria-describedby and a live region so assistive technology hears them.

His case against reaching for a validation library first: less to download, nothing new to learn, no dependency to keep patched, and a fallback if JavaScript fails. The server validates anyway, so the front end only needs to help the user.

## Why wrap every input in a form?

"I would argue that almost every input would actually benefit from having a form HTML tag wrapped around it," he said. You get native validation, Enter-to-submit without a keydown listener, and a fallback submission if your script dies. His generic fetch handler then reads everything from the markup: the URL from the action, the method from the method attribute, the payload from FormData. GET requests put the data in the query string; POST sends FormData for multipart (file) forms and URLSearchParams otherwise. He calls preventDefault only at the end, once everything has worked.

He's honest about the limits: HTML forms only do GET and POST, nested objects and arrays don't fit, GraphQL needs its own format, and the backend has to tell a fetch request (JSON back) from a native submit (redirect back).

## What else can JavaScript add?

Things HTML can't do alone: show/hide password toggles, auto-growing textareas, input masks, Ctrl+Enter to submit, repeater fields, a beforeunload warning when a half-filled form is about to be lost, and backing up non-sensitive form data in localStorage and restoring it when the user comes back.

## Where do component frameworks come in?

This, he says, is where the real superpowers are. In a Vue example he makes label and name required props, generates an id when none is given, runs validation on blur by looping over the validity flags (rangeUnderflow becomes a message about the min value), and renders errors with role alert tied to the input via aria-describedby. A form component adds custom events for valid and invalid submissions. You get the same quality everywhere, and a bug fix in one place fixes every form. The examples come from Vuetensils, the Vue library he maintains.

## Who should watch

Front-end developers who reach for a form library by reflex, anyone building design-system inputs, and teams who have lost signups to an ad blocker breaking a JavaScript-only form (which happened to Austin himself). There's a lot of code in a short talk; the slides are worth keeping open.

## Related Conf42 talks

- Abdelrahman Awad on [Vue.js form validation with VeeValidate v4](https://www.conf42.com/JavaScript_2021_Abdelrahman_Awad_Vuejs_form_validation_veevalidate_v4), the library side of the same problem.
- Alush Evyatar on [form validations with Vest](https://www.conf42.com/JavaScript_2020_Alush_Evyatar_form_validations_vest) at Conf42 JavaScript 2020.
- Austin Gil's follow-up on [JSDoc as an alternative to TypeScript](https://www.conf42.com/JavaScript_2022_Austin_Gil_jsdocs_typescript) at Conf42 JavaScript 2022.

[Watch Austin Gil's talk](https://www.conf42.com/JavaScript_2021_Austin_Gil_Super_Powered_HTML_Forms)

[Watch the talk on YouTube](https://youtu.be/ATqDrIkA8fA).

## Watch the talk

[Building Super Powered HTML Forms with JavaScript](https://www.conf42.com/JavaScript_2021_Austin_Gil_Super_Powered_HTML_Forms) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
