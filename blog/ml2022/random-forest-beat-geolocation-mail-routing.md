# A hackathon random forest that questioned the obvious mail route

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/random-forest-beat-geolocation-mail-routing

In short: Aditi Ramaswamy and Anisha Biswaray (Lob) at Conf42 Machine Learning 2022 on using historical USPS data to rethink print partner routing

The closest print partner is not always the fastest one. Aditi Ramaswamy, Software Engineer, and Anisha Biswaray, Business Analyst, both at Lob, show at Conf42 Machine Learning 2022 how a two-day hackathon project, a plain scikit-learn random forest over historical USPS scan data, cut transit-time prediction error from 1.43 days to 0.86 and suggested that Lob's geolocation-based routing might be leaving time on the table.

It is a short talk with one idea, and the idea is the title: companies without an ML team sit on data they never analyse, and the analysis can be surprisingly cheap.

## The traveling mailpiece problem

Lob generates mail digitally and sends it to print partners, who put it into the USPS network. Anisha frames this as the traveling salesman problem with stamps: a mailpiece hops through distribution centres, most of those hops belong to USPS, but one choice is Lob's, which print partner the piece starts from. Lob's routing engine used a modified geolocation algorithm to pick the partner closest to the destination. Reasonable, and, as Aditi puts it, with a twist worthy of M. Night Shyamalan, maybe not the best approach.

## How messy is USPS data?

Very. Anisha lays out the scale: the network covers nearly 42,000 destination ZIP codes, arranged under 29 national distribution centres (NDCs) and 450 sectional centre facilities. Millions of mailpieces move through it every day, and each one can generate up to 105 different operation codes describing what stage of the process it is in.

"So, as you can see, this particular system has been built to create messy data," Anisha Biswaray said at Conf42 Machine Learning 2022.

Their way through was to keep only the highest-fidelity signals: the entry and exit scans. The target metric became transit time, the difference between the earliest and latest operation-code timestamps for each piece. A fancier version using vectors of op codes and specific network routes was discussed and parked; the first iteration used only the print partner's ZIP code and the destination ZIP code, for partners with solid history.

## What did the model find?

Aditi, who describes herself as an ML student with a couple of classes behind her, fed those two features into a random forest regression in scikit-learn. Because of Databricks memory limits she used only half the data, 500,000 data points. The error dropped from 1.43 days with the non-ML averaging method to 0.86 days.

The more interesting result is what the model implies. Print partners geographically further from the destination sometimes had lower transit times. Historical data captures what geolocation cannot, such as seasonality: the nearest partner might get swamped around Christmas, and a farther one would get the letter there sooner.

They are careful about scope. At the time of the talk the model had not been plugged into the live router, so there were no production delivery numbers yet, only the prediction error and the hypothesis it supports.

## The takeaway is about who gets to do ML

No calculus, no custom model; the hardest part was choosing the features. The baseline project took two days during a work hackathon.

"A company doesn't need to have an ML focus, or a dedicated ML department, or even an ML expert in order to make breakthroughs and improvements to their processes using machine learning tools," Aditi Ramaswamy said at Conf42 Machine Learning 2022.

## Who should watch

Engineers at companies with a pile of operational data and no data science team, and anyone who needs an example to convince a manager that a hackathon on ML is not wasted time. Practitioners looking for modelling depth will find it light; that is the point.

## Related Conf42 talks

- Karl Weinmeister on [10 things that go wrong with ML projects](https://www.conf42.com/Machine_Learning_2021_Karl_Weinmeister_10_Things_That_Go_Wrong_with_ML_Projects) at Conf42 Machine Learning 2021.
- Johannes Hotter on [greenfield and brownfield data labeling](https://www.conf42.com/Machine_Learning_2022_Johannes_Hotter_greenfield_brownfield_data_labeling), also at Conf42 Machine Learning 2022.
- Wojtek Kuberski on [detecting silent failures in ML models](https://www.conf42.com/Machine_Learning_2022_Wojtek_Kuberski_detect_silent_failures_ml_models), also at Conf42 Machine Learning 2022.

[Watch Aditi Ramaswamy and Anisha Biswaray's talk](https://www.conf42.com/Machine_Learning_2022_Aditi_Ramaswamy_Anisha_Biswaray_dont_waste_data)

[Watch the talk on YouTube](https://youtu.be/XU6FAULTibA).

## Watch the talk

[Don't Waste Data](https://www.conf42.com/Machine_Learning_2022_Aditi_Ramaswamy_Anisha_Biswaray_dont_waste_data) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
