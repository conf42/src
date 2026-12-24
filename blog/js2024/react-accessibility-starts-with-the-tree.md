# Screen readers never see your React components, only the accessibility tree

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/react-accessibility-starts-with-the-tree

In short: Raihan Nismara (Telkom Indonesia) at Conf42 JavaScript 2024 on React accessibility - WCAG basics, semantic HTML, WAI-ARIA, auditing tools and getByRole tests

Your screen-reader users don't experience your React components, your CSS or even your DOM. They get the accessibility tree the browser builds from it, and every `div` pretending to be a button shows up there as exactly what it is. That's the thread running through Raihan Nismara's talk at Conf42 JavaScript 2024. The Frontend Developer at Telkom Indonesia gives a complete first course in React accessibility: who struggles with the web and why, the four WCAG principles, the React fixes, how to audit, and how to write tests that query by role.

It's an essentials talk, and says so in the title. If you're the person on your team who already runs axe in CI, this is the talk to send to everyone else.

## Who gets locked out, and by what?

He starts from the users rather than the spec. People with physical disabilities often rely on the keyboard or on assistive hardware such as sip-and-puff devices, and run into missing keyboard support, invisible focus and a focus order that jumps somewhere unexpected. Blind users hit missing alt text and unclear structure. Low-vision users fight small fonts, poor contrast, information conveyed only by colour, and fast animation. Deaf and hard-of-hearing users, and people with cognitive and learning disabilities, lose out when there are no captions, subtitles, transcripts or sign language.

The motivation comes from a line by Mary Pat Radabaugh of IBM, from 1988: for people without disabilities technology makes things easier, for people with disabilities it makes things possible. He adds the curb cut effect: the ramps cut into pavements for wheelchair users turned out to help everyone with a stroller or a bike.

## What do the WCAG principles mean in practice?

Perceivable, operable, understandable, robust. His translation: provide text alternatives and captions; make every function work from a keyboard and give people enough time with carousels and sliders; tone down animation that can trigger seizures; show users where they are (mark the current page in the nav); keep layout predictable so the header doesn't wander between pages; help people fill in forms with clear input hints and error messages; and make sure the markup works across browsers, devices and assistive technology.

## The React fixes

- **Use the real element.** A link is an `<a>`. "If you want to try to provide some link, use anchor tag," Raihan Nismara said at Conf42 JavaScript 2024. You get keyboard support, the browser's links list and bookmarking for free; a styled `span` gives you none of them.
- **Semantic structure.** `header`, `nav`, `section`, `footer` instead of a stack of `div`s, with `div`s nested inside them where you need wrappers for layout.
- **Keyboard and focus.** `tabIndex={0}` puts an element into the natural tab order; `-1` keeps it focusable from code but out of the tab order, which suits dialogs and modals. Give focus a visible style, and use `autoFocus` or a `useRef` plus `useEffect` to move focus where the user needs it.
- **Labels.** Wrap inputs in a `label` or use `htmlFor`, so a checkbox is announced with its label, its type and its state instead of a bare state.
- **Page titles in SPAs.** Update the document title on route changes; he uses React Helmet.
- **WAI-ARIA for custom widgets.** A `div`-based toggle needs `role="checkbox"` and `aria-checked` to be announced as one. `aria-labelledby` joins related text, such as a product name and its Shop now button, into one announcement, and `aria-describedby` attaches hints and errors to an input.
- **The `as` prop pattern** for components that must render different elements by context, such as a heading component that can be an `h1`, an `h2` or a `span`.

To see the tree yourself, open the Accessibility pane in Chrome DevTools.

## How do you audit and test it?

Manual checks first: Lighthouse, WAVE, the ChromeVox screen reader, Accessibility Insights for Web and the axe DevTools extension. Then automation. An accessibility linter in the editor, `eslint-plugin-jsx-a11y` for JSX, and Cypress with axe-core injected to scan whole pages.

For unit tests with React Testing Library and Jest (or Vitest), he swaps `getByTestId`-style queries for `getByRole`: find the button named Dark mode and expect `aria-pressed` to be true, or find the level-2 heading by role. Tests written that way break when accessibility breaks, not when copy changes.

Short on time or budget? Start from a component library that already handles this, such as Chakra UI, Material UI, Bootstrap, Adobe's React Spectrum or Radix. His demo CRUD app uses React Spectrum, and the ChromeVox run over it announces every control correctly.

## Who should watch

Frontend developers who know accessibility matters but have never opened the accessibility tree, and teams wanting a checklist to bring to their next sprint. The business case is in there too: a bigger audience, better UX and SEO, and in some countries legal exposure if you skip it.

## Related Conf42 talks

- Taslan A. Graham on [web accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.
- Gian Wild on [accessible JavaScript being easier than you think](https://www.conf42.com/JavaScript_2025_Gian_Wild_accessible_easier_than) at Conf42 JavaScript 2025.
- Daniel Espino Garcia on [levelling up your React hooks](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development) at Conf42 JavaScript 2024.

[Watch Raihan Nismara's talk](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend)

[Watch the talk on YouTube](https://youtu.be/RZoklzVHf6A).

## Watch the talk

[React Accessibility Essentials For Frontend Developers](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
