# A front end developer's cloud wish list, answered by git push

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/azure-static-web-apps-frontend-wishlist

In short: Maxim Salnikov (Microsoft) at Conf42 JavaScript 2021 on shipping a front end app with Azure Static Web Apps, from first push to global hosting and local emulation

Front end developers want their app online, fast, everywhere and on HTTPS, and most of them would rather not become DevOps engineers to get there. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Maxim Salnikov, Developer Engagement Lead at Microsoft in Norway, framed that as a wish list and walked through how Azure Static Web Apps covers it, using a tool he built for his other life as a hobby DJ and music producer.

It's a Microsoft speaker showing a Microsoft service, and he says he helped shape it with feedback and some of the architecture. Read it as a short, practical product walkthrough.

## The app behind the demo

Salnikov needed a BPM counter for live audio, to know roughly how fast the music he was producing on the fly was before mixing it with an existing track. He couldn't find one, so he wrote BPM Techno: pure web technology, no back end for the core feature. It captures the audio stream in the browser, applies filters and calculates peaks. It's a progressive web app, installable and offline-capable, because all the analysis happens on the device.

Then the usual question: it works on localhost 3000, so how does he share it with every DJ on the planet, and add a few features (thumbs up or down on a detection, user accounts with stats), while staying a front end developer?

## What does a front end developer want from a cloud?

His list, which he argues applies equally to a solo developer and an enterprise team:

- **Hosting**: fast, reliable, geo-distributed, ready for single-page apps and server-side rendering, custom domains, a free SSL certificate.
- **Deployment**: fully automated, with staging environments, and no DevOps skills required.
- **Feature helpers**: serverless API endpoints, authentication through providers such as GitHub or Twitter rather than a hand-built login and password reset flow, role-based access, and tools to mimic all that on a laptop, ideally offline.
- **A generous free tier**: a hobby project gets evenings, not dollars. His only spend so far was the domain.

## How do you get from repo to global hosting?

Setup starts from the VS Code extension (open the project, press plus, create static web app) or the Azure portal. Either way you point it at the code repository, confirm where the front end code lives (handy in a monorepo) and where the build artifacts land (the build folder for a Create React App project), and wait. The app comes up on a generated test hostname, distributed over multiple data centres, and you can attach a custom domain afterwards.

Deploying a fix is one step: push to the branch you chose. "And you know folks, there is no step number two, this is only thing you need to do," Maxim Salnikov said at Conf42 JavaScript 2021. Under the hood, a GitHub Actions workflow file appears in your repo when you connect the resource. It installs npm modules, runs the build (npm run build by default, or your own command) and copies the artifacts out. You don't have to read it on day one, but you can tune it. Azure Repos and Azure Pipelines can run the same flow if your code doesn't live on GitHub.

## Can you run it all locally?

That's the job of the Static Web Apps CLI, which he strongly recommends installing globally. It gives you a `swa` command that serves the app, emulates authentication and authorization, and serves or proxies API requests. For a Create React App project it's one line: `swa start` pointed at the dev server on localhost 3000, the npm start command, and an `./api` folder for the functions.

## The demo

The live app listens to the microphone through the browser with a spectrum analyser running. Talking produces nonsense BPM, clapping produces visible peaks, and his own sample track settles at 120 BPM after a moment, which is what he produced it at. The thumbs-up button calls an API endpoint that's part of the same app. The code is a classic React application plus a service worker for offline use; to make it work on Static Web Apps he only had to supply the build command.

His demo repository, which he describes as an end-to-end journey through staging environments, authentication and API functions, is open source, alongside Microsoft Learn paths and the service docs.

## Who should watch

Front end developers with a side project that deserves a real URL, and teams evaluating static hosting with built-in APIs and auth. If you already deploy to a static host from CI, the local CLI and provider-based auth are the parts worth your time.

Related Conf42 talks:

- Michael Solati on [progressive web apps](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app) at Conf42 JavaScript 2020.
- Bojan Vrhovnik on [Azure serverless and Container Apps](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps) at Conf42 Cloud Native 2023.
- Francesco Leardini on [browser web APIs](https://www.conf42.com/JavaScript_2021_Francesco_Leardini_browser_web_APIs), also at Conf42 JavaScript 2021.

[Watch Maxim Salnikov's talk](https://www.conf42.com/JavaScript_2021_Maxim_Salnikov_Azure_cloud_web_frontend)

[Watch the talk on YouTube](https://youtu.be/fMAINcpXlIQ).

## Watch the talk

[Azure cloud for the web frontend developers](https://www.conf42.com/JavaScript_2021_Maxim_Salnikov_Azure_cloud_web_frontend) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
