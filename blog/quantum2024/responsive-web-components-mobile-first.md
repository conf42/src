# Responsive components start on the smallest screen

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/responsive-web-components-mobile-first

In short: Nitish Mehrotra (Meta) at Conf42 Quantum Computing 2024 on adaptive web components built mobile first, with SSR, accessibility and design systems

A web component that only looks right on your monitor is half finished. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Nitish_Mehrotra_quantum_systems_future), Nitish Mehrotra, a software engineer at Meta, makes the case for building adaptive user experiences from the smallest viewport up, with responsive layout, performance, accessibility and server-rendered delivery treated as one discipline rather than four.

Expectations first: the title says quantum computing, but the talk is entirely about responsive web design, from Flexbox to progressive web apps. Come for frontend craft and you'll be well served; come for qubits and you won't.

## Why does responsiveness still matter?

Because the devices keep multiplying: phones, tablets, desktops, smart TVs, embedded screens. Early web teams built a separate site per device, which stopped scaling as device types grew; responsive design replaced that with one codebase that adapts. Mehrotra's point is that this isn't about shrinking images or fonts, it's about rethinking how content is delivered and used in each context.

He cites the figures that make the business case. Mobile accounted for 67% of global online traffic by 2021. "Nearly 60% of developer teams now prioritize responsive design to boost revenue and retention," Nitish Mehrotra said at Conf42 Quantum Computing 2024.

## What are the building blocks?

The fundamentals, explained cleanly:

- **Visual hierarchy and information density.** Larger headline type, contrast and white space steer the eye to what matters.
- **Layout APIs.** Flexbox and CSS Grid for flexible layouts, fluid grids in relative units instead of fixed pixels.
- **Media queries.** One stylesheet that adapts by width, height, orientation and resolution, instead of one per device.
- **Mobile first.** Design for the smallest screen and touch first, then progressively enhance. It forces you to decide what's essential, which helps users on slow connections most.

## How do performance and accessibility fit in?

As requirements, not polish. He cites case studies where responsive modules loaded 37% faster than non-responsive versions. The techniques are the familiar list: image optimisation, WebP, lazy loading, minified CSS and JavaScript, fewer HTTP requests, code splitting, and regular audits with Lighthouse or WebPageTest.

Accessibility gets the same treatment: semantic HTML for screen readers, sufficient colour contrast, ARIA attributes for dynamic content, keyboard navigation for every button and link, and WCAG as the benchmark.

## Where does architecture come in?

Responsive at scale needs a shift from client-side scripting to universal delivery. Server-side rendering builds HTML per request for faster loads and better SEO; static site generation builds it once and serves it from a CDN. Both reduce reliance on client-side JavaScript, often the real bottleneck. Frameworks such as React, Vue and Angular, with meta-frameworks like Next.js, let the same components render on the server or at build time.

Then the process layer: user research (interviews, surveys, usability testing) plus analytics tools such as Google Analytics, Hotjar and Crazy Egg to find where people drop out, a design system like Google's Material Design or IBM's Carbon for consistency, and cross-browser testing with tools like BrowserStack. Progressive web apps round it off with offline access and push notifications.

The talk illustrates each section with an unnamed case study: a mobile-first e-commerce redesign with 20% more mobile conversions, a news site whose SSR switch brought 25% more organic traffic, a travel site with 40% more completed bookings, a financial services design system that cut development time by 30%, and a retailer's PWA with 50% better retention. None of the companies are named, so treat the numbers as illustrations.

## Who should watch

Frontend engineers and designers who want a well-organised refresher, or a checklist to hand to a team new to responsive work. Seasoned frontend folks will recognise every item.

## Related Conf42 talks

- Michael Solati on [building (progressive) web apps](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app).
- Raihan Nismara on [React accessibility essentials](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend).
- Sonali Priya on [scalable design systems for analytics platforms](https://www.conf42.com/Golang_2026_Sonali_Priya_scalable_design_systems).

[Watch the talk on YouTube](https://youtu.be/0F-Y2qsz6z8).

## Watch the talk

[Quantum Computing: Building Responsive and Adaptive Systems for the Future](https://www.conf42.com/Quantum_Computing_2024_Nitish_Mehrotra_quantum_systems_future) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
