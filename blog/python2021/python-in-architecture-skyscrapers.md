# Python is how architects get skyscrapers out of drawing tools

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/python-in-architecture-skyscrapers

In short: Tadeh Hakopian (HMC Architects) at Conf42 Python 2021 on using Python with Dynamo, Rhino, Blender and Ladybug Tools to design buildings faster

A modern building ships with thousands of drawing sheets, and the architects producing them have quietly become Python programmers. At Conf42 Python 2021, [Tadeh Hakopian](https://www.conf42.com/Python_2021_Tadeh_Hakopian_Skyscraper_coding_architecture_blender_pythonweb_data_analysis__machine_l), Design Technology Manager at HMC Architects, toured the Python tools that let building architects script geometry, automate BIM models and run daylight and energy studies, and his one-line takeaway is that Python makes it possible.

It's a short showcase rather than a tutorial: lots of tools, a few snippets, and a strong pitch for open source in an industry built on proprietary suites.

## Architects and architects

He opens with the overlap between building architects and software architects: Christopher Alexander's pattern language, which influenced both. A pattern that has proved reliable can be reused at any scale without reinventing the process, and that's a design philosophy either kind of architect will recognise.

The problem is volume. Drawing, feedback and revision worked when a house needed about 20 drawing plans. Today's projects run to 2,000 or more 30x40-inch sheets. "Now you need thousands, literally thousands," Tadeh Hakopian said at Conf42 Python 2021. He calls the traditional process wasteful and limited, and it's why computational design, generating designs from inputs and parameters with a computer, has spread through the profession over the past decade.

## From diamonds to a twisting tower

The first examples are small. In Rhino and Grasshopper, a Python script places points in a diamond, joins them into planes, then repeats the shape into a curtain wall. "Just simple scripting has gone a long way," he said.

The bigger lever is building information modelling (BIM): a 3D model tied to a relational database that knows each wall's size and each floor's material, so the drawings carry the data. Revit is the largest BIM platform, and Autodesk's Dynamo add-in puts visual, low-code scripting on top of it. His tower workflow feeds in coordinates plus the levels and walls he wants and extrudes them through 100 levels into a full skyscraper, complete with elevations for the documentation set.

Dynamo was his gateway to programming, and its Python node, running IronPython, was his gateway to Python. One example takes a 100-foot rectangle, sets an origin and rotation axis, and loops through floors with a fixed rotation step to make a twisting tower. The visual graph can do it too, with more nodes and less fluency. He jokes the script is simple enough to teach a child.

The slides add pyRevit, an open-source rapid prototyping environment that lets people build Revit add-ins in Python instead of C# and the SDK. Since, by the slides' count, 90% of an architect's work is documents, that one matters for productivity.

## Open formats, open tools

Blender, open source and scriptable in Python, is gaining ground with designers. The BlenderBIM add-on writes Blender geometry out as IFC, the open BIM format, which Revit and Archicad can read, so a design can start in free tools and still land in the enterprise suite. In a few steps you go from massing to floor plans and sections. He calls that world candy.

## Daylight, energy and feedback from the finished building

Sustainable design gets the last section. Ladybug Tools, written in Python and runnable in any geometry engine (pip install lbt-ladybug), simulates sun and daylight inside the design environment, so you don't have to export to another package, and can lay out options to pick from. Honeybee, from the same developer, visualises daylight and energy analysis. On a tall tower, one floor's study often holds for every floor with the same orientation, shading aside.

After handover, Python collects metered energy data per floor and plots kilowatt-hours over time, so the team checks the building against the design instead of assuming it works. His vision for the future is Python as glue: XML, CSV, HTML and JSON from BIM and design models into pandas, then into analysis and Matplotlib charts, and out of the proprietary formats that used to box architects in.

## Who should watch

Architects, BIM managers and computational designers wondering where to start with Python, and software engineers curious how their language is used in building design. Developers looking for deep code will find a menu, not a meal. The credits slide, thanking pyRevit, Revit Python Wrapper, BlenderBIM and Ladybug Tools contributors, doubles as a reading list.

## Related Conf42 talks

- Paolo Melchiorre on [maps with GeoDjango and PostGIS](https://www.conf42.com/Python_2021_Paolo_Melchiorre_Django_Web_Development_Rest_APIs_Map_GeoDjango_SpatiaLite_SQLite_PostGI) at Conf42 Python 2021.
- Ivan Chiou on [virtual and physical worlds with ROS, Python and three.js](https://www.conf42.com/Python_2024_Ivan_Chiou_virtualphysical_ros_python_threejs) at Conf42 Python 2024.
- Andre Santos on [working smarter by automating repetitive tasks with Python](https://www.conf42.com/Python_2024_Andre_Santos_work_smarter_python_repetitive_tasks) at Conf42 Python 2024.

[Watch the talk on YouTube](https://youtu.be/z9JB98wHQJY).

## Watch the talk

[Programming your way up a Skyscraper - Coding in the Architecture Profession](https://www.conf42.com/Python_2021_Tadeh_Hakopian_Skyscraper_coding_architecture_blender_pythonweb_data_analysis__machine_l) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
