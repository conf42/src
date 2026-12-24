# Your Vue pages don't belong in components, and other UI habits

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/vue-pages-views-lazy-routes

In short: Ahmed Bankole (Ambiantic AI) at Conf42 JavaScript 2020 on Vue UI libraries, a views and shared folder layout, and lazy loading routes and images

Every Vue codebase that has lived past its first birthday has a `components` folder holding a login page, a navbar and forty buttons in no particular order. At Conf42 JavaScript 2020, [Ahmed Bankole](https://www.conf42.com/JavaScript_2020_Ahmed_Bankole_ui_applications_vue), Software Engineer at Ambiantic AI in Lagos, gave a beginner-friendly tour of building UIs with Vue.js: why he picks it, which UI libraries save you from writing CSS, how to lay out the folders so the app stays navigable, and how lazy loading keeps a good UI from being ruined by a slow one.

He says up front that it is a talk session, not a hands-on workshop, pitched at people new to Vue or still finding their way with it.

## Why Vue, according to Ahmed

He is careful not to turn it into a framework war. His case for Vue is practical: reactive data binding that moves data to the DOM without hand-written glue, composable components you reuse across the app, an API that's easy to learn, and a small footprint. He cites the standalone Vue file as under 16 KB, so you can drop it in from a CDN or a local file without hauling in megabytes of framework. The Vue CLI gives you a minimal project structure, and single-file `.vue` components let you write plain HTML plus a script block instead of JSX.

He also shows a runtime-speed chart with Vue ahead of Angular and React, and is honest about where it came from: his own observation and testing, not a published benchmark. Treat it as one engineer's experience rather than a number to quote in your next architecture review.

## Which UI libraries does he reach for?

A long list, all of which plug into a Vue project without changing its structure. Vuetify for Material-style components with layout and flex handled for you. Vuesax for components designed by UI specialists. Quasar, which is a component library and a whole framework built on Vue. Element UI, Vue Material, Buefy, iView, Mint UI, and BootstrapVue for people who want Bootstrap 3 or 4 without a CDN include. The point is that you rarely need to hand-roll buttons and grids.

## Where do pages go?

This is the most useful part of the talk. The Vue CLI scaffold gives you `components` and `assets`, and developers pile their pages into `components`.

"The mistake most people make is actually putting your pages into the components," Ahmed Bankole said at Conf42 JavaScript 2020. His fix: add a `views` folder for pages (home, contact, login) and keep `components` for pieces. Inside `components`, add a `shared` folder for everything used across the app: navbar, footer, sidebar, icons, captcha, common buttons. Dashboard-only or client-area-only components live elsewhere. Two or three years later, when you come back to the app, you know where to look instead of scrolling a flat list.

## Lazy loading is UX, not just performance

He frames lazy loading as part of UI work because nobody admires a design that hasn't loaded. He also admits the term scares people: "I found out that lazy loading is one of the things that caused imposter syndrome among frontend developers," he said.

Two techniques. First, native HTML lazy loading with `loading=lazy` on images and iframes: his example shows an eager page pulling down 3 MB up front against 0 MB for the lazy version until the content scrolls into view. Second, lazy-loaded routes in Vue Router: a small `lazyLoad(view)` helper that returns a dynamic `import()` of the page, so visiting the home route loads only the home component instead of bundling home, contact and everything else into one file. For apps heavy on images or views, that's the difference between loading bit by bit and loading everything at once.

## Who should watch

Developers starting with Vue who want sensible defaults for structure and a map of the UI library options. If you already split routes with dynamic imports and keep a `views` folder, you can skip it; if your `components` folder scrolls, watch the middle section.

## Related Conf42 talks

- Joshua Arvin Lat on [state management in React, Angular and Vue.js](https://www.conf42.com/JavaScript_2021_Joshua_Arvin_Lat_State_Management_React__Angular_Vuejs).
- Abdelrahman Awad on [form validation in Vue.js with VeeValidate v4](https://www.conf42.com/JavaScript_2021_Abdelrahman_Awad_Vuejs_form_validation_veevalidate_v4).
- Rishi Raj Jain on [incremental static regeneration with Nuxt.js](https://www.conf42.com/JavaScript_2021_Rishi_Raj_Jain_Incremental_Static_Regeneration_ISG_and_ISR_Layer0_Nuxtjs).

[Watch Ahmed Bankole's talk](https://www.conf42.com/JavaScript_2020_Ahmed_Bankole_ui_applications_vue)

[Watch the talk on YouTube](https://youtu.be/M0OZgqtI51c).

## Watch the talk

[Building Awesome UI Applications With Vue](https://www.conf42.com/JavaScript_2020_Ahmed_Bankole_ui_applications_vue) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
