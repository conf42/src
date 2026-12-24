# Approve travel requests without leaving Slack, built with Bolt.js

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/slack-apps-with-boltjs-ready-to-fly

In short: Alba Rivas (Salesforce) at Conf42 JavaScript 2022 on building Slack apps with Bolt.js - Events API in, Web API out, Block Kit UIs in between.

Every approval flow that makes people open another tab is a small productivity tax. At Conf42 JavaScript 2022, Alba Rivas, Principal Developer Advocate at Salesforce, shows how to cut it by building a Slack app with Bolt.js, Slack's official framework. Her demo app, Ready to Fly, lets employees create travel requests and managers approve or reject them without leaving Slack, with Salesforce as the backend. The pattern underneath is simple enough to learn in one sitting: listen to the Events API, do your business logic, answer through the Web API with a Block Kit UI.

Context for the Salesforce angle: Salesforce had acquired Slack the year before, and the talk opens with the company's forward-looking statement slide. The backend is Salesforce because that's her day job, but she is clear you can swap in Postgres or any database you like.

## What does the demo do?

Ready to Fly lives in the app's Home tab. After a one-time authorisation that maps the Slack user to a Salesforce user (specific to her backend, skippable with yours), the first tab lists your own travel requests: origin, destination, start and end dates. A second tab shows requests to review from the people you manage, with approve and reject buttons. Creating a request opens a form with dates, estimated cost and an approver list populated from Salesforce. And it works the other way round: approve a request in Salesforce and the requester gets a Slack notification.

## How does a Slack app actually work?

Two APIs, one in each direction:

- **Events API**, subscription-based. You choose which events Slack publishes to your app, such as `message`, `reaction_added` or `user_join`. Each arrives as JSON with everything about the interaction.
- **Web API**, for acting on Slack: `chat.postMessage`, `reactions.add`, or queries like `users.info`.

Your client app sits between them. Bolt.js, available for JavaScript, Python and Java, wraps both APIs behind a listener pattern and is maintained by Slack's developer relations team, so new platform features land there first. As Alba Rivas said at Conf42 JavaScript 2022, "it abstracts you from the implementation details of those APIs." Ready to Fly is a Node.js app running on Heroku.

## Block Kit, and the tool that writes it for you

Plain-text replies are possible, but richer surfaces - modals, messages, the App Home tab - are built with Block Kit, a JSON description of UI blocks. Nobody wants to memorise block syntax, so she leans on Block Kit Builder (app.slack.com/block-kit-builder): drag elements in, copy the generated JSON out. For Node.js there's also Slack Block Builder, a community open-source library with a SwiftUI-like syntax that produces the same JSON more robustly than hand-written literals.

## Reading the code

The repository (github.com/trailheadapps/ready-to-fly) has a force-app folder for the Salesforce side and the Node.js app in its own folder. The `app.js` entry point imports from the Bolt module, initialises the app, registers listeners and calls `start` on a port. Strip out the Salesforce integration and it's only a few lines.

The rest follows a folder structure recommended by Slack's developer relations team: a listeners folder with one handler per user interaction, and a user-interface folder with the Block Kit surfaces. Her walkthrough of the `app_home_opened` listener shows the full loop in one place: the event fires when a user opens the Home tab, the handler authorises with Salesforce, queries that user's travel requests, builds the Block Kit view, converts it to JSON and publishes it through the Web API - refreshing the screen only for the user who triggered the event.

## Where to go next

The README has setup instructions to clone and run it yourself. For more examples there's github.com/slack-samples. She also points to Slack's next-generation development platform, built in collaboration with Deno and in beta at the time, plus a Code Live series, a blog post series and a Trailhead project on the same app.

## Who should watch

JavaScript developers asked to build an internal Slack integration, and anyone who wants a quick mental model of Slack's two APIs. The code is Node.js, but the Events-in, Web-API-out pattern carries over to Bolt for Python and Java.

## Related Conf42 talks

- Alba Rivas on [elastic compute with Salesforce Functions](https://www.conf42.com/Cloud_Native_2022_Alba_Rivas_elastic_compute_salesforce_functions) at Conf42 Cloud Native 2022.
- Spiros Economakis on [building a self-serve platform with ChatOps](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_) at Conf42 Platform Engineering 2023.
- Doug Sillars on [pairing with a chatbot to build DevOps automations](https://www.conf42.com/Cloud_Native_2023_Doug_Sillars_pairing_chatbot_building_devops_automations) at Conf42 Cloud Native 2023.

[Watch Alba Rivas's talk](https://www.conf42.com/JavaScript_2022_Alba_Rivas_slack_applications_boltjs)

[Watch the talk on YouTube](https://youtu.be/pEPhcoyV474).

## Watch the talk

[Building Slack Applications with Bolt.js](https://www.conf42.com/JavaScript_2022_Alba_Rivas_slack_applications_boltjs) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
