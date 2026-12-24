# Moving AEM to a single page app fixes speed and breaks SEO

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/aem-single-page-apps-seo-caching

In short: Bhanu Gogula at Conf42 JavaScript 2024 on single page apps in Adobe Experience Manager, and fixing the SEO, caching and authoring gaps they open

A single page app makes an Adobe Experience Manager (AEM) site faster and creates a fresh set of problems on the way. At Conf42 JavaScript 2024, full stack web engineer Bhanu Gogula walked through what changes when an AEM site moves from classic multi-page rendering to an SPA built on React or Vue.js, and how to deal with the SEO, debugging, caching and authoring issues that follow.

It is an introductory talk: most of it explains the SPA model itself, then the AEM-specific part covers integration, the issues that remain after the switch, and the fixes. There is no code on screen.

## What actually changes when you switch to an SPA?

Where the rendering happens. In a multi-page application every click sends a request and the server answers with a complete HTML page, header and footer included, every time. In an SPA the browser downloads one HTML page plus the JavaScript once, and after that only data travels, through Ajax or `fetch`, while the framework updates the parts of the page that changed.

"The core difference lies in the shift of logic and rendering from the server to client," Bhanu Gogula said at Conf42 JavaScript 2024. His examples are the familiar ones: Gmail swapping the message pane while the sidebar stays put, Google Maps redrawing tiles, Facebook likes that land without a reload. Less HTML from the server means less server load and lower bandwidth, and form state survives navigation.

## How does AEM support an SPA?

Through client-side rendering with React, Angular or Vue.js, while keeping the parts content authors depend on: editable templates and in-context editing, so an author can add a section or an image in a React-based page and see it update live, without touching code. That last part is what makes AEM SPAs viable at all, and it is also where the trouble starts.

## Which problems survive the move?

The list of issues after the switch is the most useful part of the talk:

- **SEO.** Content rendered in the browser is harder for search engines to index.
- **Debugging.** JavaScript-heavy pages are harder to troubleshoot than server-rendered ones, especially bugs in dynamic data loading.
- **Caching.** Whole-page caching no longer applies when the data arrives piecemeal.
- **Compatibility.** Some older AEM components don't work smoothly inside an SPA.
- **Authoring.** Visual and in-context editing were hard to provide early on for client-rendered pages.

## How do you fix them?

For SEO: server-side rendering, or dynamic rendering that serves pre-rendered pages to crawlers and the SPA to people. For debugging: source maps, plus error tracking tools such as Sentry or LogRocket in production. For caching: service workers and caching of frequently requested API data. For compatibility: custom components built for the SPA, or a hybrid of SPA and multi-page where that fits better. For authoring: the AEM SPA Editor, which works only if it is configured properly, so front-end developers and the AEM implementation team have to work closely on it.

He closes with a case study of a large, unnamed e-commerce site whose page loads of up to three seconds dropped to one second after the move to an SPA, with 20% fewer server requests.

## Who should watch?

Teams running AEM who are weighing an SPA, and developers new to the SPA versus multi-page trade-off who want it explained plainly. If you already ship React on AEM, the fixes list is a quick checklist rather than new material.

## Related Conf42 talks

- Bhanu Gogula on [migrating Salesforce data to AEM](https://www.conf42.com/Incident_Management_2024_Bhanu_Gogula_11_data_salesforce_aem) at Conf42 Incident Management 2024.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.
- Juan Felipe Gomez on [CMS and Jamstack](https://www.conf42.com/JavaScript_2023_Juan_Felipe_Gomez_cms_jamstack_innovation_web_dev) at Conf42 JavaScript 2023.

[Watch Bhanu Gogula's talk](https://www.conf42.com/JavaScript_2024_Bhanu_Gogula_aem_performance_single_page_app)

[Watch the talk on YouTube](https://youtu.be/SfjRY-Vtc-s).

## Watch the talk

[Optimizing AEM Performance and User Experience with Single Page Applications in JavaScript](https://www.conf42.com/JavaScript_2024_Bhanu_Gogula_aem_performance_single_page_app) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
