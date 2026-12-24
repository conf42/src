# From a Figma card to a live React app with AWS Amplify Studio

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/figma-to-react-with-amplify-studio

In short: Arundeep Nagaraj (AWS) at Conf42 JavaScript 2023 on turning Figma designs into data-bound React components with AWS Amplify Studio

Pixel pushing is a real job description, just not one anyone wants. At Conf42 JavaScript 2023, Arundeep Nagaraj, Solutions Architect Manager at AWS who leads the developer experience team for AWS Amplify, shows how Amplify Studio turns a Figma component into a reusable React component, binds it to a GraphQL-backed data model and ships it in a Next.js app. The demo builds a cat reviews app end to end.

This is a vendor talk about AWS's own tooling, and it is honest about being one: the second half is a screen-by-screen build.

## Why does design-to-code keep breaking?

Nagaraj describes the handoff most teams know. Designer hands off to frontend, frontend waits on backend, changes bounce back and forth, some designs turn out to be impossible, and the process spirals. Developers spend months nudging UI until it looks pixel perfect, and the other side isn't happy either: according to AWS's own analysis, "about 50% of the designers are not satisfied with the implementation." His summary: "So designers are not happy and developers are frustrated."

Amplify Studio's answer is to make the Figma file the source of the component code.

## What is in the Amplify box?

He splits Amplify into five parts:

- **Amplify libraries**, use-case-centric client libraries for cloud-powered web and mobile apps.
- **Amplify Studio**, a visual environment for the app backend that also syncs Figma designs.
- **Amplify CLI**, the same capabilities as a command-line toolchain.
- **Amplify UI**, an open-source design system of themeable, responsive, accessible React components: connected ones like the authenticator (sign up, sign in) and primitives like buttons, text fields and cards.
- **Amplify Hosting**, managed CI/CD and hosting.

## The cat reviews build

The demo follows a clear sequence, and it is the reason to watch.

1. Create the app in the AWS console under Amplify; while the backend provisions, scaffold a Next.js app with create-next-app (the default had just moved to Next.js 14).
2. Install the Amplify packages, chiefly the Amplify UI React package, and define a Reviews data model in Studio: name, description, an image, and a rating stored as a float, because a cat can score 4.7. Save and deploy, and Studio creates the GraphQL API on AWS AppSync without you writing a schema by hand.
3. Open the prebuilt Amplify Figma template, take its review card, delete the price (cats are priceless), add a favourite button, round the corners, then paste the Figma file URL into Studio and sync. The card comes back looking exactly as edited.
4. Bind the card's fields to the data model (image, name, description, rating) in a point-and-click panel, and tweak the generated create form: the description becomes a text area, the rating a stepper field.
5. Run amplify pull to bring the generated components into the local project, render the create form, then a collection of review cards.
6. Subscribe to onCreateReviews, an AppSync subscription over WebSockets, so a new review shows up in the feed in real time.

His closing claim is that a workflow that would have taken hours, days or months comes down to potentially less than an hour. The demo supports that for a CRUD-shaped app built on Amplify's own templates; how it holds up for a heavily custom design system is a question the talk doesn't test.

## Who should watch

Frontend developers who want a full-stack app on AWS without hand-wiring AppSync, auth and hosting, and teams already designing in Figma who want to see the sync loop working. If you need full control of the generated component code or are not on AWS, watch it as a reference for the design-to-code idea rather than a recipe.

## Related Conf42 talks

- Roman Boiko on a [serverless backend for frontend on AWS](https://www.conf42.com/JavaScript_2022_Roman_Boiko_serverless_backend_frontend_aws) at Conf42 JavaScript 2022.
- Denis Artyuhovich on [infrastructure as code for JS apps on AWS with TypeScript](https://www.conf42.com/JavaScript_2021_Denis_Artyuhovich_IAC_AWS_TypeScript).
- Luca Mezzalira on [hexagonal architecture with serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless) at Conf42 JavaScript 2021.

[Watch Arundeep Nagaraj's talk](https://www.conf42.com/JavaScript_2023_Arundeep_Nagaraj_easy_mode_fullstack_figma_aws_amplify)

[Watch the talk on YouTube](https://youtu.be/a32OpMspmf8).

## Watch the talk

[Turn on easy mode for full-stack development with Figma and AWS Amplify](https://www.conf42.com/JavaScript_2023_Arundeep_Nagaraj_easy_mode_fullstack_figma_aws_amplify) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
