# Rolling your own canvas charts for sensor data, outliers included

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/custom-canvas-charts-sensor-data

In short: Renaldi Gondosubroto (Gres Studio) at Conf42 JavaScript 2020 on building a custom canvas graphics library that rescales itself for live sensor data

Your temperature chart is scaled for 20 to 30 degrees, and a sensor reports 100. Do you squash the real data into a flat line, or clip the spike? At Conf42 JavaScript 2020, [Renaldi Gondosubroto](https://www.conf42.com/JavaScript_2020_Renaldi_Gondosubroto_custom_graphics_library), founder of Gres Studio, walked through the small canvas graphics library he wrote to plot his own sensor readings, and the answer he built in: an axis that widens for the outlier and quietly shrinks back once the spike scrolls off the chart.

It's a code walkthrough of one real project rather than a framework pitch, and a useful look at what a chart library actually has to do underneath Chart.js.

## Custom doesn't mean dependency-free

He opens with what to aim for: visuals people can read at a glance, and a reason to exist. If the standard canvas API or an existing library already does the job, why write a new one? Then a caveat that saves a lot of yak shaving. Building your own library does not mean refusing other libraries, because "reusability is a very important part of software development," Renaldi Gondosubroto said at Conf42 JavaScript 2020. He names Chart.js, CanvasJS and Two.js as fair game. His own project uses jQuery and the canvas API.

## A four-point checklist before writing code

His personal guideline has four parts:

- **Aim**: why the library exists and which problem it solves.
- **Information**: what you're plotting. Temperature, particulate matter and HTTP error counts all have different ranges, thresholds and units.
- **Resilience**: how the chart copes when the data stretches past the thresholds you planned for.
- **Structure**: bar, line or something else, chosen so people can interpret the data.

## How the library is put together

The use case: devices send readings to ThingSpeak, a cloud IoT platform, and his website pulls them back down to draw eight graphs, one per sensor field. The code follows four steps.

1. **Initialise variables**: a state flag for whether the charts have been drawn, step sizes, and per-graph y-min, y-max and y-step values (eight of each), plus the averaging period, the device's sending period, a time zone and the ThingSpeak channel URL.
2. **Web functions**: a classic XMLHttpRequest getter with an ActiveXObject fallback for older Internet Explorer, and functions that fetch the latest data or poll on a period.
3. **Core drawing functions**: canvas setup, background grid lines, axes and y-scale labels; a function that averages readings into time buckets and plots each average as a small red circle; time-axis labels every two hours, adjusted for the time zone.
4. **Execute**: an Ajax ready-state handler that stores the historical feed in localStorage on first load, then polls every 120,000 milliseconds (two minutes), appending only entries newer than the latest stored ID.

Averaging readings per period does double duty: it smooths noise and keeps a single wild sample from dominating the plot.

## Resilience is the interesting part

The y-axis labels are computed from the gap between the current maximum and minimum, not hard-coded. When a new value lands above y-max or below y-min, a loop widens the range a step at a time and the labels redraw. Because the chart is a window over a fixed period, data keeps moving left. The outlier stays visible for a while, and once it falls off the edge the range shrinks back to 20 to 30. Nothing gets dropped silently, which matters if that spike is the reading someone needs to analyse later.

There's also a table view of the same data, rebuilt from localStorage with one column per field, which uses the same min and max checks.

## What he wants you to take away

"It's not hard to make your own libraries," he said in his wrap-up, with the condition that you know what you're making and why. Use dependencies, experiment a lot, and if you plan to share the library in open source, write it so others can read it. He admits he is still working on making his own more efficient.

## Who should watch

Developers who have only ever used chart libraries and want to see the moving parts: axes, scaling, polling and time labels drawn by hand on a canvas. IoT hobbyists plotting their own sensors will get the most out of it. If you just need a line chart by Friday, use Chart.js; this talk explains what it's doing for you.

## Related Conf42 talks

- Victor Lebrun on [pixel transformations with canvas](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation), at the same event.
- Gaurab Patra and Bhagyajit Jagdev on [data analytics in the browser with AlaSQL.js](https://www.conf42.com/JavaScript_2022_Gaurab_Patra_Bhagyajit_Jagdev_data_analytics_browser_alasqljs).
- Michael Wehar on [algorithmically generated visual designs](https://www.conf42.com/JavaScript_2022_Michael_Wehar_algorithmically_generated_visual_designs).

[Watch Renaldi Gondosubroto's talk](https://www.conf42.com/JavaScript_2020_Renaldi_Gondosubroto_custom_graphics_library)

[Watch the talk on YouTube](https://youtu.be/96AIQuiffbI).

## Watch the talk

[Using Our Own Custom Graphics Library to Show Them Analytics!](https://www.conf42.com/JavaScript_2020_Renaldi_Gondosubroto_custom_graphics_library) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
