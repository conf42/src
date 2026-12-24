# Inside MightyMeld, a visual React editor that writes to your code

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/mightymeld-studio-scribe-envoy-tour

In short: Opemipo Disu (Fermyon Technologies) at Conf42 Chaos Engineering 2024 on how MightyMeld's studio, scribe and envoy turn drag and drop into React code

Not every talk at a chaos engineering conference is about breaking things. Opemipo Disu, Developer Advocate at Fermyon Technologies, used his [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Opemipo_Disu_mightymeld_architecture_frontend) to explain how MightyMeld, a visual development tool for React applications, is put together: a studio you drag components around in, a scribe that writes the changes into your local code, and an envoy that connects the two through a plugin in your build.

It is a short architecture 101 rather than an in-depth tour or a live build. The value is in the mental model of the three parts, so you know which one is misbehaving when a visual edit does not show up in your code.

## What is MightyMeld for?

Opemipo describes it as a way to build React applications by dragging, dropping and editing components. "In this context you don't have to write code, it's what you build is what you get," Opemipo Disu said at Conf42 Chaos Engineering 2024. He pitches it at React developers and at people with little React experience, with one caveat: you still need to understand the framework you are working in, or you will make mistakes faster.

The prerequisites he gives are basic JavaScript, some React, and a CSS library you like. Chakra UI, Tailwind and Bulma all get a mention, and the point is that MightyMeld does not tie you to one.

He is also keen to correct one misreading: MightyMeld is not mainly a code generation tool. "If you want to use it as a code generation too, you can, but that's not the aim," he said. The aim is visual editing of a real code base.

## The three parts

**The studio** is the visual development environment and the only part you touch. It shows your running app in a browser view with its layout, lets you drag, drop and edit, and sends each change to the scribe. Edits go through requests to an LLM that updates the code.

**The scribe** is, in his words, the heart of the architecture. It is in charge of code generation and updates: when you edit a component in the studio, the scribe makes the change in your local code base. It also handles communication with the envoy and passes results back to the studio. Opemipo ranks it as the most important of the three.

**The envoy** is lightweight on purpose, because it carries a lot of responsibility. It provides the MightyMeld plugin and the browser API the studio relies on, and without it the application does not launch at all. The scribe talks to the envoy over HTTPS and sockets.

## The plugin does the plumbing

The MightyMeld plugin hangs off the envoy and goes into your existing tooling. The talk lists SWC, Remix, React and Next.js as places it fits. If the studio shows nothing, the plugin and envoy are where to look first: no plugin, no browser view, no running app.

## Who should watch

React developers who have seen visual builders before and want to know how this one keeps the code base the source of truth, or anyone sizing up MightyMeld for a team that mixes developers and designers. Chaos engineers can safely skip this one, or treat it as a palate cleanser between fault injection talks. It is a short session of concepts, with no failure modes in sight.

## Related Conf42 talks

- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.
- Raihan Nismara on [React accessibility](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend) at Conf42 JavaScript 2024.
- Daniel Espino Garcia on [React hooks](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development) at Conf42 JavaScript 2024.

[Watch the talk on YouTube](https://youtu.be/yoS71NGEgZU).

## Watch the talk

[MightyMeld Architecture 101: Crafting the Future of Frontend Development](https://www.conf42.com/Chaos_Engineering_2024_Opemipo_Disu_mightymeld_architecture_frontend) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
