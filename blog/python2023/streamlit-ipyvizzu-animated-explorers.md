# Animated charts let business users explore data without getting lost

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/streamlit-ipyvizzu-animated-explorers

In short: Peter Vidos (Vizzu) at Conf42 Python 2023 on building animated, two-way interactive Streamlit explorers with ipyvizzu and a few lines of Python

Most dashboards answer one question and then make you squint at a new chart for the next one. At Conf42 Python 2023, Peter Vidos, Founder and CEO of Vizzu, shows the alternative his team built: ipyvizzu, an open-source charting tool that morphs one chart into the next with animation, now running inside Streamlit through a two-way component. His argument is that animation keeps people oriented, so non-technical users can explore a dataset on their own.

This is a demo-heavy talk by the tool's creator, and it was the first public showing of the Streamlit integration.

## How does ipyvizzu work?

Vizzu's core engine is written in C++ and compiled to WebAssembly for the browser. It started as an in-house tool, became an open-source JavaScript library in September 2021, and then reached data scientists as ipyvizzu, an extension for Jupyter and similar notebooks. ipyvizzu-story, a presentation layer for building animated slide-style stories in a notebook, followed at EuroPython.

The whole API is essentially one method. `animate` takes the data, the chart configuration and the style, plus optional animation options. Call it once and you get a chart; call it again and ipyvizzu morphs the first chart into the second. It remembers the previous state, so each call only says what changes.

## Titanic, one call at a time

The first notebook demo uses the Titanic dataset loaded with pandas. A bar chart of passenger count by sex gets the survived category added to the x axis and the colour channel, and the bars split into stacked bars. Move survived to the y axis and it becomes a grouped bar chart. Switch the geometry to circles, map the count to marker size, flip to polar coordinates: each step animates from the last.

A second notebook on music-format revenue uses presets instead of raw channels (a grouped bar chart, a split column chart, a stream graph), a custom colour palette, US short-scale number formatting, and an event handler that only labels years divisible by five. Filtering down to vinyl and streaming reads like zooming in, which is his point: since every transition is animated, nobody needs it explained. Peter Vidos said at Conf42 Python 2023 that the stream graph is the phase "my wife calls when the elephants kiss."

## What the Streamlit component adds

The streamlit-vizzu component was built by Zachary Blackwood, a senior data scientist at Streamlit, and is installable from pip. It is bi-directional: Streamlit widgets drive the chart configuration, and clicks on chart markers send data back to the app. The repo ships five sample apps:

- A minimal app where a Swap checkbox flips the axes and a click reports the value of the clicked bar.
- The music revenue data with a year slider and tooltips, a controllable cousin of the racing bar chart.
- A drill-down in about 45 lines: click a marker, the chart filters to that category and swaps the x axis; click elsewhere to go back.
- A sales explorer with four products and four regions, where radio buttons, a multiselect and a colour picker switch between sales and revenue, sort, filter, and change coordinates, and the title updates as items are removed.
- A larger music-history explorer with a year range slider, inflation adjustment and a sidebar of options.

One practical tip from the code: the animation delay defaults to about a second, so for an interactive explorer he sets it to 0.1 to make the chart feel responsive.

## Who should watch

Data scientists and analysts who build Streamlit apps for business stakeholders and want those users to explore rather than file requests for another chart. The demos are concrete and the code is shown next to each app. The live demo also hits a transition glitch, which he owns cheerfully, so expect the occasional rough edge in what was then a fresh integration.

## Related Conf42 talks

- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Apache Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- Steven Kolawole on [building data apps with Streamlit](https://www.conf42.com/Python_2021_Steven_Kolawole_Streamlit_DataApp_PyData_DevOps) at Conf42 Python 2021.
- Tadeh Hakopian on [information visualization for digital twins](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins) at Conf42 IoT 2023.

[Watch Peter Vidos's talk](https://www.conf42.com/Python_2023_Peter_Vidos_reports_streamlit_ipyvizzu)

[Watch the talk on YouTube](https://youtu.be/mvImyJ1ttN8).

## Watch the talk

[Let them explore! Building interactive, animated reports in Streamlit with ipyvizzu & a few lines of Python](https://www.conf42.com/Python_2023_Peter_Vidos_reports_streamlit_ipyvizzu) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
