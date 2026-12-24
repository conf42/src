# If you copy-paste the same field 1,000 times, write a Python bot

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/python-bots-for-copy-paste-work

In short: Andre Santos (Bookeepers Solutions) at Conf42 Python 2024 on RPA with Python, with a live bot that looks up codes in a desktop app and fills Excel.

Somewhere in your company, someone is copying a code from a spreadsheet into a desktop app, copying the answer back, and doing it again. At Conf42 Python 2024, Andre Santos, Python Developer at Bookeepers Solutions, gave a short introduction to robotic process automation (RPA) with Python and then let a bot do exactly that job on screen, one row at a time, while nobody touched the keyboard.

He has been writing Python for more than five years and RPA for more than two, at a Brazilian company that provides accounting and tax services. Andre Santos said at Conf42 Python 2024: "My job here is to help my colleagues to reduce their time spent on repetitive tasks." That is the whole talk in one sentence, and a job description more engineers could borrow.

Set expectations accordingly: this is a brief, beginner-level talk, half slides and half demo. If you've already scripted a GUI with PyAutoGUI, you know the territory; if you haven't, it's a quick way to see what's possible.

## What is RPA, and why Python?

RPA is the use of software to handle repetitive tasks so people can spend their time on more complex work. It works against whatever systems a company already has, whether that's an ERP such as SAP, an internal tool or a web application. His case for Python is the usual trio: a simple syntax, a broad set of libraries, and a large community that has probably already solved your problem.

The benefits he lists are time, fewer human errors and lower operating costs, delivered three ways: automated end-to-end workflows, automatic extraction and entry of data, and faster, consistent execution. His examples by industry: transaction processing, report generation and compliance tasks in finance; patient records, appointment scheduling and billing in healthcare; inventory, order processing and customer data validation in retail.

## A worked example: invoices that arrive by email

The case study is familiar to anyone near an accounts payable team. Invoices arrive by email every day. Someone opens each PDF, pulls out the invoice number, the date and the total, and types them into the accounting system or a spreadsheet. A Python bot can watch the inbox, open the PDF attachment from the right sender, run OCR to extract the fields and save them wherever they need to go.

For building such bots he points to PyAutoGUI, Selenium, Keyboard, NumPy and pandas, among others: PyAutoGUI and Keyboard for driving desktop interfaces, Selenium for browsers, and the data libraries for whatever comes back.

## The demo: a desktop app, an Excel file and a bot

The live task is deliberately mundane. A spreadsheet holds a list of codes. For each one, he has to open a search screen in a desktop application, paste the code, run the search, copy the description that comes back and paste it into the spreadsheet next to the code. He does the first two by hand so you feel it. "So here I have five codes but imagine if I have 100 codes, 1000 codes, and to do this again and again and again and again," he said.

Then the Python version: it imports the Excel file, opens the desktop application, queries one code at a time, extracts the description and writes it back into the workbook. You watch the cursor search, copy and save, row after row, until every description is filled in. "That's saving my time. That's the real benefit," he said, which is the RPA business case without a slide.

## What comes next for Python RPA?

His closing slide looks ahead to deeper AI integration for more intelligent automation, and back to the people: bots take over the repetitive work so employees can focus on the initiatives that grow the business.

## Who should watch

People in finance, operations or back-office teams who know a little Python and suspect half their week could be scripted, and developers who get asked to help them. Experienced automation engineers can skip it; the value here is seeing how little code a useful bot needs.

## Related Conf42 talks

- Doug Sillars on [automating CloudOps so you spend less time on operations](https://www.conf42.com/Python_2023_Doug_Sillars_automate_cloudops_operations).
- Dmitry Vinnik on [modern web testing beyond Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium).
- Tom Levy on [running SQL over large CSV files with Polars](https://www.conf42.com/Python_2024_Tom_Levy_data_refinement_sql_csv), for when the spreadsheet gets too big for Excel.

[Watch Andre Santos's talk](https://www.conf42.com/Python_2024_Andre_Santos_work_smarter_python_repetitive_tasks)

[Watch the talk on YouTube](https://youtu.be/LsnHzFmhDPk).

## Watch the talk

[Don't work harder anymore; work smarter! How Python can handle and help you with repetitive tasks!](https://www.conf42.com/Python_2024_Andre_Santos_work_smarter_python_repetitive_tasks) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
