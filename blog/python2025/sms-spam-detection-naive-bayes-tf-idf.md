# SMS spam detection with TF-IDF, Naive Bayes and honest metrics

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/sms-spam-detection-naive-bayes-tf-idf

In short: Ajay Krishnan Prabhakaran of Meta at Conf42 Python 2025 on building an SMS spam classifier in Python, from text cleaning to precision and recall.

A spam filter that blocks one real bank code is worse than one that lets an occasional prize scam through. At Conf42 Python 2025, [Ajay Krishnan Prabhakaran](https://www.conf42.com/Python_2025_Ajay_Krishnan_Prabhakaran_sms_spam_python), Senior Data Engineer at Meta, walked through building an SMS spam classifier in Python, from labelling and cleaning messages to TF-IDF features, Naive Bayes and SVM models, and the metrics that keep false positives honest.

It is a clear end-to-end introduction to classical text classification, the right level for someone building a first NLP model or teaching one.

## Why SMS spam is a security problem

Prabhakaran sets up the stakes beyond annoyance. Spam texts carry phishing links and scams that lead to financial loss and identity theft, and the flood makes people distrust legitimate messages too. The goal he sets is to classify every message as spam or ham, keep false positives and negatives low, and process high volumes quickly.

## Data first: collect, label, clean

The pipeline starts with a diverse data set of SMS messages covering many kinds of spam and normal conversation, because a model only generalises as far as its examples. Each message is labelled spam or ham by hand; supervised learning is only as good as that ground truth.

Cleaning removes special characters, numbers and punctuation, and lowercases the text so FREE and free count as the same word. Tokenisation splits messages into words, and stop-word removal drops filler words like and, the and is that carries little signal. A spammer's exclamation marks, it turns out, are less informative than their vocabulary.

## Turning words into numbers

For features he covers both a count vectoriser and TF-IDF. Term frequency rewards words that appear often in a message; inverse document frequency discounts words that appear everywhere. Words common in one message but rare across the corpus get the highest weight, which is exactly the profile of spam vocabulary.

## Two classic classifiers

Naive Bayes is the first model: a probabilistic classifier built on Bayes' theorem with the simplifying assumption that features are independent. That assumption is wrong for language and works anyway, which is why Naive Bayes remains the fast, cheap baseline for text. Support vector machines are the second, finding the hyperplane that best separates classes and using kernels when the data is not linearly separable.

## Measure more than accuracy

Training uses cross-validation across multiple data splits to catch overfitting. For evaluation Prabhakaran is explicit that accuracy alone misleads on imbalanced data, which SMS data usually is. Precision tells you how many flagged messages really were spam; recall tells you how much spam you caught; F1 balances the two. His priority is reducing false positives, so important messages are never filtered.

He closes with ongoing work: tuning parameters, feeding user reports and new data back into training as spam tactics change, and exploring deep learning and real-time processing.

## Who should watch

Python developers and students building their first text classifier, and engineers who need to explain precision versus recall to a product team. If you already run transformer-based moderation, this is a refresher on the baseline you should still be comparing against.

## Related Conf42 talks

- [Production MLOps for Spam Detection: Real-Time Multi-Modal AI at Billion-User Scale](https://www.conf42.com/MLOps_2025_Prabhakar_Singh_production_mlops_spam) by Prabhakar Singh at Conf42 MLOps 2025, the same problem at a much larger scale.
- [Client-Side NLP: JavaScript Text Analytics for User Behavior Intelligence](https://www.conf42.com/JavaScript_2025_Ujjwala_Modepalli_client_side_nlp) by Ujjwala Modepalli at Conf42 JavaScript 2025.

[Watch Ajay Krishnan Prabhakaran's talk](https://www.conf42.com/Python_2025_Ajay_Krishnan_Prabhakaran_sms_spam_python) or the [YouTube recording](https://youtu.be/zyATwSOTXlA).

## Watch the talk

[SMS Spam Detection Using Python](https://www.conf42.com/Python_2025_Ajay_Krishnan_Prabhakaran_sms_spam_python) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
