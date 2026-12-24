# Internationalise first, translate later - the i18n checklist

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/i18n-before-you-need-a-second-language

In short: Mayank Kumar (Rakuten India) at Conf42 JavaScript 2022 on i18n vs l10n, key-value configs, partial translation, RTL layouts and locale pitfalls.

A user who can't read your site in their language doesn't file a bug; they open your competitor's site. Mayank Kumar, Senior Software Engineer II at Rakuten India, opens his Conf42 JavaScript 2022 talk with exactly that scene, then gives a compact, practical checklist: internationalisation (i18n) is the architecture that makes a new locale a config change, localisation (l10n) is the translation and testing you do on top, and doing them in the wrong order costs you.

It's an introductory talk, and a tidy one. If you've never shipped a second language, this is the map.

## What's the difference between i18n and l10n?

The numeronyms first: 18 letters between the i and the n, 10 between the l and the n. Internationalisation is the process of making localisation possible - building the platform so that adding German or Japanese tomorrow needs no change at runtime or deployment time. Localisation is translating into specific locales, chosen by the markets you're targeting, followed by thorough testing.

Two scope rules. Text isn't the only thing to internationalise: images, currency, numbers and punctuation all vary by locale, and whatever you don't internationalise now you can't localise later. And not everything should be localised. As Mayank Kumar said at Conf42 JavaScript 2022, "there are some technical terms, some names which should not be localized." Decide early what sits outside the scope.

The business case on his list: global reach, customer satisfaction, avoiding content that is fine in one culture and offensive in another, and a much shorter time to market. If the app already ships in English, German and Dutch, launching in Chinese is adding a locale, not building a new app.

## The process, in four moves

1. Pull every hard-coded string out of the code into key-value configs (.json or .properties). The `<div>` with Hello World becomes a lookup of a key like `hello_content`.
2. Translate the configs, with context.
3. Read the user's language preference and pick the right config.
4. Localise numbers and currency, and support switching at runtime (a translate-to-English action or a language dropdown).

His number example renders the same value in German, Japanese and English formats: the currency symbol moves, and dots and commas swap roles. JavaScript's built-in locale functions, such as `toLocaleString`, do this for you, so don't hand-roll it.

## Where does it hurt?

- **Retrofitting.** Adding i18n to an existing app means first finding every static string. Starting a new app this way is far easier.
- **Context.** Import and export mean one thing in a data app (CSV in, Excel out) and another in a shipping business. Translators who don't know your product need that context with every string.
- **Cost that recurs.** Third-party translation isn't a one-off: every release adds strings. Still cheaper than a new app per market, he argues.
- **Testing.** Translated text breaks layouts built around an assumed string length.
- **Partial translation.** His favourite real case: admins who all read English, end users who don't. Translating admin pages is wasted money. Either split resources into admin and end-user files and load end-user only, or admin plus end-user, depending on who logs in, or namespace the keys with a prefix and send only the end-user ones for translation.

## Right-to-left is more than text alignment

He illustrates RTL with a three-panel energy-drink ad: read left to right, a tired man drinks and perks up; read right to left, the drink knocks him flat. For Arabic, Hebrew, Urdu and Farsi the whole layout mirrors: sidebar on the right, menus starting from the right, right-aligned input, text flow, and slideshow navigation that goes the other way.

The browser tooling: the HTML `dir` attribute set to rtl, the `<bdi>` element for mixed-direction content (the browser's bidirectional algorithm decides), and the CSS `direction` property. For custom CSS, his team splits direction-specific rules (float, margin-left, padding-right and friends) out of a common stylesheet, then loads common plus LTR or common plus RTL per user. It is a simple pattern that keeps the direction logic in two small files.

## Three rules to tape to the monitor

- Translate whole messages. Concatenating separately translated fragments loses the meaning.
- Think in locales, not languages: en_US and en_GB are both English and still differ.
- Never design around string length.

## Who should watch

Frontend developers about to add a second language, and anyone inheriting an app with strings baked into the templates. Seniors who've done this before will find little new, but it's a good link to send a team before the retrofit starts.

## Related Conf42 talks

- Anton Kalik on [building a translator words app in JavaScript](https://www.conf42.com/JavaScript_2022_Anton_Kalik_words_translation_multilanguages), from the same event.
- Rustam Musin on [automated content localization with LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2025_Rustam_Musin_automated_content_localization) at Conf42 Large Language Models 2025.
- Gajendra Deshpande on [multilingual natural language processing](https://www.conf42.com/Machine_Learning_2021_Gajendra_Deshpande_Multilingual_Natural_Language_Processing) at Conf42 Machine Learning 2021.

[Watch Mayank Kumar's talk](https://www.conf42.com/JavaScript_2022_Mayank_Kumar_Internationalisation_i18n_localisation_l10n)

[Watch the talk on YouTube](https://youtu.be/2UAqgSEtfyc).

## Watch the talk

[Internationalisation(i18n) & Localisation(l10n)](https://www.conf42.com/JavaScript_2022_Mayank_Kumar_Internationalisation_i18n_localisation_l10n) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
