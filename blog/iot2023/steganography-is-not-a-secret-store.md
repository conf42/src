# A picture hides a password until someone runs steghide on it

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/steganography-is-not-a-secret-store

In short: Raed Ahsan (Rsecurity) at Conf42 IoT 2023 on how attackers pull credentials out of images with steghide, then use them to get root

Hiding credentials inside a JPEG feels clever right up to the moment an attacker downloads the JPEG. At Conf42 IoT 2023, Raed Ahsan, founder of Rsecurity, runs a short live attack from a Kali Linux machine: find a web server, pull an innocent car photo off it, extract a hidden credentials file with steghide, log in, and climb to root through the victim's bash history.

It is a compact, beginner-friendly demo in the style of a capture-the-flag box. The abstract frames it around IoT devices; the target in the demo is a Linux web server, and the lessons apply to any box that stores secrets this way.

## What steganography is for, and why it fails here

Raed Ahsan said at Conf42 IoT 2023: "steganography is the art of embedding data behind media files". People use it to keep confidential data, bank details or server passwords, away from a third party in transit: anyone who opens the file just sees the picture.

He points out the first weakness straight away. If an attacker has both the original image and the one carrying data, the file sizes differ, because the embedded version is larger. Hiding is not the same as encrypting, and the talk is a tidy demonstration of the difference.

## The attack, step by step

The chain is short, which is the point:

1. **Scan.** Port 80 is open, so there is a web server.
2. **Bust directories.** With Gobuster, OWASP DirBuster or the DirBuster bundled with Kali, the attacker finds an image file and a secret text file.
3. **Check the image.** It is a valid JPEG of a Lamborghini, with intact headers. Nothing to see.
4. **Read the text file.** It mentions a `data.txt` that isn't on the server, plus a password. The missing file has to be hiding somewhere, and images are the usual place.
5. **Extract.** steghide pulls `data.txt` out of the JPEG with that passphrase. Inside: a username and password.

No cracking tools needed. As he put it, the passphrase was "just hosted on the web server in clear text", so John the Ripper never leaves its box.

## From user to root via bash history

With the extracted credentials he logs in as the user (they would work over SSH too), then goes looking for privilege escalation. His habit: read the bash history first, because people type passwords, logins and connection commands into their shells all the time.

The history holds a Perl one-liner that created a user named tom with root privileges in `/etc/passwd`, along with that user's password. Switch to tom, `id` returns 0, and the box is his. In his words, the confidentiality, integrity and availability triad is broken by one image and one careless text file.

## Where the next secret will hide

His closing note is about where things go next. Images are the traditional carrier, so any attacker who finds one on a target will scan it in depth with tools like steghide. Audio files, video files and documents get less scrutiny, which makes them both the more likely hiding place and the thing defenders should check.

The defensive takeaways write themselves: don't treat steganography as a secret store, never publish the passphrase next to the file, keep credentials out of shell history, and don't create root-equivalent users by hand with a command anyone can later read.

## Who should watch

Developers and IoT engineers who've never seen an attacker's workflow end to end, and anyone starting in security who wants a clean example of chaining small mistakes into root. Experienced pentesters will recognise every step.

## Related Conf42 talks

- Andrey Slastenov on [IoT and 5G devices as DDoS weapons](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape) at Conf42 DevSecOps 2023.
- Syed Rehan on [zero trust security for IoT](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot) at Conf42 Web 3.0 2022.
- Amod Darshane on [cybersecurity for networks](https://www.conf42.com/Internet_of_Things_IoT_2024_Amod_Darshane_cybersecurity_network) at Conf42 IoT 2024.

[Watch Raed Ahsan's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Raed_Ahsan_steganography_hackers)

[Watch the talk on YouTube](https://youtu.be/3uEWNBpJd1k).

## Watch the talk

[Steganography and Hackers](https://www.conf42.com/Internet_of_Things_IoT_2023_Raed_Ahsan_steganography_hackers) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
