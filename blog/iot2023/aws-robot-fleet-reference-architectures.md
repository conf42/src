# Robots are IoT devices with legs, and AWS wires them that way

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/aws-robot-fleet-reference-architectures

In short: Youhana Hana (AWS) at Conf42 IoT 2023 on building connected robots with AWS IoT Core, Greengrass, RoboMaker and a simulation-first CI/CD pipeline

A modern robot is an IoT device that happens to move: it streams telemetry, takes over-the-air updates and runs ML models at the edge. At Conf42 IoT 2023, Youhana Hana, Solutions Architect at AWS, walks through the AWS reference architectures for exactly that, from device shadows in AWS IoT Core to a CI/CD pipeline that tests robot code in simulation before it touches real hardware, ending with a Boston Dynamics Spot reading valves on a factory floor.

Be clear about the scope: this is an AWS talk showing AWS services, one architecture per use case. The value is the patterns, most of which carry over to any cloud.

## Why connect a robot to the cloud at all?

Hana opens with an Oxford Economics estimate that the global stock of robots could reach 20 million by 2030, and a short history: first-generation robots, like the classic robotic arm, were pre-programmed or human-directed; the current generation does complex, autonomous work alongside people. Youhana Hana said at Conf42 IoT 2023: "We believe that connecting robots to the cloud and cross edges is powering the next evolution in robotics."

He frames the Internet of Robotic Things as four verbs: sense (sensors, LiDARs, cameras), connect (to the cloud and to other robots), learn (train models on fleet data, deploy them back), and actuate (act on the world safely around humans and other machines).

## Device shadows: tell the robot what you want, not what to do

The first architecture is telemetry plus control through AWS IoT Core. Sensor and log data flow up into databases and a data lake for dashboards. Control goes through the device shadow, a JSON document holding the robot's reported and desired state. An application writes the desired state; when the robot is online it fetches it and works towards it, then reports its new state back. That decoupling is what lets you command a robot that's currently in a dead zone.

IoT Core speaks MQTT, HTTPS, MQTT over WebSocket and LoRaWAN, uses mutual authentication and end-to-end encryption, and can filter and transform messages with rules on the way in.

## Thing groups make fleet A/B testing boring

For software deployment, he puts fleet A in one thing group and fleet B in another, then uses AWS IoT Greengrass, the open-source edge runtime, to ship different software versions to each group. That is A/B testing for robots, using the same grouping you'd use for any device fleet. Greengrass runs Java, Python, Node.js or containers, and filters and aggregates data locally so you choose what goes to the cloud.

The ML-at-the-edge variant uses the same runtime: train and optimise in Amazon SageMaker (or bring your own model), deploy to the robot through Greengrass, send the data it gathers back for labelling, and retrain.

Video gets its own path: Amazon Kinesis Video Streams for ingest, storage and playback, with WebRTC for real-time streaming and remote control from a browser or mobile app, and hooks into Amazon Rekognition, TensorFlow and OpenCV.

## Test in simulation, because the robot is expensive

The strongest section is on simulation with AWS RoboMaker. Hana gives three reasons customers use it: you can reproduce the exact scenario that triggered unexpected behaviour, including unsafe edge cases you would never stage with real hardware; "you can speed up the clock and run simulation faster than real time"; and you can multiply test coverage with parameterised, repeatable simulation worlds.

That feeds the CI/CD reference pipeline. A pull request merged to the integration branch triggers AWS CodePipeline; AWS CodeBuild runs the ROS and Docker builds and pushes images to Amazon ECR; AWS Step Functions drives batch tests in RoboMaker; results land in Amazon S3 for Amazon Athena and QuickSight. Only when the simulation passes do the images go, via Greengrass, to real robots in a test area, whose results join the simulation data. After that the code merges to main and goes over the air to the production fleet.

For mixed fleets from different vendors, AWS IoT RoboRunner provides a central data repository and SDKs for interoperability, such as a shared space with entry and exit points where robots wait until they are cleared.

## The Spot demo

The closer is a re:Invent demo: a Spot robot on an autowalk mission runs two inference models hosted on Greengrass, one locally to find a valve and one remotely to decide whether it is open or closed. Images go to S3, a Lambda function updates DynamoDB and CloudWatch through an AWS AppSync GraphQL API, and a dashboard shows each valve's state.

## Who should watch

Robotics teams starting to think about fleets rather than single robots, and IoT engineers who want to see how device shadows, OTA updates and simulation testing combine. If you're not on AWS, watch for the pipeline shape and skip the service names.

## Related Conf42 talks

- Chiara Civardi and Petr Aubrecht on [robotics applications at the edge](https://www.conf42.com/Internet_of_Things_IoT_2024_Chiara_Civardi_Petr_Aubrecht_robotics_applications_edge) at Conf42 IoT 2024.
- Rasmi Ranjan Nayak on [embedded robotics and AI](https://www.conf42.com/DevOps_2026_Rasmi_Ranjan_Nayak_embedded_robotics_ai) at Conf42 DevOps 2026.
- Vivek Karnam on [cloud response robots](https://www.conf42.com/Robotics_2025_Vivek_Karnam_cloud_response_robots) at Conf42 Robotics 2025.

[Watch Youhana Hana's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Youhana_Hana_build_smart_robot_aws)

[Watch the talk on YouTube](https://youtu.be/Gx5yVXwMsi8).

## Watch the talk

[Build your Smart Robot with AWS IOT](https://www.conf42.com/Internet_of_Things_IoT_2023_Youhana_Hana_build_smart_robot_aws) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
