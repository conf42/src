# Your mobile app is a distributed system you cannot roll back

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/mobile-apps-cannot-be-rolled-back

In short: Pranjal Deo (Google) at Conf42 Site Reliability Engineering 2021 on mobile SRE, where rollbacks are near impossible and old app versions never die

Server-side SRE assumes you can push a fix and know it landed. Mobile takes that away. At Conf42 Site Reliability Engineering 2021, Pranjal Deo, SRE Program Manager for client infrastructure and Firebase at Google, explains why a native app behaves like a distributed system of billions of machines you do not control, and shares three real Google outages, including one where the only fix left was asking users to upgrade.

The talk is based on an article Pranjal co-authored, Engineering Reliable Mobile Applications, and it is the practical sequel: what server-side habits break on phones, and what to do instead.

## Why isn't server-side availability enough?

Because users judge the service by the device in their hand. Pranjal describes incidents where server instrumentation looked perfectly healthy while users saw blank screens, a maps app crashing in a new city, or an update that quietly wrecked battery life. None of that shows up in data-centre dashboards.

So the monitoring has to live on the device: crash reports, counts of attempts and errors around key entry points, and UI test probes that run critical user journeys on emulated devices. All of it has to respect privacy, and all of it costs the user battery and data. One trick worth stealing: include config state as a metric dimension, so after a fix you can look only at the devices that have picked it up. Google's mobile config is polling-based, so clients fetch at convenient moments for battery and bandwidth, and it can take several hours for client metrics to normalise after a fix.

Resource use is treated as reliability too. Google apps have been blocked from release for battery regressions as small as 0.1%.

## Why are rollbacks off the table?

On the server, rollback means you are off the bad version. On Android and iOS the standard is to roll forward and hope people upgrade, and the user holds the upgrade button. Some disable auto-updates, some have no storage, some are on metered data. Old versions pile up.

> "Anything that causes users to not upgrade is similar to accumulating tech debt."

Pranjal Deo said that at Conf42 Site Reliability Engineering 2021, and the release advice follows from it: staged rollouts (with a beta pool, since developer devices are not representative), A/B experiments with randomised populations to escape the bias toward newer devices and better networks, and feature flags that ship dark in the binary so a rollback is a flag ramp-down instead of a new release. For the noise of the upgrade itself, Pranjal mentions shipping a placebo binary to the control group, with caution.

## What did the outages teach?

**The Doodle with no colour (2016).** The Android Google Search app (AGSA) fetched a new Doodle config that lacked its colour field, and the app crashed. Crash spikes arrived at midnight in each time zone as Doodles launched. Fixing the config did not stop it, because clients cached the config. A client fix followed, then a repeat outage months later on older versions without that fix, then server-side guardrails. Lesson: client fixes never reach everyone.

**Four characters, two weeks (2017).** A four-character change to a legacy config, tested locally but not canaried, reached a wider population and older app versions that could not handle it. Those versions crashed on startup, read the cached bad config, and crashed again before they could fetch the fixed one. Recovery meant sending users notifications to upgrade. Lessons: validate a config by exercising it before it becomes active, make caches expirable without user action, and monitor crash recovery rates, because recovery that fires often hides a real failure.

**The comb (Firebase Cloud Messaging).** A new Google Play services release kept calling FCM registration, and the graph showed teeth of a comb as the app exhausted its quota, got topped up, and hammered again. Throttling saved other apps. Google turned it into a rule:

> "Mobile apps must not make service calls during upgrade time"

New service calls must instead ride an independently ramped experiment, and release metrics must prove an upgrade added none.

## Who should watch

Mobile engineers who get paged, and backend SREs whose biggest client is an app. The five takeaways (resilient apps, on-device monitoring of critical journeys, flag-gated releases, planning for the app's load on servers, and client-side incident playbooks) make a good checklist for a release review.

Related Conf42 talks: [Lucas Cesar Nogueira Fonseca on updating apps without going through the stores](https://www.conf42.com/Mobile_2022_Lucas_Cesar_Nogueira_Fonseca_update_apps_perform_rollouts_no_going_through_stores__singl), [Matthew Schillerstrom on feature flags for reliability](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response), and [Likhit Mada on the evolution of mobile payments](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Likhit_Mada_evolution_mobile_payment).

[Watch Pranjal Deo's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Pranjal_Deo_reliable_mobile_applications)

[Watch the talk on YouTube](https://youtu.be/p_QBnEC-5o0).

## Watch the talk

[Engineering Reliable Mobile Applications](https://www.conf42.com/Site_Reliability_Engineering_2021_Pranjal_Deo_reliable_mobile_applications) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
