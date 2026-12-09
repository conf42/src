# Conf42 JavaScript 2024: heap limits, local variables and AI in the browser

Conf42 Blog, 2024-11-01. https://www.conf42.com/blog/js2024/javascript-2024-roundup-node-performance-browser-ai

In short: The Conf42 JavaScript 2024 roundup - 36 talks on Node.js performance and security, AI in the browser, TypeScript, React, tooling and JavaScript in industry.

[Conf42 JavaScript 2024](https://www.conf42.com/js2024) went out on October 31 with 36 talks, and the best of them were about what happens to JavaScript after it ships: heaps that hit their limit, stack traces that don't say enough, event loops that a single bad regex can stall. Around that production core, the day covered AI running inside the browser, TypeScript's type system doing more work than it gets credit for, and a lot of React.

Speakers came from Sentry, Mattermost, Intel, Black Duck, Esri, ING, Walmart Global Tech, Bit.dev, Gatling, DragonflyDB, Block and a long list of smaller teams.

## What does Node.js look like under load?

[Gabriel Schulhof](https://www.conf42.com/JavaScript_2024_Gabriel_Schulhof_25_travails_memory_inmemory) of Intel told the most satisfying debugging story of the day. The Node.js process behind the Auction.com graph service, the GraphQL layer that handles about 85% of client requests, kept reaching its heap limit of roughly two gigabytes. The talk follows heap profile diffs, flame graphs and async_hooks until the subscription resolvers behave.

[Abhijeet Prasad](https://www.conf42.com/JavaScript_2024_Abhijeet_Prasad_1_superchargedproduction_stacktraces_localvariables) of Sentry showed how the Sentry SDKs use the Node.js inspector API to attach local variables to production stack traces, so an error report looks more like a paused debugger. [Muhammad Yasir Rafique](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) of Find My Facility covered the full memory-leak toolkit, from Chrome DevTools to the inspect flag and profilers. [Mohammed Zubair Ahmed](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers) of Mattermost walked through measuring and improving a React, Redux and WebSocket web app for 100,000 active users.

## How do you knock a Node.js app over?

[Allon Mureinik](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention) of Black Duck answered with the event loop. Node.js is single-threaded, so the denial of service you should worry about is often not a flood of requests but one request that keeps the loop busy. His talk catalogues the common mistakes that make that possible and the habits that prevent it. He also gets the obligatory MS-DOS joke out of the way early.

Security came up in a few other places too: [Manpreet Singh Sachdeva](https://www.conf42.com/JavaScript_2024_Manpreet_Singh_Sachdeva_37_kubernetes_bestpractices_security) of Walmart Global Tech on Kubernetes security for JavaScript applications, [Ammar Khan](https://www.conf42.com/JavaScript_2024_Ammar_Khan_zero_trust_security) of Auxin on zero trust for containers, and [Rizel Scarlett](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security) of TBD (Block) on verifiable credentials as JSON Web Tokens, the technology behind mobile driver's licences. [Fabien Vauchelles](https://www.conf42.com/JavaScript_2024_Fabien_Vauchelles_23_livecoding_antiban_webscraping), creator of Scrapoxy, live-coded anti-ban web scraping techniques.

## Can the browser run the model?

Two talks said yes. [Danielle Maxwell](https://www.conf42.com/JavaScript_2024_Danielle_Maxwell_19_ai_browser) of Rotational Labs showed Transformers.js and TensorFlow.js running machine learning in the browser, so JavaScript developers don't have to switch to Python. [Mohamad Shiralizadeh](https://www.conf42.com/JavaScript_2024_Mohamad_Shiralizadeh_40_aibrowsers_builtin_future) of ING explored the built-in AI APIs arriving in browsers, with live demos and live coding.

AI also showed up on the developer side. [Sharon Barr](https://www.conf42.com/JavaScript_2024_Sharon_Barr_63_genaidevtools_unittesting_automation) of Early let GenAI tools write the unit tests, and [Prakash Ojha](https://www.conf42.com/JavaScript_2024_Prakash_Ojha_49_aicodereview_automation) of BNY covered AI-assisted code review and quality assurance.

## Types, hooks and the front end

TypeScript had two strong talks. [Kacper Szewczyk](https://www.conf42.com/JavaScript_2024_Kacper_Szewczyk_31_typescript_developerexperience_improvement) of RST Software Master asked how much you can trust static type analysis on greenfield and legacy projects alike, and [Joe Zhou](https://www.conf42.com/JavaScript_2024_Joe_Zhou_76_typesafety_fullstack) of DragonflyDB achieved end-to-end type safety across client and backend without GraphQL or Swagger.

React got the most sessions. [Daniel Espino Garcia](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development) of Mattermost explained how hooks work on the inside, [Raihan Nismara](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend) of Telkom Indonesia covered accessibility essentials, [Courtney Yatteau](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend) of Esri added scoring, badges and challenges with gamification, and [Alok Kumar](https://www.conf42.com/JavaScript_2024_Alok_Kumar_5_3dwebsite_r3f_webdevelopment) of UtkalLabs built 3D scenes with React Three Fiber. [Aleksandr Guzenko](https://www.conf42.com/JavaScript_2024_Aleksandr_Guzenko_3_architecturaldebt_featuresliceddesign_cleancode) of IT_ONE made the case for Feature-Sliced Design as a guard against architectural debt, [Abhinav Chunchu](https://www.conf42.com/JavaScript_2024_Abhinav_Chunchu_2_adaptiveinterfaces_datadrivenux) of Lowes covered adaptive user interfaces, and [Francisca Beatriz Medina Concha](https://www.conf42.com/JavaScript_2024_Francisca_Beatriz_Medina_Concha_24_algorithmicart_creativity) of LATAM Airlines made algorithmic art with p5.js.

## Tools that change the build and the test

[Konstantinos Leimonis](https://www.conf42.com/JavaScript_2024_Konstantinos_Leimonis_34_rspack_bundling_webdevelopment) of Bit.dev explained Rspack, the Rust-based bundler, and its architecture. [Iniubong Obonguko](https://www.conf42.com/JavaScript_2024_Iniubong_Obonguko_27_serversidejavascript_nitrojs_supercharging) introduced Nitro for server-side JavaScript that deploys anywhere. [Gil Zilberfeld](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) of TestinGil fit Playwright into an hour, [Samir Akarioh](https://www.conf42.com/JavaScript_2024_Samir_Akarioh_61_loadtesting_optimization_gatling) of Gatling went past web performance into load testing, and [Jubin Thomas](https://www.conf42.com/JavaScript_2024_Jubin_Thomas_30_scalablebackend_microservices_ecommerce) of Signet Jewelers built an e-commerce backend from Node.js, Express, MongoDB and AMQP microservices.

## JavaScript in other industries

A strand of talks applied JavaScript and AI to specific sectors: dialysis care from [Ram Meka](https://www.conf42.com/JavaScript_2024_Ram_Meka_54_ai_healthcareinnovation), healthcare IT from [VijayaAshwin Jagadeesan](https://www.conf42.com/JavaScript_2024_VijayaAshwin_Jagadeesan_72_healthcareit_emergingtechnologies), life and annuities claims from [Praveen Kumar](https://www.conf42.com/JavaScript_2024_Praveen_Kumar_50_ai_claimsprocessing) of AllianzLife, utility operations from [Rajesh Kolli](https://www.conf42.com/JavaScript_2024_Rajesh_Kolli_53_ai_utilityoperations) of ykunt inc, retail promotions from [Anandakumar Kumaravelu](https://www.conf42.com/JavaScript_2024_Anandakumar_Kumaravelu_6_aipersonalization_customerretention) of Sada Systems, self-service kiosks from [Sai Krishna Paladugu](https://www.conf42.com/JavaScript_2024_Sai_Krishna_Paladugu_59_selfservicekiosks_ios) of FedEx, SAP HR self-service with SAPUI5 from [Lakshmi Gogula](https://www.conf42.com/JavaScript_2024_Lakshmi_Gogula_ess_sap_hr_sapui5), and AEM content work from [Bhanu Gogula](https://www.conf42.com/JavaScript_2024_Bhanu_Gogula_aem_performance_single_page_app). [Crystal Yang](https://www.conf42.com/JavaScript_2024_Crystal_Yang_16_socialimpact_programming) of Audemy closed the theme with JavaScript for social impact.

## Thanks to the partners

[StarterAI](https://www.starterai.dev/) joined as newsletter partner and [HockeyStick](https://www.hockeystick.show/) as podcast partner, with media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [CodeCrafters](https://codecrafters.io/?r=2qF) and [No Fluff Jobs](https://nofluffjobs.com/).

Every talk is on the [Conf42 JavaScript 2024 page](https://www.conf42.com/js2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrDgexCF_ygfCwh9KuWgldj2). The series returned a year later as [Conf42 JavaScript 2025](https://www.conf42.com/js2025).
