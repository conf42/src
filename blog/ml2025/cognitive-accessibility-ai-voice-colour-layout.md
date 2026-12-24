# Cognitive accessibility is the gap screen readers left open

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/cognitive-accessibility-ai-voice-colour-layout

In short: Vignesh Kuppa Amarnath of MSRcosmos shows at Conf42 Machine Learning 2025 how adaptive voice, colour and layout AI can support users with cognitive disabilities.

Screen readers and keyboard navigation have had decades to mature. Tools for people with cognitive disabilities have not. At Conf42 Machine Learning 2025, Vignesh Kuppa Amarnath, software engineer at MSRcosmos, argues that this is where AI earns its keep in accessibility: interfaces that learn how a person thinks and reshape voice, colour and layout around them.

It's a short, slide-driven talk, closer to a briefing than a tutorial. It's worth watching for the framing and the roadmap rather than for implementation detail.

## Accessibility as a translation problem

Amarnath opens with a data-mapping analogy from his day job. Two servers that speak different languages need a translator in between; now imagine that translator understood context and intent instead of swapping words. Point the same idea at people and you get speech turned into live text for users with hearing impairments, visuals described as audio for blind users, and colours mapped to patterns or labels for people with colour blindness. A cognitive system goes one step further and learns each user's preferences.

He works across tax, health insurance and payroll clients in the US, and the talk carries that enterprise lens: accessibility is moving into the development lifecycle as a requirement, and accessible design makes clearer interfaces for everyone.

## Three adaptive levers

The talk groups the technology into three modalities.

**Voice interaction.** Natural language processing lets users with cognitive disabilities navigate by spoken command, with recognition tuned for speech variation and alternative communication patterns, and models that keep refining from real usage.

**Colour optimisation.** Convolutional neural networks analyse an individual's colour perception and remap the palette, building a profile within two to three sessions. He cites clinical studies showing a 47% drop in eye strain during long screen use.

**Adaptive layout.** Interfaces that restructure themselves around a user's cognitive patterns and interaction history. His figures include navigation time cut by up to 47% for users with cognitive differences and interface-related support tickets down 73%.

The deck reports several overlapping metrics for task completion and support reduction, so treat the individual percentages as directional and watch for the pattern: fewer tickets, more independent users.

## The healthcare portal case

The most concrete section is a case study of a regional healthcare system whose patient portal had low adoption among users with cognitive disabilities, blocked by dense information and confusing navigation. The fix combined voice interaction, adaptive layout and personalised colour, with the AI learning from each user to simplify screens and surface what mattered. He reports support requests falling by 64% and medication adherence improving by 27%. That second number is the reminder that accessibility failures in healthcare aren't cosmetic.

## A roadmap that keeps users in the loop

His implementation plan has four steps: assess existing barriers and user needs, choose technology aimed specifically at cognitive accessibility, integrate and test with users of varying cognitive abilities throughout, then deploy with monitoring so the system keeps adapting. The second step matters most: involve the people you're designing for while you build, not after.

## Who should watch

Product and frontend teams who already meet WCAG basics and want to think about the next layer, and healthcare or public-sector teams with low portal adoption. Engineers looking for code, model architectures or evaluation methods won't find them here.

## Related Conf42 talks

- Gian Wild of AccessibilityOz on why [accessible JavaScript is easier than you think](https://www.conf42.com/JavaScript_2025_Gian_Wild_accessible_easier_than).
- Erissa Duvall of CVS Health with [Accessibility Testing 101](https://www.conf42.com/Kube_Native_2023_Erissa_Duvall_accessibility_testing_101).
- Taslan A. Graham on [automated accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore).

[Watch Vignesh Kuppa Amarnath's talk](https://www.conf42.com/Machine_Learning_2025_Vignesh_Kuppa_Amarnath_accessibility_support_cognitive)

[Watch the talk on YouTube](https://youtu.be/gIUjuZdgDj8).

## Watch the talk

[Beyond Barriers: AI-Powered Cognitive Support Systems Reshaping Digital Accessibility](https://www.conf42.com/Machine_Learning_2025_Vignesh_Kuppa_Amarnath_accessibility_support_cognitive) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
