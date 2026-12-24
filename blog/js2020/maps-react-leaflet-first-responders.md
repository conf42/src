# A useful map is a static site with good tiles, and Leaflet does the rest

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/maps-react-leaflet-first-responders

In short: Colby Fayock (Element 84) at Conf42 JavaScript 2020 on building impactful maps with Leaflet, React and the JAMstack, from road trips to wildfire response

A mapping app is a JAMstack app that happens to have a very large background image. That's the core of Colby Fayock's talk at Conf42 JavaScript 2020: the Front End Developer at Element 84 shows that the same few lines of Leaflet behind a summer road trip demo also power a disaster-response tool for wildfire crews, and that none of it is as scary as GIS jargon makes it sound.

## Why should a front-end developer care about maps?

Fayock opens with everyday Google Maps (coffee, transit, a four-hour drive that never takes four hours), then asks where the data comes from. Scientists and analysts, Street View cars, and satellites: ESA's CryoSat measuring ice thickness, NASA's MODIS Terra covering every point on Earth every one to two days. Then OpenStreetMap, where millions of volunteers map features, Apple fills gaps where commercial data isn't available, Lyft contributes back, and humanitarian mappers mark refugee camps on the border of South Sudan and Ethiopia.

The examples that follow are the ones that justify the talk title: NASA Worldview tracking Cyclone Idai, which affected close to 2.2 million people in eastern Africa, NASA FIRMS showing active fires in California, and the Johns Hopkins COVID-19 case map. "Maps are literally giving people tools to save the world," Colby Fayock said at Conf42 JavaScript 2020.

## How does a web map actually work?

His framing: JavaScript is the mapping library, the APIs are the imagery and data you layer on, and the markup is the static HTML you compile down to. Leaflet is the library of choice. A map instance mounts on a div by id, you set a view with latitude, longitude and a zoom level, add a tile layer from an endpoint URL with an attribution, and drop a marker with a bound popup. React Leaflet wraps the same pieces as components (map, tile layer, marker, popup), and Angular and Vue have their own flavours.

For the data, he has a memorable model. "When dealing with maps, I like to think of a poorly drawn cake," he said at Conf42 JavaScript 2020. The base map is the cake, overlays such as high-resolution patches or a population heat map are the icing, and your data is the sprinkles: points for active fires, polygons for fire boundaries or evacuation zones.

The base map is cut into tiles because the whole globe could run past a gigabyte, and a user only ever looks at a fraction of it. The endpoint scheme of zoom, x and y is common enough that you can swap NASA imagery for OpenStreetMap by changing a URL. Some data is free (NASA publishes plenty of tile endpoints), some isn't: DigitalGlobe's open data program covers disaster areas, the rest is a paid product.

Compiling is the short part. Create React App or Gatsby outputs HTML, CSS and JavaScript, and from there it's object storage: an S3 bucket or Azure's equivalent.

## What does this look like when lives are on the line?

The serious demo is FilmDrop, Element 84's interface for first responders, shown on the Australian bushfires and California's 2018 Camp Fire. After talking to people in the field, the team set a usability target with no wiggle room. "We determined that we need to get this thing to a point where an operator can understand it in less than 15 minutes," Fayock said at Conf42 JavaScript 2020. Granular controls lose to a single toggle between active fire points and burn boundaries over satellite or street imagery.

Two details stand out for anyone who builds web apps. Reports, such as a missing person, are stored locally in the browser and synced to the cloud once connectivity returns. And drone imagery captured on site can be uploaded to an AWS Snowball Edge, which he calls a cloud in a box, processed in the field and shown as a fresh layer. No cell service, a drone and a grey box, and the crew can see which areas are no longer safe.

## And the fun version?

The lighter demo maps a 2015 road trip along the US east coast (ignore the stray lines to Las Vegas; they flew that part). Locations go into structured data, get mapped into GeoJSON twice (once as points, once as two-point lines), and are added to the map with a Leaflet GeoJSON layer. The map fits itself to the data's bounds, and a point-to-layer function turns each point into a marker with a custom HTML popup and a photo.

Both the road trip app and a plain Leaflet setup ship as Gatsby starters, spun up with the Gatsby CLI and deployable straight to Netlify, plus tutorials for a travel bucket list and a COVID-19 stats dashboard.

## Who should watch

React and JavaScript developers who have never touched a map and assume they need a GIS degree to start. It's an introduction, code-light and example-heavy, and the FilmDrop section is a good case study in designing for users with no time to learn your UI. Leaflet veterans can skip to FilmDrop.

## Related Conf42 talks

- Francesco Leardini on [offline web apps](https://www.conf42.com/JavaScript_2020_Francesco_Leardini_offline_web_apps) at Conf42 JavaScript 2020, a natural follow-up to FilmDrop's sync-later reports.
- Juan Felipe Gomez on [CMS, the JAMstack and web development](https://www.conf42.com/JavaScript_2023_Juan_Felipe_Gomez_cms_jamstack_innovation_web_dev) at Conf42 JavaScript 2023.
- Colby Fayock again, on [scaling WordPress with Next.js](https://www.conf42.com/JavaScript_2021_Colby_Fayock_Scaling_WordPress_Nextjs) at Conf42 JavaScript 2021.

[Watch Colby Fayock's talk](https://www.conf42.com/JavaScript_2020_Colby_Fayock_maps_impact_react_jamstack)

[Watch the talk on YouTube](https://youtu.be/zXcUTZsfT9s).

## Watch the talk

[Building Maps with Impact on React and the JAMstack](https://www.conf42.com/JavaScript_2020_Colby_Fayock_maps_impact_react_jamstack) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
