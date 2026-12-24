# Tracing a pollution spike upstream through the sewer with ML

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/kando-wastewater-pollution-machine-learning

In short: Alex Smolyak (Kando) at Conf42 Python 2023 on using sensors, lab samples and machine learning to detect, classify and trace wastewater pollution

Somewhere upstream of every wastewater treatment plant, a factory may be discharging something the plant can't handle, and nobody can see it because the whole system is underground. At Conf42 Python 2023, Alex Smolyak, Data Director at Kando, walked through the data science that turns sewer sensor readings into an answer to three questions: is something happening, what is it, and where is it coming from?

It's an overview of a production ML pipeline in an unusual domain, told without code; he notes some of the algorithms are standard scikit-learn and NetworkX and others are proprietary.

## Why should anyone care what's in the sewer?

Two flows meet in the pipes. Domestic wastewater is what goes down your drain. Industrial wastewater comes from factories that use water in their processes and discharge it afterwards, sometimes carrying pollutants. Treatment plants cope with the usual ones, but every so often a pollutant exceeds its type or limits, and treatment, a delicate multi-step process where each step handles one kind of contaminant, gets damaged. In extreme cases the plant stops working; more often the effluent quality drops, and that water goes on to irrigate crops or back into rivers and reservoirs.

So Kando's users, the treatment facilities, need an alert that something is happening, a description of the event (category, intensity, likely damage), and the source. The source matters twice: it lets the plant check that the pollution makes sense for that producer and contact the facility to fix its pretreatment, and if something illicit is going on, regulators need to know whom to act against.

## Three data sources

Smolyak lists them:

- **Open data** about the deployment area: the mix of sanitary and industrial sources, where people live, what the industrial facilities do, and the surface topology that shapes the sewer network.
- **Kando's own sensors**, some off the shelf and some built to its specifications, producing time series that need to be understood over time.
- **Lab samples**, from Kando's own database plus external sources: a bit of wastewater sent for analysis, recording which pollutants were found where and when.

## Where to put the sensors

Deployment is a planning problem before it's a monitoring one. Combining the customer's network data with open data on industry and population produces a map of which locations matter, where fine resolution is needed and where an overall glance will do, traded off against the cost of deployment.

## Finding the event in the noise

Then come the time series, and the honest difficulty. "It's not that easy to know when something is taking place that is out of the ordinary versus kind of just the regular bits and pieces of what happens throughout the day," Alex Smolyak said at Conf42 Python 2023.

The event-detection process has three steps. Outlier-detection metrics generate candidate segments. The top-scoring candidates go to internal expert labellers, who name the event type when they can (often, not always). Then the labelled patterns are matched against the large pool of unlabelled data to enrich the dataset, with internal validation and corrections along the way.

## Cheap sensors trained to read like expensive ones

Classification goes two ways. The first is classic regression: train readings from an easily obtained signal to predict a hard-to-obtain one, using a subset of locations and events. Once trained, the cheap, data-rich sensors can stand in for accurate but cumbersome ones that are hard to maintain, making signals available that would otherwise be very expensive or almost impossible to get. The second is classification proper: with a large enough labelled or semi-labelled dataset, events are classified in real time by pollution type.

## Climbing the ladder upstream

Localisation is the part that sounds most like detective work. Sensor coverage is broad near the treatment plant and thinner close to individual factories, so an event is usually first seen somewhere downstream. Knowing the event's type, open data on the facilities suggests which producers could plausibly generate it, and the signals are pattern-matched further and further upstream, rung by rung, until the system can point to the specific or most likely source.

His takeaway is that the essence of the work is "to combine relatively easily obtainable data, whether through proprietary or available sensors, with intelligent processing techniques", so treatment plants get clear information they can act on with the industries around them.

## Who should watch

Data scientists working on sensor or IoT time series, especially with scarce labels and a mix of cheap and expensive measurements, and anyone curious about ML outside the usual web and fintech domains. Expect the pipeline's shape, not implementation details.

## Related Conf42 talks

- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Nidal Albeiruti on [feature engineering for binary IoT sensors](https://www.conf42.com/Machine_Learning_2021_Nidal_Albeiruti_Feature_Engineering_Techniques_Binary_IoT_Sensors) at Conf42 Machine Learning 2021.
- Pawel Skrzypek and Anna Warno on [time series forecasting methods](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) at Conf42 Machine Learning 2021.

[Watch Alex Smolyak's talk](https://www.conf42.com/Python_2023_Alex_Smolyak_data_science_machine_learning_wastewater_intelligence)

[Watch the talk on YouTube](https://youtu.be/luDKzk56EF4).

## Watch the talk

[Data science and machine learning in wastewater intelligence](https://www.conf42.com/Python_2023_Alex_Smolyak_data_science_machine_learning_wastewater_intelligence) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
