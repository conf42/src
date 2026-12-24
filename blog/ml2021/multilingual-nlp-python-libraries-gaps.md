# Multilingual NLP in Python means stitching libraries together

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/multilingual-nlp-python-libraries-gaps

In short: Gajendra Deshpande (KLS Gogte Institute of Technology) at Conf42 Machine Learning 2021 on multilingual NLP pipelines and the Python libraries that power them

No single Python library does multilingual NLP end to end, so you build a pipeline out of several and hard-code the gaps. That is the honest conclusion of Gajendra Deshpande, Assistant Professor at KLS Gogte Institute of Technology, at Conf42 Machine Learning 2021, after a tour of the steps and packages for processing text that arrives in many languages and many formats.

It is a survey talk with short code snippets, useful as a map of the tools rather than a deep treatment of any one of them.

## Why is more than one language so much harder?

Deshpande opens with a quick glossary of NLP building blocks: tokenization, word embeddings, sentence similarity on a zero-to-one scale, normalization, lemmatization versus stemming (running becomes run; stemming just chops characters and is less accurate), language detection, dependency parsing, named entity recognition and part-of-speech tagging. He separates transliteration, writing Korean in English script, from translation, turning Korean text into English.

Then the problems that multiply with each language. The same sentence can mean different things across languages, and context matters even within one. Grammars, word order and reading direction differ, left to right or right to left. People who speak several languages mix them, and code-mixed text trips up libraries that cannot identify the borrowed words. Translation is not word for word, so semantics have to survive the trip. And libraries cover some languages well and others barely.

## A pipeline for multi-source, multilingual text

His worked scenario is generating a summary from sources in mixed formats and languages:

1. Collect the information source, which may be text, audio, video or images.
2. Extract the text.
3. Identify the language, hard-coding features where detection falls short.
4. Translate everything into one source language. He calls this the very important step, since processing needs a single language.
5. Process the text: tokenize, lemmatize, count word and sentence frequencies, run n-gram analysis, pick the top n sentences.
6. Translate the summary into the target language.

## Which libraries cover which step?

- **Googletrans 3.0.0** for detection and translation through the Google Translate Ajax API. It auto-detects the source, translates Korean to Japanese or Latin to English, and can rotate between service URLs. The warning matters: it is unofficial and unstable, with a 15k character limit per text, so for real requirements he points to Google's official Translate API.
- **SpeechRecognition** for audio, wrapping engines that work offline (CMU Sphinx, Snowboy hotword detection) and online APIs from Google, Microsoft, IBM and others.
- **pytesseract** for text in images, a wrapper for Google's Tesseract OCR that reads anything Pillow and Leptonica can open. Three lines get you a string.
- **Beautiful Soup 4** for web pages. It gives you the browser-rendered HTML, so the real work is stripping unwanted code and navigating to the right element.
- **Stanza** from Stanford, formerly Stanford NLP, a full neural pipeline with pretrained models for 66 human languages.
- **iNLTK** by Gaurav Arora, for Indic languages, native and code-mixed, such as Hinglish.
- **Indic NLP Library** by Anoop Kunchukuttan, covering script conversion, transliteration and translation across Indo-Aryan and Dravidian languages. India has around 22 official languages.
- **Polyglot** by Rami Al-Rfou, with tokenization for 165 languages, language detection for 196, sentiment analysis for 136 and named entity recognition for 40.

## The feature gaps are the real finding

The most concrete moment is a side-by-side in Stanza. Deshpande runs the tortoise-and-hare story in English and gets part-of-speech tags, lemmas, named entities and dependencies. He runs the same story in Hindi: tagging and lemmas work, named entity recognition is not supported. Polyglot shows the same pattern, with feature coverage dropping off sharply from tokenization to tagging.

"So there are various libraries offering different features, but not a single library offers all features," Gajendra Deshpande said at Conf42 Machine Learning 2021. He reads that as an invitation as much as a limitation: the missing features are where contributors are needed, and Hindi NER in Stanza is one he names directly.

## Who should watch

Engineers starting a project that must handle Indian languages or code-mixed text, and anyone who needs a quick inventory of free Python tools for getting text out of audio, images and HTML. If you already run transformer-based multilingual models in production, this is background, not news.

## Related Conf42 talks

- [Dinesh Subramani on natural language modelling with SageMaker BlazingText](https://www.conf42.com/Machine_Learning_2021_Dinesh_Subramani_Natural_language_modelling_Amazon_SageMaker_BlazingText_algor), learning word embeddings for a foreign language from Wikipedia, also at Conf42 Machine Learning 2021.
- [Matteo Gabrielli on getting business insights from text](https://www.conf42.com/Machine_Learning_2021_Matteo_Gabrielli_Empower_business_insights_text) with managed NLP services.
- [Anton Kalik on translation for multi-language apps](https://www.conf42.com/JavaScript_2022_Anton_Kalik_words_translation_multilanguages) at Conf42 JavaScript 2022.

[Watch Gajendra Deshpande's talk](https://www.conf42.com/Machine_Learning_2021_Gajendra_Deshpande_Multilingual_Natural_Language_Processing)

[Watch the talk on YouTube](https://youtu.be/OZ-958Ig3kw).

## Watch the talk

[Multilingual Natural Language Processing using Python](https://www.conf42.com/Machine_Learning_2021_Gajendra_Deshpande_Multilingual_Natural_Language_Processing) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
