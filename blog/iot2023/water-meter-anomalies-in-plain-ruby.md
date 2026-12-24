# Catching water leaks with machine learning in plain Ruby

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/water-meter-anomalies-in-plain-ruby

In short: Vishwajeetsingh Desurkar (SimplySmart Technologies) at Conf42 IoT 2023 on detecting water meter anomalies with native Ruby ML gems

When your whole product is written in Ruby, rewriting it in Python is a poor way to add machine learning. At Conf42 IoT 2023, Vishwajeetsingh Desurkar, Principal Engineer at SimplySmart Technologies, shows how his team stayed in Ruby to detect anomalies in water meter readings: Prophet for forecasting, Rover for data frames, and a simple rule that a reading far from the forecast means a leak or a broken meter.

SimplySmart builds end-to-end water management, from the meter hardware to the mobile app and admin tools for residential and commercial projects. The talk is short, practical and mostly code walkthroughs; the abstract mentions live demos of Ruby-powered devices, but what you get is notebooks and graphs rather than hardware on a desk.

## The problem: 80,000 meters and nobody to stare at them

Water meters produce time series, and at a small scale a person can spot a meter acting up. Desurkar describes the fleet growing from 1,000 meters to 10,000, then 40,000 and on towards 80,000, at which point manual maintenance stops working. The second problem is abnormal usage: a tap left open, a leak, water the company exists to save.

Both problems reduce to anomaly detection. The awkward part was the language. Vishwajeetsingh Desurkar said at Conf42 IoT 2023: "But is it really possible to perform machine learning sort of application using Ruby?" His first searches turned up nothing useful in the top results.

## The Ruby ML stack exists, mostly thanks to one person

The breakthrough was finding the work of Andrew Kane, who has written a long list of native Ruby libraries (including Blazer, for business intelligence). Desurkar's emphasis is on native: earlier Ruby ML options were often wrappers around Python libraries, which made customising them painful because underneath, everything was still Python.

The stack he walks through:

- **Numo::NArray** for NumPy-style matrix maths and scientific calculations.
- **IRuby** to run a Ruby kernel in Jupyter notebooks.
- **Rover** for data frames, the pandas role, and in his view the most optimised option, written in Ruby itself.
- **Rumale** for the scikit-learn role. His sample trains a transformer and a linear SVC classifier, dumps both to files, reloads them for prediction and reaches about 98% accuracy on a sample dataset, in ten to twelve lines.
- **Daru** for data analysis, plus fastText for text and Nyaplot and Vega for plotting. He notes, for Indian viewers, that daru is slang for liquor, which is an unfortunate name for a data analysis gem.

The model-dumping step is the useful habit here: train once on a lot of data, persist the model, load it at prediction time rather than retraining on every request.

## Two shapes of anomaly, two different repair crews

The part worth stealing for any IoT fleet is how he maps anomaly types to actions:

- **Point outliers**: a single junk reading, often from a power failure. If a site shows two or three of these a day, send someone to check the supporting electrical system, not the meter.
- **Subsequence anomalies**: a run of readings fluctuating up and down. That points at the meter hardware itself, so a hardware technician gets told proactively.

A Ruby port of the Prophet forecasting library detects these from a series loaded out of a CSV, returning the points with their timestamps and values, which then get plotted.

## Detection by forecasting catches the open tap

Abnormal usage is harder, because a water meter is a counter that only goes up, so a spike detector sees nothing. Instead, Prophet learns the consumption pattern and forecasts the next values. His example: a site uses around 1,000 litres between ten and twelve in the morning, 200 to 300 litres in the quiet afternoon, and rises again in the evening. If the afternoon suddenly shows 1,200 or 1,300 litres, that is a leak or a tap someone forgot to close, and the resident or facility owner gets an alert.

The code is short: load the CSV into a Rover data frame, fit the Prophet model, build future data frames at a fixed periodicity, predict, and flag the actual readings that sit well away from the forecast line.

## Who should watch

Ruby teams who've been told machine learning means a second stack, and anyone running a fleet of metering devices who wants a simple, explainable first pass at anomaly detection. Data scientists won't find new methods here; the value is in the mapping from anomaly shape to maintenance action, and in proof that the gems exist.

## Related Conf42 talks

- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Piotr Stepinski on [time series forecasting](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) at Conf42 Machine Learning 2024.
- Anais Dotis-Georgiou on [an IoT monitoring app with InfluxDB](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_iot_monitoring_app_influxdb_flask_edge_cloud_replication) at Conf42 Python 2023.

[Watch Vishwajeetsingh Desurkar's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Vishwajeetsingh_Desurkar_dots_magic_ruby)

[Watch the talk on YouTube](https://youtu.be/Dg8JuIzPUvI).

## Watch the talk

[Connecting the Dots: Unleash the Magic of Machine Learning in IoT with Ruby!](https://www.conf42.com/Internet_of_Things_IoT_2023_Vishwajeetsingh_Desurkar_dots_magic_ruby) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
