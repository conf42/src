# Your Voice Agent Is a Game Server: One Pod per Call With Agones on Kubernetes.

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Darshil Mahraur](https://www.conf42.com/speaker_Darshil_Mahraur) (DevOps Engineer @ Vellabs), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Darshil_Mahraur_voice_agones_kubernetes

## Abstract

A real-time voice agent looks like a web service and behaves like a game server. Every call is a long-lived session: a WebRTC peer, a VAD model scoring audio 30 times a second, two streaming speech connections and an LLM stream, in one Python process, with a human waiting on every 20 ms frame.

We packed several calls per pod and three things broke. CPU spikes from neighbouring calls collided and VAD started hearing silence that wasn't there. Native SDK threads outlived their Python objects and memory climbed in a staircase no profiler could see. CPU-based autoscaling saw a flat average and did nothing.

This is how we rebuilt Jarvis, our voice agent on pipecat, so one pod serves one call and dies when it ends, using Agones, a CNCF sandbox project built for game servers, with Karpenter supplying nodes. You'll leave with the failure signatures to watch for, the settings that stop a scale-down hanging up on a user, and the two ways a pod leaks from the pool. It runs in production today.

## How to cite this talk

Darshil Mahraur, "Your Voice Agent Is a Game Server: One Pod per Call With Agones on Kubernetes.", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Darshil_Mahraur_voice_agones_kubernetes
