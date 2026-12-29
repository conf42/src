# The Flag Says Off, Users Say On: What Feature Flag Kill Switches Really Turn Off

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Nishant Kumar Thakur](https://www.conf42.com/speaker_Nishant_Kumar_Thakur) (Senior Computer Scientist @ Adobe), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Nishant_Kumar_Thakur_feature_flag_kill

## Abstract

The same click gives different results in two feature flag tools. I turned off one flag in Flagsmith and in Unleash, both open source, with 1,000 simulated users. Staff and pinned accounts had their own targeting rules, and 50 opted-out users were kept off. After each action I asked the tool what every user was served.

Main switch off: Flagsmith still serves 170 users, Unleash serves 0. Default strategy off, nothing else: Unleash also serves 170. Every rule off, then a check of what users get: 0 in both. Restore by enabling everything: the 50 opted-out users get the feature in both.

The difference is how each tool models rules. A Flagsmith override keeps its own on/off state, so the main switch does not touch it. Unleash's environment switch bypasses every strategy.

An LLM agent shows the same split. With a one-call on/off tool, it left 170 users on in 10 of 10 Flagsmith runs and reported "off" in 6 of them, and left 0 on in 10 of 10 Unleash runs. With a tool that shows every rule, it left 0 on in both.

Attendees get a four-step kill procedure (list who still has the flag, switch off and record every enabled rule, verify by evaluating users, restore only what you recorded) and a repo to test your own tool.

Limits: two tools, one model, ten runs per cell, no A/B traffic.

## How to cite this talk

Nishant Kumar Thakur, "The Flag Says Off, Users Say On: What Feature Flag Kill Switches Really Turn Off", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Nishant_Kumar_Thakur_feature_flag_kill
