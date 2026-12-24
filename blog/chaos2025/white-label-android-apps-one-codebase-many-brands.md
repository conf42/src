# White-label Android apps - one codebase, many brands, sane releases

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/white-label-android-apps-one-codebase-many-brands

In short: Dmitrii Nikitin of Quadcode at Conf42 Chaos Engineering 2025 on modules, palette tokens, trunk-based on-demand releases and brand-only smoke tests.

Shipping one Android app is work. Shipping the same app under a dozen brands, each with its own colours, features and impatient client, is a different sport. At Conf42 Chaos Engineering 2025, Dmitrii Nikitin, Android team leader at Quadcode, walked through how his team keeps a white-label B2B product flexible without letting the codebase turn into the cluttered app on his first slide.

His answer has five parts: structure the code so features can be swapped, drive UI colour from a token system, release per brand from stable tags, test only what a brand can break, and automate the Play Store upload. Each could be its own talk, he admits, so this one sticks to the key ideas and the traps his team hit.

## Modules first, toggles second

There is no magic checkbox in Android Studio for this, Nikitin says; it comes down to architecture. A multi-module project lets you swap a module per application, even at runtime, as long as modules share a unified entry point. That can be an existing framework (he points to Decompose and to one from Uber) or your own.

On top of that sit feature toggles, set at build time or served dynamically, the same plumbing used for A/B tests. The useful nuance: highly brand-specific changes can stay local so they don't clutter the admin panel, and a feature that proves useful across brands can graduate from hard-coded config to server-side config. Keep experimental and operational toggles apart in the admin panel, and let the implementation not care which kind it is reading.

## Colour is a function, not a list

The design system is the most transferable idea in the talk. Tokens are grouped by context (surfaces at different Z levels and states, text by importance, icons, borders), and each group knows how it should behave for contrast. The algorithm takes a colour in HSL, keeps hue and saturation, and moves lightness until the element is visible enough on its background. That one rule gives you light and dark themes, and lets you recolour the whole app for a new client.

When a client wants one specific button to break the rules in dark mode, a second layer, the component palette, defines tokens per component that still point back at the contextual palette. Because Quadcode's design system spans Android, iOS, desktop and web, the solution had to be cross-platform; the admin panel shows a vector preview of core screens so whoever configures colours sees the result before a build exists. Vector icons use the same tokens, so they recolour for free.

## Release from tags, fix in trunk

Clients ask for changes at random times and few will wait for the next iteration. Full regression on every brand is too slow. The team's compromise is trunk-based development with on-demand releases: small, frequent merges to main backed by tests in CI, regular fully tested releases, and per-brand patch releases branched from a version tag (1.0.0 to 1.0.1 in his example).

The rule he stresses: every fix still lands in trunk first, however tempting it is to patch the release branch. Skip that and you will eventually forget to merge it back. Because the patch branches from a tested tag rather than the latest trunk, the set of unverified changes stays tiny, which makes impact analysis quick.

## Test the brand, not the whole app again

Running the full suite for every brand burns CI time and rarely finds anything, since core behaviour doesn't depend on branding. Instead, tests create users in the needed state through a dedicated test API rather than hard-coded credentials, brand parameters (registration countries, app name, icons) live in a config class, and a separate brand scope checks what does differ: app identity, social login (different Google and Facebook consoles), push notifications, terms and other brand settings. The first app in a release gets the full run; the rest get the brand smoke scope.

Publishing is automated through CI plugins for Google Play (he shows Jenkins), with mapping files uploaded so crash stack traces can be restored. One warning from experience: don't enable the internal or beta track on a test app you don't plan to keep using, because Google may keep demanding policy updates for it.

## Who should watch

Android leads and mobile platform teams running multi-brand or multi-product apps from one codebase. If you only ship one app, the design-token section is still worth twenty minutes. The talk ends with Ragnar, his cat, credited with one slide.

## Related Conf42 talks

- [From XML to Compose, my journey of transforming an existing large app to Jetpack Compose](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose) by Ahmed Tikiwa at Conf42 Mobile 2022.
- [Scalable Design Systems for High-Performance Analytics Platforms](https://www.conf42.com/Golang_2026_Sonali_Priya_scalable_design_systems) by Sonali Priya at Conf42 Golang 2026.
- [Making Cloud-Native Migrations Gradual, Measurable, and Reversible](https://www.conf42.com/Feature_Flags_2026_Ryan_Vila_feature_flags_migration) by Ryan Vila at Conf42 Feature Flags 2026.

[Watch Dmitrii Nikitin's talk](https://www.conf42.com/Chaos_Engineering_2025_Dmitrii_Nikitin_development_maintenance_applications)

[Watch the talk on YouTube](https://youtu.be/W7IGcIBB02Y).

## Watch the talk

[Development, Customization, and Maintenance of White-Label Android Applications](https://www.conf42.com/Chaos_Engineering_2025_Dmitrii_Nikitin_development_maintenance_applications) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
