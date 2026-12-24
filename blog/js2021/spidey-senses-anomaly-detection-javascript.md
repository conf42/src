# Giving a JavaScript app spidey senses with anomaly detection

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/spidey-senses-anomaly-detection-javascript

In short: Ron Lyle Dagdag (Spacee) at Conf42 JavaScript 2021 on anomaly detection for JS apps, from outlier basics to Azure Anomaly Detector on a Raspberry Pi

Spider-Man's spidey sense is the tingle that says something is wrong before he can say what. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Ron Lyle Dagdag, Lead Software Engineer at Spacee and a Microsoft MVP, argued that anomaly detection is the same superpower for an application, and showed a JavaScript app on a Raspberry Pi flagging a bad temperature reading through Azure's Anomaly Detector API.

The talk is half primer, half demo. If you've never thought about outliers beyond a threshold alert, it's a good map of the options; if you have, skip to the Pi.

## What counts as an anomaly?

Dagdag's definition: identifying unexpected items or events that differ from what is normal, under two assumptions, that anomalies are rare and that they differ significantly from normal instances. For developers, he says, the human version is experience. "It's that gut feel and vibe or intuition that you learn through time," Ron Lyle Dagdag said at Conf42 JavaScript 2021.

He sorts outlier causes into artificial and natural, and the artificial list is a useful checklist for anyone cleaning data: data entry errors (100,000 typed as 1,000,000), measurement errors, experimental errors such as starting collection late in a sprint, intentional outliers like students under-reporting alcohol consumption, data processing and extraction errors, and sampling errors, such as measuring athletes' heights with a sample made up mostly of basketball players.

## Rules, statistics or machine learning?

- **Rule-based systems** set thresholds and limits (alert above a temperature). They need industry experts to describe the known anomalies, require labelled data, and don't adapt when patterns change.
- **Statistical techniques** flag points that deviate from the mean, median or quantiles, or from moving averages, with low-pass filters such as Kalman filters and histogram-based outlier detection. Their big advantage: they're interpretable, so you can explain the formula to your boss.
- **Machine learning** comes supervised (decision trees, SVMs, LSTM forecasting), unsupervised (k-means, hierarchical clustering, DBSCAN) or self-supervised (LSTM autoencoders), with density-based, clustering-based, Gaussian, one-class SVM and PCA-based approaches.

His rule for choosing: anomaly detection fits when you have very few positive examples, many kinds of anomaly and anomalies nobody has seen yet, as in fraud detection, machinery, data centre monitoring and IoT. Supervised learning fits when positives are plentiful and future ones will look like the training set, as with spam, weather prediction or cancer classification.

The first demo is deliberately small: an npm statistics package filters outliers out of an array of numbers, run line by line in a Jupyter notebook through tslab, a TypeScript and JavaScript kernel.

## Why time series, and why IoT?

Logs, stock prices, sales and sensor readings are all values indexed by timestamp. IoT makes it urgent: sensors are cheap, networks are fast, and these systems are becoming critical, as anyone who has hunted for the TV remote while the smart speaker was down knows. He calls that the Internet of Broken Things.

He walks through four time series anomaly types: outliers, spikes and level shifts, pattern changes (a kink in a garden hose slowing the flow) and seasonality (ice cream in summer, pizza around the Super Bowl), plus the difference between univariate detection, the focus here, and the harder multivariate case.

## A Raspberry Pi with a red X

Azure Cognitive Services' Anomaly Detector does real-time or batch detection over REST, needs no labelled training data, adapts to new data, and has adjustable sensitivity. Behind the API it picks from a gallery of algorithms, including Fourier transformation, extreme studentized deviate, STL decomposition, dynamic threshold, z-score and SR-CNN, depending on whether your series shows seasonality. The limits: granularity from minutely to yearly (custom intervals such as every five minutes need a flag), and between 12 and 8,640 points per request.

The demo runs on a Raspberry Pi with a Sense HAT. JavaScript reads the temperature every minute into a timestamped array, creates the client from an endpoint and key (the resource is set up through the Azure CLI), and asks whether the last point is anomalous. The real reading, 34.275, isn't. Changed to 134, it is, and the Sense HAT's LED matrix lights up with an X. SDKs exist for C#, JavaScript and Python, there are Docker containers for running at the edge, and it integrates with Power BI and Azure Databricks for streaming. Metrics Advisor, then in preview, adds a portal for root cause analysis.

## Who should watch

JavaScript developers working with IoT, telemetry or business metrics who want something smarter than static thresholds, and anyone who needs a clear tour of anomaly detection methods before picking one. The code is on his GitHub.

Related Conf42 talks:

- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Joshua Arvin Lat on [ML-powered applications](https://www.conf42.com/JavaScript_2022_Joshua_Arvin_Lat_mlpowered_applications) at Conf42 JavaScript 2022.
- Joe Karlsson on [the Internet of Toilets](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_internet_of_toilets_iot_kitty_litter_box) at Conf42 JavaScript 2020.

[Watch Ron Lyle Dagdag's talk](https://www.conf42.com/JavaScript_2021_Ron_Lyle_Dagdag_Spidey_Senses_Anomaly_detection)

[Watch the talk on YouTube](https://youtu.be/0SwoPWehkSo).

## Watch the talk

[Developing Spidey Senses: Anomaly detection for Javascript apps](https://www.conf42.com/JavaScript_2021_Ron_Lyle_Dagdag_Spidey_Senses_Anomaly_detection) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
