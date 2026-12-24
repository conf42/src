# Streamlit lets data scientists skip the frontend ticket

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/streamlit-data-apps-without-a-frontend

In short: Steven Kolawole (SCITYLANA) at Conf42 Python 2021 on building data apps in plain Python with Streamlit, and where its convenience runs out

Steven Kolawole, a data scientist speaking from Lagos, Nigeria, made the case at Conf42 Python 2021 for Streamlit as the shortest path from a notebook to a shareable data app: a Python script with a few st. calls becomes an interactive web page, with no HTML, CSS, JavaScript or Flask in sight. His honest conclusion: it is superb for showing a model or an analysis quickly, and the wrong tool once you need custom layouts or real application features.

It is a beginner-friendly talk with a couple of live demos, and it closes with a cons list, which is more than most framework talks offer.

## What problem is Streamlit solving?

He describes the usual route from analysis to app. Explore in .ipynb files. Share notebooks if your audience can read them. For a wider audience, copy the functions into a .py file, wrap them in Flask, then build a frontend with HTML, CSS and JavaScript, likely plus a framework. In an organisation you hand a specification to the software engineering team instead, get a polished app a week or two later, and hear that the next update can happen in two or three months.

His pain points are relatable: the back and forth over specs, no way to ship your own updates, and the small matter that most data scientists are not designers. He jokes that he cannot tell blue from yellow and is bad at UI design. Most would rather spend the time on insights and models.

## How little code is a Streamlit app?

After pip install streamlit, running streamlit hello opens a gallery of demos in the browser, including an animated plot he says takes under 15 lines. Your own app is a hello.py that imports streamlit as st, run with streamlit run.

His best demo has a story behind it. His younger sister was starting out in data science and working through statistics and probability, so he built her a page where she could see the distributions she was studying. A title, a line of text, an st.selectbox offering normal or uniform, NumPy generating random samples, and st.line_chart drawing them. Switch the select box and the chart redraws.

> "It's quite amazing that we're able to come up with this little app in less than six lines of code."

Steven Kolawole said that at Conf42 Python 2021. Widgets such as checkboxes, select boxes, sliders and charts are ready-made methods, and Streamlit works with Plotly, Bokeh, pydeck, Matplotlib and seaborn, as well as pandas and scikit-learn.

## Real apps from the gallery

He tours the community gallery, with examples from NYC Uber ride-sharing data to computer vision and finance. Two examples stand out. Streamlit's own self-driving car demo runs semantic search over the Udacity self-driving car dataset and a real-time YOLO object detector in under 300 lines of code. A friend's Lagos apartment price estimator, built on property listing data, takes city, number of bedrooms, bathrooms and toilets, and whether you want an estate, then returns an estimated price and a range, in roughly 100 lines.

## Where does Streamlit stop being the answer?

His cons list:

- **The convenience-flexibility trade-off.** The UI is generated for you, so you cannot freely rearrange it, for example placing charts side by side as you like.
- **Upload size.** His slides cite a 50 MB maximum for data upload.
- **Limited support for video and animation.**
- **No complex app features.** User authentication, newsletter subscriptions or chatbots belong in Flask or Django.

His verdict is still positive. For an NLP model he wanted to check, he could spin up an app in under 30 minutes, against a Flask route that needs a frontend stack which can take months or years to master.

## Who should watch

Data scientists and ML engineers who want a demo or internal tool without filing a frontend request, and anyone new to Python data apps. If you already ship Streamlit apps, the cons list is a useful checklist to show your manager.

## Related Conf42 talks

- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- Peter Vidos on [reports with Streamlit and ipyvizzu](https://www.conf42.com/Python_2023_Peter_Vidos_reports_streamlit_ipyvizzu) at Conf42 Python 2023.
- Abdur-Rahmaan Janhangeer on [Shopyo, a Flask framework with Django-style structure](https://www.conf42.com/Python_2021_AbdurRahmaan_Janhangeer_shopyo_flask), also at Conf42 Python 2021.

[Watch Steven Kolawole's talk](https://www.conf42.com/Python_2021_Steven_Kolawole_Streamlit_DataApp_PyData_DevOps)

[Watch the talk on YouTube](https://youtu.be/IeVS8Y6wpKg).

## Watch the talk

[Streamlit: The Fastest Way to build Data Apps](https://www.conf42.com/Python_2021_Steven_Kolawole_Streamlit_DataApp_PyData_DevOps) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
