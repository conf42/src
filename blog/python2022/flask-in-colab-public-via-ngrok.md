# Run a Flask app inside Google Colab and share it through ngrok

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/flask-in-colab-public-via-ngrok

In short: Shweta Mishra (Tata Consultancy Services) at Conf42 Python 2022 on serving a Flask app from Google Colab with a public ngrok URL, no local setup

Colab gives you a free Python machine in the browser, but localhost on that machine is somebody else's localhost. At Conf42 Python 2022, Shweta Mishra, Software Developer at Tata Consultancy Services, shows the workaround in a short live-coded session: write the templates, start Flask in a thread inside the notebook, and punch a public URL through ngrok so you (and anyone you send the link to) can see the page.

It is a beginner talk and a short one. If you have never served a web page from a notebook, it is a tidy ten minutes; if you deploy Flask for a living, skip ahead to the related talks below.

## Why not just pip install Flask locally?

Her framing is setup cost. Shweta Mishra said at Conf42 Python 2022: "Flask is a python framework that allows you to build web application." The catch, in her words, is that using it locally means installing a pile of libraries and dependencies that take time and disk space. Google Colab, an online Jupyter notebook, already has Python ready, so the only missing piece is a way to reach the server.

## Templates live in a folder, even in a notebook

Flask's render_template looks for HTML in a templates directory, and Colab doesn't care that you're in a notebook. She creates the folder with a shell mkdir -p cell, then uses Colab's write-file cell magic to drop an index.html into it: a heading, a bit of inline CSS, nothing fancy. One typo in the cell magic (a missing percent sign) gets fixed live, which is the most honest moment in any notebook demo.

## Flask in a thread, ngrok in front

The Flask code itself is small. She imports os and threading so the server runs in a separate thread and doesn't block the notebook, installs an ngrok Python wrapper, and builds the app with a single route that renders index.html on port 5000. More routes (an about page, a home page) are just more decorated functions.

The ngrok part has the one gotcha worth knowing. ngrok used to work anonymously; by the time of the talk it wanted an authentication token from your ngrok account, pasted into the notebook before connecting. She also hits the other gotcha live: a token she had already used refused to work again, so she swapped in a fresh one.

## Two URLs come out

Run the cell and you get two addresses: the localhost URL, which only the Colab VM can open, and the ngrok URL, which anyone can. She notes the ngrok link stays reachable for about six hours, which is plenty for showing a prototype to a colleague and not a hosting plan. Without ngrok you would only get the localhost address, and nobody can see that but the VM.

## Who should watch

Students, data people who live in notebooks and want to show a quick HTML front end, and anyone who needs a throwaway shareable demo without a laptop setup. It is not about production Flask: no WSGI server, no deployment, no security.

## Related Conf42 talks

- JJ Asghar takes a simple Flask app to a real cluster in [Deploying a simple Python app to Kubernetes/OpenShift](https://www.conf42.com/Python_2022_JJ_Asghar_deploying_simple_app_kubernetes_openshift) at the same event.
- AbdurRahmaan Janhangeer on building on Flask with [Shopyo](https://www.conf42.com/Python_2021_AbdurRahmaan_Janhangeer_shopyo_flask) at Conf42 Python 2021.
- Anais Dotis-Georgiou builds an [IoT monitoring app with InfluxDB and Flask](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_iot_monitoring_app_influxdb_flask_edge_cloud_replication) at Conf42 Python 2023.

[Watch Shweta Mishra's talk](https://www.conf42.com/Python_2022_Shweta_Mishra_python_flask_api_google_colab)

[Watch the talk on YouTube](https://youtu.be/tlQsviAbBxk).

## Watch the talk

[Building Python Flask API in google colab](https://www.conf42.com/Python_2022_Shweta_Mishra_python_flask_api_google_colab) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
