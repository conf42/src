# Python forensics tools have to hold up in court, not just run

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/forensics-in-python-must-hold-up-in-court

In short: Gajendra Deshpande (KLS Gogte Institute of Technology) at Conf42 Python 2021 on building cyber forensic tools with hashlib, Whoosh, Pillow and Mutagen

Gajendra Deshpande, Assistant Professor at KLS Gogte Institute of Technology, showed at Conf42 Python 2021 how far you get toward a cyber forensics toolkit with the standard library and a handful of pure-Python packages. His framing is the part most developers never think about: forensic code is only useful if its output is admissible, so the investigation process and the legal standard come before the first import.

It is an introductory talk, a tour of small, readable examples rather than one finished application, and it works well as a map of which library does which job.

## Why does a court care which language you used?

He starts with the investigation process: identification, collection, validation, examination, preservation and presentation. The procedural details are the kind you only learn from people who have done it. If a machine is off, do not turn it on. If it is on, do live forensics or pull the plug, because a clean shutdown changes the evidence. Collect the most volatile evidence first. Work only on an image, never the original, and store seized drives in antistatic or Faraday bags.

Then the legal angle. In US federal courts, the Daubert standard governs expert testimony: has the technique been tested in the field, peer reviewed, does it have a known error rate, standards and general acceptance? He cites Brian Carrier's 2003 paper, which concluded that open source tools may meet those guidelines more clearly than closed source ones. That is an argument for Python with a caveat he states himself: it is not automatic. The program must be explainable in words, testable, with error rates calculated and validated independently.

## Hashes are how evidence proves it was not touched

The validation step is the most concrete demo. With hashlib and SHA-256, he hashes a sentence built from two concatenated strings and the same sentence written in one go: the digests match. Add one trailing space and they do not. Scale that up to a disk image and you have the check that the analysed copy is identical to the seized original. He notes that the use of hash algorithms is recognised in Indian law under the Information Technology Act 2000.

> "You cannot perform forensics analysis on the original data. You need to perform forensic analysis on the copy of the data."

Gajendra Deshpande said that at Conf42 Python 2021, and it is the rule the whole toolkit is built around.

## A library per evidence type

The rest is a walk through the toolbox:

- **Built-ins first.** dir() lists what you already have. range() can generate address lists, and the os module lists directory contents without any third-party dependency.
- **Search and indexing.** A plain line-by-line keyword search over files gets you clues. Whoosh, a pure-Python search library by Matt Chaput, adds fielded indexing, BM25F scoring and a query language. It has not been updated since 2016 but still works.
- **Images.** Pillow reads EXIF data, including GPS tags, so a photo from a seized phone can say where it was taken.
- **Screens.** pyscreenshot grabs the full screen or a bounding box. He is clear that performance is not the goal in forensics. Preserving the evidence is.
- **Audio and documents.** Mutagen identifies audio files by content rather than extension (renaming a file does not fool it) and reads bitrate and length. PyPDF extracts PDF metadata.
- **Executables.** pefile parses Windows Portable Executable headers, sections and resources, and can flag suspicious or malformed values and detect packers.
- **Text at scale.** A disk image holds far too much text to read by hand, so NLP libraries do the triage with tokenisation, n-grams, part-of-speech tagging and named entity recognition. He separates English-first tools (NLTK, spaCy), multilingual ones (Stanza, Polyglot) and Indian-language ones such as the Indic NLP library.

## Who should watch

Python developers curious about digital forensics, and students who want a reading list of libraries. If you already run a forensics lab, the Daubert section is the part worth the time.

## Related Conf42 talks

- Gajendra Deshpande again, on [security considerations in Python packaging](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging) at Conf42 Python 2022.
- Filipi Pires on [malware hunting](https://www.conf42.com/Python_2022_Filipi_Pires_malware_hunting_attack_weapon) at Conf42 Python 2022.
- Ukanah Dean on [Python security best practices](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities) at Conf42 Python 2024.

[Watch Gajendra Deshpande's talk](https://www.conf42.com/Python_2021_Gajendra_Deshpande_Cyber_Forensic_Application)

[Watch the talk on YouTube](https://youtu.be/RRwxStQpox0).

## Watch the talk

[Build Your First Cyber Forensic Application using Python](https://www.conf42.com/Python_2021_Gajendra_Deshpande_Cyber_Forensic_Application) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
