# Rust and WebAssembly for the heavy bits of responsive UI

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/rust-and-wasm-for-the-heavy-bits-of-responsive-ui

In short: Nitish Mehrotra (Meta) at Conf42 Rustlang 2024 on keeping HTML, CSS and JavaScript for adaptive UI and handing the heavy computation to Rust via WebAssembly

Responsive design is mostly CSS, and Nitish Mehrotra does not pretend otherwise. At Conf42 Rustlang 2024, Nitish, a Software Engineer at Meta, lays out a layered approach to adaptive web components: semantic HTML5 and CSS3 for structure and layout, JavaScript for interaction, and Rust compiled to WebAssembly for the parts where raw performance matters.

Be clear on what you are getting. This is a broad survey of adaptive web practice with a Rust thread running through it, not a walkthrough of Rust code. There is no repository and no benchmark on screen. It works best as a checklist.

## Where does Rust fit in a CSS problem?

Nitish raises the question himself: "where does Rust fit, fit into this picture?" His answer is narrow. HTML5 gives semantic structure with header, nav, main and footer. CSS3 does the adapting through media queries, Flexbox and Grid, so a multi-column desktop layout collapses to a single column on a phone. JavaScript handles menus, modals and live updates.

Rust enters through WebAssembly, which runs in the browser at what he calls near-native performance. His example is a data visualization tool that has to render large data sets in real time. The same reasoning applies to heavy computation or data processing that should not compromise on security. He adds that Rust's memory safety and concurrency features help you build performant code that is free from common vulnerabilities.

## Adaptive means more than layout

The most useful section is the list of things that should change between devices, beyond column counts:

- **Visual hierarchy.** What is primary on a desktop may need to be de-emphasized on a small screen.
- **Information density.** A large screen can show multiple sections at once; a small one gets overwhelmed.
- **Load behavior.** Responsive imagery with `srcset` and `sizes`, formats such as WebP, caching and code minification, especially where network conditions vary.

He also recommends user research and analytics to decide where to spend optimization effort. If a good share of your users are on low-bandwidth connections, prioritize image weight and page size.

## Progressive enhancement is the inclusion strategy

Nitish defines it plainly: "Progressive enhancement is a design strategy that ensures your website functions for all users". Start with clean, readable text and basic navigation that works anywhere, then layer animations, richer layouts and interaction for capable browsers. His claimed benefits are accessibility for people on old devices or with disabilities, better performance on slow connections and better SEO. Rust's role here, in his framing, is keeping the advanced features smooth without hurting users on weaker devices.

## Test on real devices, then keep testing

On testing, he points to BrowserStack for real devices in the cloud and Chrome DevTools for local debugging, plus Selenium or Cypress for automated cross-browser runs. Nitish said at Conf42 Rustlang 2024: "Testing should not be a one-time process." For accessibility he lists semantic HTML with ARIA roles, keyboard navigability and automated checkers such as Axe, Lighthouse and WAVE. He adds that Rust's strict type system helps prevent bugs that could otherwise become accessibility problems, a claim he states without example.

## Who should watch

Front-end developers who write mostly JavaScript and want a map of where Rust and WebAssembly might fit, and teams building a responsive and accessibility checklist. If you want a working Rust-to-WASM component, pair it with something more hands-on. [Watch Nitish Mehrotra's talk](https://www.conf42.com/Rustlang_2024_Nitish_Mehrotra_web_adaptive_components_design) on the Conf42 page.

## Related Conf42 talks

- [A New Way to Build for the Web](https://www.conf42.com/Rustlang_2024_Andreas_Moller_web_build_design_development) by Andreas Moller (toddle), a different answer to how web front ends should be built.
- [Rust in Edge Computing: Enhancing Performance and Security](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) by Venukumar Chirlawar (Amazon), on Rust's safety and concurrency for performance-sensitive work.

[Watch the talk on YouTube](https://youtu.be/YW1ea33FPMA).

## Watch the talk

[Building Adaptive Web Components with Rust: Responsive Design for Multi-Device Environments](https://www.conf42.com/Rustlang_2024_Nitish_Mehrotra_web_adaptive_components_design) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
