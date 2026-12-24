# Your pandas dates are strings until you tell pandas otherwise

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/pandas-dates-are-strings-until-you-ask

In short: Reuven M. Lerner (Lerner Consulting) at Conf42 Python 2021 on timestamps, timedeltas, the dt accessor and resampling in pandas, live in Jupyter

Reuven M. Lerner, full-time Python trainer at Lerner Consulting, spent his Conf42 Python 2021 talk with no slides at all, typing straight into a Jupyter notebook to show how pandas handles dates and times. The takeaway: once your date columns are real datetime64 values instead of strings, pandas turns into a time series tool, and a 10,000-row sample of 2015 New York taxi rides gives up its secrets (and its data quality problems) in a few lines.

It is a hands-on tutorial, and a good one to watch with your own notebook open.

## A point in time is not a length of time

He opens with the distinction that took him, by his own admission, a long time to internalise. A timestamp is a specific moment that never repeats. A timedelta is a span. Move a 1pm-2pm meeting back half an hour and both timestamps change, but the one-hour interval stays the same. In plain Python, subtracting one datetime from another gives you a timedelta, stored internally as days, seconds and microseconds.

Pandas has both concepts, and the rest of the talk builds on them.

## Why does df.info() say object?

Load the taxi CSV with read_csv and the pickup and drop-off columns come back as object, which in practice means strings. Pandas reliably guesses integers and floats and gives up on everything else. The fix is the parse_dates argument, after which df.info() reports 64-bit datetimes down to the nanosecond. He also points at the knobs you need when dates are ambiguous: is 1/2/2021 the first of February or the second of January? Set dayfirst=True for European-style dates, or hand date_parser a custom function.

## The dt accessor, and a dataset that lies

With real datetimes you get the dt accessor, the date-flavoured sibling of str. It gives you hour, day of week, month, year, leap years and quarter ends. Why quarter ends? Because pandas grew up at an investment firm, where Wes McKinney wanted Python to do what finance people did in Excel.

The best moment comes from running value_counts on the pickup hour. The sample is wildly lopsided, with lots of 11am trips and a handful at 4pm, so any conclusion about when New Yorkers ride is suspect. That is an honest lesson tucked inside a syntax tutorial.

> "If you're trying to make any sorts of assertions based on this data, they're probably going to be fundamentally flawed"

Reuven M. Lerner said that at Conf42 Python 2021, before computing Monday versus Sunday fares anyway and immediately doubting the result.

## Timedeltas you can compare with strings

Subtract pickup from drop-off and you get a trip_time column of timedeltas. Pandas will compare those against strings like 1 hour or 1 minute, converting them for you. The results are a data cleaning checklist on their own: 84 of the 10,000 rides took under a minute, a few took under a second, and one lasted twelve and a half hours, covered about one mile and cost about $11. Either the traffic was spectacularly bad, or the data is not to be trusted.

## Make time the index, then resample

The last act sets the pickup time as the index, which makes the frame a time series. He reassigns the result rather than using inplace=True, following the pandas core developers' advice. Then partial string indexing does the heavy lifting. A full timestamp matches the three trips that started at exactly 11:19:29 on 2 June 2015. Drop the seconds and you get 146 trips in that minute. Slices of timestamps include both ends, unlike integer slices.

Finally, resample('1H') buckets everything from the earliest to the latest timestamp into hourly windows, empty ones included, so a dropna is often the next call. Swap in any interval and any aggregation (min, max, mean, standard deviation, count) and you have the core of most time series reports.

## Who should watch

Analysts and engineers who already use pandas for numbers and text but convert dates by hand, or not at all. If you already resample in your sleep, skip ahead to the taxi outliers for the laughs.

## Related Conf42 talks

- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas), also at Conf42 Python 2021.
- Anais Dotis-Georgiou on [time series database application architecture](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_time_series_database_application_architecture) at Conf42 Python 2023.
- Pawel Skrzypek and Anna Warno on [time series forecasting methods](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) at Conf42 Machine Learning 2021.

[Watch Reuven M. Lerner's talk](https://www.conf42.com/Python_2021_Reuven_M_Lerner_dates_times_pandas)

[Watch the talk on YouTube](https://youtu.be/r66vRCWpWoM).

## Watch the talk

[Working with dates and times in Pandas](https://www.conf42.com/Python_2021_Reuven_M_Lerner_dates_times_pandas) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
