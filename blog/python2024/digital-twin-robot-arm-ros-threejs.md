# A digital twin for a six-axis robot arm, from Three.js to C#

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/digital-twin-robot-arm-ros-threejs

In short: Ivan Chiou (PAIA) at Conf42 Python 2024 on syncing a browser-based Three.js robot arm with a physical one through ROS, rosbridge, Python and WebRTC

Robot arms are expensive to share among a class of students, and expensive to crash. At Conf42 Python 2024, Ivan Chiou, Senior Technical Manager at PAIA, walks through DigitalTwins, an educational system built so university students can manipulate a six-axis robotic arm from a web page, with a Three.js model in the browser and the real arm moving in sync, watched through an IP camera. "It's really helpful to decrease the cost in the physical environment," Ivan Chiou said at Conf42 Python 2024.

This is a full-stack tour rather than a single deep idea: design, frontend, 3D, video, ROS, Python, C# and deployment, each with the code that glues it to the next layer.

## What does the system look like?

The UI has three parts. An information display shows the virtual 3D arm, the physical arm on the IP camera feed, the six axis coordinates and error messages. A control panel has a reset button, a control for each of the six axis angles, motor movement speed, and action recording, so a sequence of moves can be saved and replayed. A sidebar holds the editable device list and user login. The frontend is Vite, Vue, Vue Router, Pinia, Tailwind and SCSS; the mockup was designed in Figma with help from a generative AI image tool, prompted towards a cyberpunk look of neon on black.

## Why ROS, and how does the browser talk to it?

ROS, the Robot Operating System, is not really an operating system but a framework installed on top of one. Ivan explains its building blocks: nodes as the basic unit, packages that hold them, and stacks as collections of packages (he compares that to how a conda install pulls in many packages at once). Nodes communicate through topics, which work like channels any node can subscribe to, plus services and actionlib for longer-running actions.

The browser joins the ROS cluster via rosbridge, with the ROS JavaScript library subscribing to a topic so the Three.js components change angle and position as messages arrive. On the backend, a Python node uses `create_subscription` on the same topic. Its listener callback parses the JSON message, records alarm codes to the device through the API, and reads joint angles, positions, RPMs and torque values.

## How do virtual and physical stay in sync?

Changing the six axis angles, from a control or a recorded action, sends the same data to both arms in the standard ROS message format. A ROS Cloud API stores device state and actions in a cloud database, with endpoints for devices, a single device, and a device's actions; a `move` action carries the angle and speed for each axis.

The Python side only calls the API when the angle list has actually changed, then passes messages over a websocket to C#, where the vendor SDK drives the physical arm: run each axis to position, report current angles, positions, RPMs and motor torque.

## Three.js basics, with clipping planes

A good chunk of the talk is a Three.js primer: scene, camera, objects, light, renderer. The useful detail is the perspective camera's four parameters, field of view, aspect ratio, and the near and far clipping planes. Only objects between the two planes are rendered, so cubes outside them vanish until you move a plane. Directional light placed above the arm gives the model its shading.

## What broke with the camera?

The video path has the most war stories. A TP-Link Tapo C320WS camera speaks RTSP; the open source webrtc-streamer project, available as a Docker image, turns that into WebRTC for the page. Locally that just works. In production, the DigitalTwins dashboard and the webrtc-streamer API server had to be deployed together, solved with docker-compose. The page showed a black screen until the camera connection was switched from UDP to TCP. And since the camera had no external IP, port forwarding with `socat` exposed it.

Deployment is Jenkins: build the Vite app, bake the API and camera URLs into `.env`, build a Docker image, push it to Amazon ECR, then SSH to EC2, pull and run docker-compose, both in the cloud and on premises.

## Who should watch?

Engineers building teleoperation or digital-twin dashboards who want to see one complete working chain from a browser slider to a motor. If you only need the Three.js basics, the primer section stands on its own.

## Related Conf42 talks

- Tadeh Hakopian on [information visualisation for digital twins](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins) at Conf42 IoT 2023.
- Chiara Civardi and Petr Aubrecht on [robotics applications at the edge](https://www.conf42.com/Internet_of_Things_IoT_2024_Chiara_Civardi_Petr_Aubrecht_robotics_applications_edge) at Conf42 IoT 2024.
- Sean DuBois on [the secret power of WebRTC](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power) at Conf42 Golang 2021.

[Watch Ivan Chiou's talk](https://www.conf42.com/Python_2024_Ivan_Chiou_virtualphysical_ros_python_threejs)

[Watch the talk on YouTube](https://youtu.be/D2x5pJLiv14).

## Watch the talk

[Implementing a Virtual-Physical Environment Manipulation System based on ROS using Python and Three.js](https://www.conf42.com/Python_2024_Ivan_Chiou_virtualphysical_ros_python_threejs) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
