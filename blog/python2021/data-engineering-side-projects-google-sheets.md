# Your first data pipeline can run on Google Sheets and a cron job

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/data-engineering-side-projects-google-sheets

In short: Hui Xiang Chua (Essence) at Conf42 Python 2021 on starting data engineering side projects with Python scraping, ETL into Google Sheets and Data Studio

You don't need a warehouse budget to practise data engineering; a free spreadsheet API and a scheduled script will do. At Conf42 Python 2021, [Hui Xiang Chua](https://www.conf42.com/Python_2021_Hui_Xiang_Chua_data_engineering_projects), Senior Analytics Manager at Essence in Singapore, showed two side projects built that way: a daily scraper that collected 1,680 Towards Data Science headlines into Google Sheets, and an image pipeline that produced the average face of each party's candidates in Singapore's 2020 general election.

It's a beginner-friendly, code-on-screen talk. Experienced data engineers will spot the shortcuts; that's rather the point.

## What does a data engineer actually do?

She frames the job as plumbing: pipelines that move data rather than liquid or gas, so data scientists and analysts get a consistent flow. At work her team pulls campaign data from advertising platforms through their APIs into a warehouse on Google Cloud Platform. The pattern is ETL, extract, transform, load, automated as much as possible to save time and keep things consistent and accurate. The transform step is where test records and junk get cleaned out. "So the data warehouse should be the place where there is a single source of truth and it should contain the most accurate data," Hui Xiang Chua said at Conf42 Python 2021.

For a side project with no budget, her suggestion is to swap the warehouse for Google Sheets (the API is free) and the BI tool for Google Data Studio (also free).

## Use case one: scraping a Medium publication every day

The target is Towards Data Science: author, recency and post title for every new article, plus a timestamp column for when the script ran. The stack is Beautiful Soup and Selenium for scraping, NumPy and pandas for transformation, and gspread with gspread-dataframe to write to the sheet. She walks through the Google API setup, the downloaded JSON credentials file and the spreadsheet scope, and flags authentication as the step that makes or breaks the whole thing. Without it, nothing is automated.

The scraping is where the real-world mess shows:

- **The page only loads about ten articles**, so Selenium clicks Show more 20 times, with a two-second sleep between clicks to look less like a bot (which, she admits, it is).
- **The text under the a tags is noisy**, with image captions mixed in. The pattern she found: three blank elements between posts. The script finds runs of three identical elements and takes the fields after them.
- **When a caption sneaks in first**, the title shifts position. Captions are under 20 characters, so an if-else on length picks the right line.
- **Overlap between days** is handled by appending to the existing sheet data and dropping duplicates on author and title in pandas.

Scheduling is plain Windows Task Scheduler pointing at the virtualenv's Python and the script. Her honest assessment of the output is roughly 90 to 95% clean data, with outliers left for manual fixes. Over six weeks the sheet collected 1,680 articles, enough to start text mining for the hottest topics in data science, and Data Studio put a friendlier interface on top.

## Use case two: ELT, and an average face

The second project flips the order to extract, load, transform, which she relates to data lakes, while noting that in her own work it's ETL most of the time. The source is The Straits Times' interactive page of GE2020 candidates. Selenium runs headless with the GPU disabled so the scrolling page loads fully, Beautiful Soup collects the img tags, a bit of trial and error finds where the candidate photos start and end in the list, blank alt texts are skipped, and each image is saved with the candidate's name and the extension taken from the URL. The transform is an open-source face-averaging library from GitHub, run once per party with at least ten candidates. She credits the wonders of open source for making it quick.

## The order she recommends

Start from the analysis you or your data science team want to do, work out what data that needs, then write the Python that automates the ETL or ELT. She covers more of this on her blog, Data Double Confirm.

## Who should watch

Analysts and data scientists who want a portfolio project that proves they can feed their own models, and students looking for a first pipeline. Production data engineers can skip it, or send it to the intern.

## Related Conf42 talks

- Fabien Vauchelles on [live-coding anti-ban web scraping](https://www.conf42.com/JavaScript_2024_Fabien_Vauchelles_23_livecoding_antiban_webscraping) at Conf42 JavaScript 2024.
- Steven Kolawole on [data apps with Streamlit](https://www.conf42.com/Python_2021_Steven_Kolawole_Streamlit_DataApp_PyData_DevOps) at Conf42 Python 2021.
- Tamara Janina Fingerlin on [Apache Airflow pipeline frameworks](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines) at Conf42 Python 2024, for when the cron job grows up.

[Watch the talk on YouTube](https://youtu.be/JsiwcZkH75c).

## Watch the talk

[Beginning your own data engineering projects](https://www.conf42.com/Python_2021_Hui_Xiang_Chua_data_engineering_projects) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
