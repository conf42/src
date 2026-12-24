# DataSense, a free Streamlit app for analysis without a Power BI login

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/streamlit-eda-tool-for-beginners

In short: At Conf42 Python 2025, data scientist Daniel Emakporuena demos DataSense, a Streamlit and Plotly tool that gives beginners EDA and dashboards without an account.

Daniel Emakporuena, a data scientist who mentors people starting out in data and programming, built his own analysis tool because his students couldn't get into Power BI without an organisation email. At Conf42 Python 2025 he demoed DataSense, a Streamlit app written entirely in Python and hosted for free on Streamlit Cloud: upload a file, get descriptive statistics, click through exploratory charts and assemble a dashboard, no account needed.

It is a beginner-focused talk and a live demo of one app, which is exactly what it says on the tin.

## The problem is friction, not features

Daniel's complaint about the big BI tools is less about what they can do and more about how they treat newcomers. You need a work login to start. You drag a column onto an axis and get an error without being told why it was the wrong column. You often end up on a course just to learn the interface.

DataSense is his answer: a short path from data in to chart out, with guard rails.

## What the app does

The data page takes CSV, JSON or Excel uploads, or offers sample data sets: a set of fire incident records by region of England and an employee data set. Loading one shows the equivalent of `df.head()`, the column types and null counts from `df.info()`, the row and column counts (44 rows and 8 columns for the fire data) and `df.describe()` output with mean, standard deviation and percentiles.

From there you choose between an automated exploratory analysis page and a dashboard builder.

## Guard rails beat error messages

The dashboard builder is where the design thinking shows. Charts are built with Plotly, which Daniel prefers for its interactivity over Matplotlib, and each chart type only offers columns that make sense for it. An area chart won't let you pick two text columns, and scatter plots ask for two numeric ones. Non-numeric fields simply aren't in the dropdowns where they'd break the chart.

He walks through area, pie, scatter, bar and histogram charts. The histogram lets you change the bin count and add a KDE line, which he uses to show how outliers in the burnt-area column skew the distribution compared with the incident counts. Every chart can be zoomed, inspected point by point and downloaded as an image for slides. The number of charts on the dashboard is a parameter you can raise or lower.

## How it's built

The code tour is short and readable: a `data.py` for upload and summaries, an exploratory analysis module, an error handler so users don't hit raw tracebacks, and `visualization.py` for the charts. The EDA side uses Matplotlib with Seaborn for styling; the dashboard uses Plotly Express and Plotly graph objects. A bit of custom CSS styles the pages, and he admits CSS isn't his strong point. The repo is public and he invites forks and pull requests.

One honest trade-off he mentions: because it runs on free Streamlit hosting, the app can take a few seconds to load.

## Who should watch

Mentors and teachers looking for a free, login-free tool for students, and Python developers who want to see how far Streamlit plus Pandas plus Plotly goes for a self-serve analytics app. Experienced analysts won't find new techniques, but the column-filtering idea is worth stealing for any internal tool.

## Related Conf42 talks

- [Steven Kolawole: Streamlit: The Fastest Way to build Data Apps](https://www.conf42.com/Python_2021_Steven_Kolawole_Streamlit_DataApp_PyData_DevOps), the framework introduction.
- [Peter Vidos on interactive, animated reports in Streamlit with ipyvizzu](https://www.conf42.com/Python_2023_Peter_Vidos_reports_streamlit_ipyvizzu), another way to let users explore.
- [Matt Harrison: Idiomatic Pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas), for the Pandas code behind apps like this.

[Watch Daniel Emakporuena's talk](https://www.conf42.com/Python_2025_Daniel_Emakporuena_data_analysis_streamlit)

[Watch the talk on YouTube](https://youtu.be/gSmz4xW-x3w).

## Watch the talk

[Data Analysis with Streamlit](https://www.conf42.com/Python_2025_Daniel_Emakporuena_data_analysis_streamlit) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
