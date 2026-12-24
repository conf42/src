# One wrong character in a connection string, and why config needs a schema

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/configuration-as-code-with-a-schema

In short: Peleg Porat (Configu) at Conf42 JavaScript 2023 on configuration-as-code, with a schema file that validates and composes config values across environments

Infrastructure went as-code years ago; the environment variables your app reads at startup mostly didn't. At Conf42 JavaScript 2023, Peleg Porat, co-founder and CEO of Configu, makes the case for configuration-as-code and demos Configu, his company's open-source tool for it: a schema file that lives with your service code, validates every value, and exports per-environment config from wherever it is stored.

## Code is logic, config is behaviour

He starts from the Twelve-Factor App's config section: an app's config is everything likely to vary between deploys. Software is code (logic) plus configuration (behaviour), and the configuration includes environment variables, secrets, feature flags and other settings. Formats vary (`.env`, JSON, YAML and more), and he notes that Node.js added built-in `.env` file support in v20.6.0, a sign of how central the humble env file has become.

## What goes wrong today?

From conversations with developers and DevOps engineers at startups and large companies, Configu heard the same complaint: configuration is fragmented, stored as raw text across databases, files and third-party services. The results he lists are internal friction, governance gaps, distracted developers and data risk, and settings that are wrong or stale cause downtime.

His cautionary tale is short and painful. Peleg Porat said at Conf42 JavaScript 2023 that a company told him about a developer who "accidentally changed a single character in their database connection string." Connection strings look human-readable but are full of special characters, so a typo is hard to tell from a valid component. The app failed critically, and finding the cause took far too long.

## What does configuration-as-code give you?

His list of benefits is long: consistency and reproducibility across environments, history of who changed what and when, automated deployments, reviewable and auditable changes, fewer manual errors. Most of these come from one move, treating configuration declarations as code that is versioned, reviewed and validated like the rest of the repo.

## Four nouns: Config, ConfigStore, ConfigSet, ConfigSchema

Configu models it with four concepts:

- **Config**: a single value, made of a key, a value and the set it belongs to, such as a debug level of `error` in production.
- **ConfigStore**: wherever values are saved and read, from text files and databases to secret managers and other configuration tools.
- **ConfigSet**: the context, often an environment like development or production, but also a region or a customer, and sets can be nested so a child inherits from its parent.
- **ConfigSchema**: the configuration-as-code part, a `.cfgu` file in your service repo that declares each key with its type, default and metadata such as description and test restrictions.

## The demo: hello world, validated

The app is a JavaScript one-liner that prints a message from an environment variable; run it plainly and you get `undefined`. `configu init` with the get-started flag generates a schema with three keys. The greeting is a regex-checked type with a default of `hello`, the subject a free string defaulting to `world`, and the message a template built from the other two, which he suggests for composing connection strings and endpoints.

With a JSON file configured as the store, `upsert` writes `hey` and `conf42` into the development set. Validation happens on write: trying `blah` as a greeting fails the regex. He then upserts a production greeting and a subject for a customer set nested under production, so the customer inherits production's values and overrides one.

Running the app with defaults only prints the hello world message. Exporting the development set as `.env` produces a file you can pipe to disk. Exporting the production customer set prints a welcome for that customer: one schema, several environments, nothing copied by hand.

## Who should watch

Teams juggling `.env` files across environments and customers, and anyone who has lost an afternoon to a typo in a secret. It is a short vendor talk by the tool's co-founder; the concepts are useful even if you never install Configu.

## Related Conf42 talks

- Peleg Porat on [configurations as the weak link in the security chain](https://www.conf42.com/DevSecOps_2023_Peleg_Porat_configurations_weak_link_chain) at Conf42 DevSecOps 2023.
- Adarsh Shah on [going from infrastructure as code to environment as code](https://www.conf42.com/DevSecOps_2021_Adarsh_Shah_From_IaC_to_Environment_as_Code) at Conf42 DevSecOps 2021.
- Ismael Hommani and Joachim Rousseau on [cloud application configuration](https://www.conf42.com/Cloud_Native_2021_Ismael_Hommani_Joachim_Rousseau_cloud_application_configuration) at Conf42 Cloud Native 2021.

[Watch Peleg Porat's talk](https://www.conf42.com/JavaScript_2023_Peleg_Porat_everythingascode)

[Watch the talk on YouTube](https://youtu.be/E7penwmS5A8).

## Watch the talk

[Everything-as-Code: It's time to fix configurations](https://www.conf42.com/JavaScript_2023_Peleg_Porat_everythingascode) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
