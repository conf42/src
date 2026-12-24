# Conf42 JavaScript 2020: the browser can take it, the main thread can't

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/conf42-javascript-2020-roundup

In short: Conf42 JavaScript 2020 roundup - ML and WebAssembly in the browser, off-main-thread work, offline PWAs, UI tooling, MongoDB and maps for responders

Conf42 JavaScript 2020 ran online on September 30, 2020, with 16 talks. The day kept proving the same point from different angles: the browser is now a serious runtime, good enough for neural networks, C++ and offline apps, as long as you stop piling everything onto the main thread. Around that ran a second thread about fundamentals: HTML before frameworks, schema design before queries, and a validation library modelled on unit tests.

Every talk is on the [Conf42 JavaScript 2020 event page](https://www.conf42.com/js2020) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrBSQCZHZs96sW3N5MsEH_Y8).

## Heavy lifting in the browser

[Kevin Scott](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution) showed UpscalerJS, built on TensorFlow.js, upscaling images 2x, 3x or 4x on the user's machine. His strongest argument for the front end was bandwidth: send the small image and let the client enhance it. He also flagged the honest caveats, including warm-ups, because the first invocation of a model is much slower than the ones after it. [Milecia McGregor](https://www.conf42.com/JavaScript_2020_Milecia_McGregor_vr_brainjs) of Conducto built a VR app with the A-Frame library and added Brain.js so the scene could react to how users behave in it.

[Alejandro Mercado](https://www.conf42.com/JavaScript_2020_Alejandro_Mercado_back_to_the_future_c) of KMMX went back to his student-days C++ and ran it in an Angular app through WebAssembly, with Emscripten's helper methods doing the bridging. [Victor Lebrun](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) of Theodo live-coded Mosaics, a side project that turns a Mapbox map into a colour mosaic by walking every pixel of the canvas. On a full HD screen that took more than two seconds per render, which is where the second half of his session, web workers, came in.

## Let the main thread breathe

That was the whole subject of [Majid Hajian](https://www.conf42.com/JavaScript_2020_Majid_Hajian_main_thread)'s talk. At 60 frames per second your budget per frame is about 16.6 milliseconds, and it shrinks as screens deliver more frames. He compared three ways to move work off the main thread: web workers with post messaging, WebAssembly compiled from AssemblyScript, and the newer worklets. His point about WebAssembly was not that it is always faster, but that running it in another thread keeps the app usable.

## Offline is a feature you can ship

Two talks made the case for progressive web apps. [Michael Solati](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app) of Google covered what makes a PWA installable, from the web app manifest to theme colours and splash screens, and how to audit it with Lighthouse. [Francesco Leardini](https://www.conf42.com/JavaScript_2020_Francesco_Leardini_offline_web_apps) of Trivadis turned an Angular project into a PWA with Workbox caching strategies and showed it serving data with the network switched off, with Cloud Firestore handling offline storage.

## Building the UI, and checking it

[Ahmed Bankole](https://www.conf42.com/JavaScript_2020_Ahmed_Bankole_ui_applications_vue) of Ambiantic AI walked through Vue.js, component libraries such as Vuetify, and lazy loading routes, along with the common mistake of putting whole pages into components. [Yang Zhang](https://www.conf42.com/JavaScript_2020_Yang_Zhang_react_frontend) of Plasmic demoed a visual builder for React that produces production components, with variants modelling states such as completed, edited or high priority. [Alush Evyatar](https://www.conf42.com/JavaScript_2020_Alush_Evyatar_form_validations_vest) of Facebook presented Vest, which writes form validations in the style of a unit-test suite, kept apart from feature code, with warnings that don't fail the form and async checks such as a username already taken. [Renaldi Gondosubroto](https://www.conf42.com/JavaScript_2020_Renaldi_Gondosubroto_custom_graphics_library) of Gres Studio built a custom graphics library from scratch to chart his own sensor data.

[Colby Fayock](https://www.conf42.com/JavaScript_2020_Colby_Fayock_building_fundamentals) of Element 84 told the story of two career-switchers in a coding interview: the one who reached for React struggled, the one who started with plain HTML got much further. Learn HTML and CSS first, and the framework gets easier.

## Data, from schemas to litter boxes

Joe Karlsson of MongoDB gave three talks. [From SQL to NoSQL](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_sql_nosql) introduced documents and flexible schemas, including multi-document ACID transactions. [MongoDB Schema Design](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design) asked how you use the data rather than what data you have, and covered embedding versus referencing, with the 16 megabyte document limit as the signal to start referencing. And in the [Internet of Toilets](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_internet_of_toilets_iot_kitty_litter_box) he built a smart litter box on a Raspberry Pi with Node.js. His case for JavaScript on hardware started with a statistic: "did you know that actually 58% of IoT developers self identify as node JS developers?" Joe Karlsson said at Conf42 JavaScript 2020.

## Maps that save lives

Colby Fayock closed the loop with [Building Maps with Impact on React and the JAMstack](https://www.conf42.com/JavaScript_2020_Colby_Fayock_maps_impact_react_jamstack). A web map is a cake: the base map, overlays as icing and data sprinkled on top, which might be active fires or evacuation zones. Element 84 builds that kind of tool for first responders, including one that can upload data straight to an AWS Snowball Edge, a cloud in a box for places without a network.

## Sponsors and what came next

Thanks to silver sponsors [Element 84](https://www.element84.com), [Google](https://sre.google), [KMMX](https://kmmx.mx), [Plasmic](https://www.plasmic.app), [Theodo](https://www.theodo.co.uk) and [Trivadis](https://www.trivadis.com/en/index.html).

Conf42 picked up again in 2021 with [Conf42 Chaos Engineering 2021](https://www.conf42.com/ce2021), and JavaScript got its own event again in the years after.
