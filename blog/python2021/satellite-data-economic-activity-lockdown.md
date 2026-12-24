# Counting trucks from orbit to measure a lockdown's economic cost

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/satellite-data-economic-activity-lockdown

In short: Aakash Gupta (ThinkEvolve Consulting) at Conf42 Python 2021 on measuring economic activity from open satellite data via NO2, truck counts and surface water

Economists struggle to see a policy's impact on the ground; satellites see it from orbit. At Conf42 Python 2021, [Aakash Gupta](https://www.conf42.com/Python_2021_Aakash_Gupta_Abha_Porwal__Apsal_K_earth_observations_measuring_economic_indicators), CEO and co-founder of ThinkEvolve Consulting, and interns Abha Porwal and Apsal K showed how open Earth observation data and Python can stand in for economic indicators: NO2 over industrial belts, trucks counted on highways from 10-metre Sentinel-2 pixels, and surface water measured with Google Earth Engine.

It's three talks in one: a survey of proxies, then two hands-on Python projects, then a refreshingly long list of everything that can go wrong.

## Which signals from space track the economy?

Gupta's list of proxies: air pollution over industrial belts, water quality, ESG signals such as deforestation and mangrove loss, surface water levels, and vehicle density on highways and at airports. The hypothesis is simple. "Measuring pollution can be a very good measure of identifying ongoing economic activity," Aakash Gupta said at Conf42 Python 2021.

The headline example uses Sentinel-5P NO2 composites of the Indian subcontinent. April 2019 shows red over the Delhi belt, the leather and tanning areas south of Varanasi, the steel and coal region around Jamshedpur, Mumbai, Gujarat, Hyderabad and Karachi. April 2020, after India's strict late-March lockdown, shows a sharp drop. The team saw the same in Germany and Wuhan, and no such effect where lockdowns were loosely enforced.

The rest of the tour moves fast: clearer, less turbid Venice canals once the boats stopped; a floating algae index over Lake Victoria from Sentinel-2 L2A; synthetic aperture radar, which sees through cloud, to track field-hospital construction in Spain and Wuhan; a Planet hackathon app built in 2020 to flag Amazon logging in near real time; and car and aircraft counts from 30-centimetre imagery with open-source detectors covering more than 60 vehicle classes, or Picterra if you prefer low-code.

## Counting trucks with pixels too big to see them

Very-high-resolution imagery costs money, and at Sentinel-2's 10 metres you can't see a car. Abha Porwal's project uses a quirk of the sensor instead. Sentinel-2's detectors sit in two parallel arrays, so each band sees a pixel at a slightly different moment. A moving truck lands in a different place in each band, which leaves a rainbow-like smear in RGB.

The pipeline is all Python:

- **xcube**, which serves Earth observation data as an analysis-ready cube on top of xarray, Zarr and Dask, plus the xcube_sh plugin to pull cubes from Sentinel Hub on the fly.
- **An OpenStreetMap road mask** built with the Overpass API from highway and motorway tags, for a bounding box around Visakhapatnam.
- **Six bands** (B02, B03, B04, B08, B11 and the SCL scene classification), with NDVI, NDWI and NDSI masks to remove vegetation, water and snow.
- **Thresholds on the blue-green and blue-red ratios**, since the moving-object signature is a pixel where blue beats green and red. Each truck shows up as one to three pixels.

One date in June produced 195 trucks for the region, and comparing 2019 with 2020 put the lockdown drop at up to 26%. She is upfront that counts are approximate at 10 metres and that clouds decide which dates you can use. The output is a relative truck density, not a census.

## Measuring water with Earth Engine

Apsal K uses Google Earth Engine through its Python API and geemap, the Jupyter-friendly wrapper. Draw a rectangle on the map, compute NDWI from Landsat 8's bands 3 and 6, count pixels above a threshold (conventionally 0.2 or 0.3) and multiply by pixel area to get surface water, plotted from January to May. Counting water bodies goes through OpenCV and scikit-learn: grayscale, smooth, threshold, then connected component analysis, keeping blobs above a minimum size. NDWI overestimates near built-up land, and small or oddly shaped ponds slip through.

## What breaks with open satellite data?

Gupta's closing list is worth the watch on its own. Revisit gaps mean you may get no image for your period, especially in remote areas. Ageing sensors produce bad data, so you need anomaly detection. Cloud cover makes optical imagery hard over equatorial belts and rainforests such as Indonesia, Myanmar and Cambodia. "You may notice a large gap during revisit times and you may not get an image for the period of interest," he warned. Commercial providers prioritise industrial and urban areas, and local law matters: in India, imagery finer than 50 centimetres goes through the national remote sensing agency, and defence sites must be blurred.

## Who should watch

Data scientists curious about geospatial work, economists and analysts looking for alternative data, and Python developers who want a tour of xcube and Earth Engine. No remote sensing background needed, though it helps to know what a spectral band is.

## Related Conf42 talks

- Paolo Melchiorre on [maps with GeoDjango and PostGIS](https://www.conf42.com/Python_2021_Paolo_Melchiorre_Django_Web_Development_Rest_APIs_Map_GeoDjango_SpatiaLite_SQLite_PostGI) at Conf42 Python 2021.
- Alex Smolyak on [data science for wastewater intelligence](https://www.conf42.com/Python_2023_Alex_Smolyak_data_science_machine_learning_wastewater_intelligence) at Conf42 Python 2023, another unusual sensor for measuring a pandemic.
- Kalyan Prasad on [financial network analysis](https://www.conf42.com/Python_2022_Kalyan_Prasad_financial_network_analysis) at Conf42 Python 2022.

[Watch the talk on YouTube](https://youtu.be/iGTMpcNhjsE).

## Watch the talk

[Using Open Earth Observations for measuring economic indicators](https://www.conf42.com/Python_2021_Aakash_Gupta_Abha_Porwal__Apsal_K_earth_observations_measuring_economic_indicators) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
