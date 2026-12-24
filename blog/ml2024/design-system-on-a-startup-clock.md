# Stop drawing home icons and ship the design system

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/design-system-on-a-startup-clock

In short: Elena Shabanova (PolyAI) at Conf42 Machine Learning 2024 on building a design system on a startup clock with prioritisation and AI Figma plugins

Startups need a design system most when they have the least time to build one. At Conf42 Machine Learning 2024, Elena Shabanova, Senior Product Designer at PolyAI with nine-plus years in product design and design system work at SberTech, Gett and SpatialChat, lays out how to build one under a dense roadmap: prioritise ruthlessly, buy what you can, and let Figma plugins and AI do the tedious parts.

Her framing is economic. "Using design system is all about saving time and money," Elena Shabanova said at Conf42 Machine Learning 2024, and she cites industry figures such as design systems reducing time on design tasks by 30-50% and allowing reuse of up to 70% of code.

## Why is it harder in a startup?

All teams face consistency, stakeholder alignment, communication gaps, technical constraints and adoption. Startups add speed, a dense roadmap, no assigned design system team, budget limits and prioritisation conflicts with the roadmap.

Her first escape hatch is the happy path: a brand-new product can just buy an existing design system. Marketplaces such as UI8 and Design Systems Repo offer everything from hundreds of components to tiny starter kits, usually with a Figma file and code.

## What do you build first?

Existing products can't take the happy path, so they need a strategy: a roadmap, a long-term vision, real users (designers, engineers, QA, marketing), metrics such as user satisfaction, and an adoption plan. Then prioritisation, with three options:

- **MoSCoW**: must, should, could, won't-have-right-now. Colour palette, grids, icons and fonts are must-haves; an early startup can park combo boxes and date pickers.
- **Atomic design**: start from sub-atomic pieces (colour, typography, spacing), then atoms (icons, buttons, labels, inputs), then molecules, organisms, templates and pages.
- **Roadmap-based**: build a component only when a planned feature needs it. Lots of work early, then a mostly complete system by mid-roadmap.

She usually mixes atomic and roadmap-based: colours first, then components feature by feature. The process mirrors feature work, discovery, design, development and release, with audits, user testing, documentation and an announcement so users know what changed.

## Let plugins do the boring parts

Colour palettes can take hours or weeks, so generate them: Color Scale Generator, Magic Color Palettes and an AI Color Palette Generator that builds styles from images or brand guidelines. Typography: Typography Style Guide Generator, Text Styles Generator and Typescales, some of which collect the styles already scattered across your mockups.

Icons get her best line: designers "already designed like thousands of different versions of home icon," so buy a set or use Material Symbols and the libraries on Toools.design. Newer beta plugins such as Generate Design Systems and Atomic Design System Generator promise a whole system from a prompt; so far they produce styles, fonts and a few simple components.

For handoff, Figma's Dev Mode generates code to paste into the repository, and Storybook (or an alternative) shows engineers states and patterns. Documentation gets DS-GPT inside Figma, EightShapes Specs for component anatomy and spacing, and zeroheight as the single source of truth.

## Scale and adoption are people problems

A system that can't scale ends up with many near-duplicate components and documentation for each. Her fixes: collaboration between builders and users, modular and flexible components, thorough documentation and version control so people know which button is current. Adoption needs education, feedback loops, visible impact, and recognition for the people building the system.

## Who should watch

Designers and frontend engineers at startups who keep postponing a design system. It's a Figma-only talk, a practical checklist with named tools rather than theory.

## Related Conf42 talks

- Sonali Priya on [scalable design systems](https://www.conf42.com/Golang_2026_Sonali_Priya_scalable_design_systems) at Conf42 Golang 2026.
- Arundeep Nagaraj on [going from Figma to a full-stack app with AWS Amplify](https://www.conf42.com/JavaScript_2023_Arundeep_Nagaraj_easy_mode_fullstack_figma_aws_amplify) at Conf42 JavaScript 2023.
- Kirill Sidorets on [AI and creativity in design](https://www.conf42.com/Machine_Learning_2024_Kirill_Sidorets_artificial_creative_future) at the same event.

[Watch Elena Shabanova's talk](https://www.conf42.com/Machine_Learning_2024_Elena_Shabanova_building_design_system)

[Watch the talk on YouTube](https://youtu.be/Bh-XYmuHKNI).

## Watch the talk

[Building a Design System in Limited Timeframes](https://www.conf42.com/Machine_Learning_2024_Elena_Shabanova_building_design_system) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
