# Adaptive user interfaces work best with an off switch

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/adaptive-user-interfaces-need-an-off-switch

In short: Abhinav Chunchu (Lowes) at Conf42 JavaScript 2024 on adaptive user interfaces that learn from behaviour and context, and where they go wrong

Google Maps changes its interface depending on whether you are walking, driving or on a bus, and nobody had to file a settings ticket for it. At Conf42 JavaScript 2024, Abhinav Chunchu, Senior Software Engineer at Lowes, surveyed adaptive user interfaces (AUIs): the techniques behind them, the results he attributes to them across industries, and the tension between adapting to users and leaving them in control.

This is a concept tour rather than an implementation talk; there is no framework, library or JavaScript code on screen. It works as a vocabulary and a checklist for product and front-end teams thinking about personalisation.

## What counts as an adaptive interface?

Chunchu defines AUIs as systems that change their behaviour and appearance in real time to fit an individual user, based on their interactions, learned patterns and environment. Static interfaces are one-size-fits-all; adaptive ones aim for three things: personalised experiences, lower cognitive load and better accessibility for users of varying abilities. The idea dates from the 1990s; machine learning and data analytics made it practical.

## Five techniques, five famous examples

He maps each technique to a product most people have used:

- **Personalisation** from user profiles: Amazon recommending products from browsing and purchase history.
- **Context awareness**: Google Maps adjusting to travel mode, location, device and even time of day.
- **Machine learning**: Spotify's personalised playlists built from listening habits.
- **User feedback loops**, both implicit (time spent on a feature) and explicit (ratings): Duolingo adjusting exercises to a learner's level.
- **Modular design** that lets interfaces rearrange around usage: Tableau dashboards tailored to each analyst.

## What do the numbers say?

He attaches an engagement and efficiency gain to each technique: personalisation +25% engagement and +20% efficiency, context awareness +30% and +35%, machine learning +40% and +30%, feedback loops +35% and +25%, modular design +20% and +40%. By industry: adaptive EHR systems that tailor screens for doctors and nurses cut task completion time by 35%; adaptive learning platforms such as Smart Sparrow brought a 15% improvement in test scores and 22% more course completions; Amazon and Alibaba saw 35% higher click-through and 28% better conversion from adaptive recommendations; and learning thermostats such as Nest save 15 to 30% of energy.

None of these come with a named study, and percentages for a technique in general are hard to pin down, so read them as illustrations of direction rather than benchmarks for your roadmap.

## Where do adaptive interfaces go wrong?

The challenges section is the most practical part. Data privacy comes first: adaptation runs on behavioural data, so it needs encryption, clear data usage policies and compliance with rules such as GDPR. Development complexity is next, because good adaptation needs solid algorithms and a lot of testing, which stretches timelines. The third is the one designers tend to skip: users like adaptive features but also want control. As Abhinav Chunchu said at Conf42 JavaScript 2024: "Providing the customization options or the ability to disable adaptive behaviors can enhance the user satisfaction."

Anyone who has had a menu reorder itself under their cursor will agree. Adaptation that can't be overridden turns into a guessing game.

## Where is it heading?

More capable AI predicting needs more accurately, expansion into AR, VR and IoT, and an ethics layer covering consent, data security and the balance between automation and user control. On accessibility, his examples are concrete: interfaces that raise font sizes or switch on high-contrast mode for users with visual impairments.

## Who should watch

Product engineers and designers starting on personalisation who want a structured overview and a list of pitfalls. If you need implementation patterns for a React or vanilla JavaScript app, use this to frame the problem, then look for a hands-on talk.

## Related Conf42 talks

- Anandakumar Kumaravelu on [AI personalisation for customer retention](https://www.conf42.com/JavaScript_2024_Anandakumar_Kumaravelu_6_aipersonalization_customerretention), at the same event.
- Raihan Nismara on [accessibility in React front ends](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend).
- Courtney Yatteau on [gamification in React front ends](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend).

[Watch Abhinav Chunchu's talk](https://www.conf42.com/JavaScript_2024_Abhinav_Chunchu_2_adaptiveinterfaces_datadrivenux)

[Watch the talk on YouTube](https://youtu.be/XTBvfWMAo6E).

## Watch the talk

[Empowering User Experience with Adaptive User Interfaces in JavaScript: A Data-Driven Transformation](https://www.conf42.com/JavaScript_2024_Abhinav_Chunchu_2_adaptiveinterfaces_datadrivenux) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
