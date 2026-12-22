# Conf42 Python 2022: trust no package, profile everything, teach better

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/python-2022-roundup-packages-profilers-classrooms

In short: The Conf42 Python 2022 roundup - 24 talks on supply chain security, eBPF profiling, sidecars, data that outgrows pandas, ML experiments and teaching

[Conf42 Python 2022](https://www.conf42.com/python2022) went out online on January 27, 2022 with 24 talks in seven tracks, from getting started and security to education and culture. The biggest track by far was security, and its message was blunt: the package you just installed might have been written by an attacker, and patch management won't save you. Around it sat a practical event about running Python in production (profilers, sidecars, debuggers, dev containers) and a pair of talks from Brazilian classrooms that most conferences would never have booked.

All the talks are on the [event page](https://www.conf42.com/python2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAZ9WvkR3fXXt9CBEjTRWZR).

## Who wrote the code in your dependencies?

[Tzachi Zornstain](https://www.conf42.com/Python_2022_Tzachi_Zornstain_attackers_code_packages) of Checkmarx answered the question everyone avoids: yes, attackers contribute to open source too. Supply chain attacks were rising, and the response was mostly reactive, waiting for someone else to flag a package. His ask was a central repository of malicious packages with full metadata, so researchers can hunt the attackers rather than chase CVEs. [Gajendra Deshpande](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging) of Eyesec Cyber Security Solutions covered the packaging side and scanned code and dependencies with Bandit, Safety and Semgrep.

[David Melamed](https://www.conf42.com/Python_2022_David_Melamed_minimum_viable_security_applications) of Jit proposed minimum viable security: start with a few critical controls on day one and add more iteratively. His deliberately vulnerable FastAPI movie app failed every pipeline job, as intended, with static analysis, secrets detection, dependency checks, API security and MFA for GitHub doing the catching. [Joshua Arvin Lat](https://www.conf42.com/Python_2022_Joshua_Arvin_Lat_pragmatic_security_automation_cloud) of NuWorks Interactive Labs shared the scripting habits behind security automation, from wrapping Nmap in Python to context managers, utility classes that separate configuration from logic, and colourised logs.

[Filipi Pires](https://www.conf42.com/Python_2022_Filipi_Pires_malware_hunting_attack_weapon) of senhasegura went offensive, with Python scripts that download real malware samples into a lab to see which security engines catch them by signature. [Radu Vunvulea](https://www.conf42.com/Python_2022_Radu_Vunvulea_covid19_cloud_security_catalyst) of Endava framed COVID-19 as a cloud security catalyst: phishing rose with working from home, and his fixes were organisational as much as technical, such as no long-lived developer access to environments with customer data, segregated roles, limited use of preview services, and shared access signatures plus firewall rules for storage.

## Python in production

[Yonatan Goldschmidt](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf) of Granulate presented PyPerf, an eBPF profiler that samples Python processes along with native and kernel stacks at low enough overhead to leave on in production. [Shai Almog](https://www.conf42.com/Python_2022_Shai_Almog_polyglot_cloudnative_debugger_beyond_apm) of Lightrun argued that APMs observe everything and pay for it in overhead, and that developers need to add logs, snapshots and metrics to running code instead. [Moshe Zadka](https://www.conf42.com/Python_2022_Moshe_Zadka_side_cars) of Palo Alto Networks built small Python sidecars for readiness, metrics and scheduled jobs inside Kubernetes pods.

Getting there was covered too. [JJ Asghar](https://www.conf42.com/Python_2022_JJ_Asghar_deploying_simple_app_kubernetes_openshift) of IBM took a simple Python app from a GitHub repo to OpenShift in under 20 minutes, and [Shweta Mishra](https://www.conf42.com/Python_2022_Shweta_Mishra_python_flask_api_google_colab) of Tata Consultancy Services served a Flask API from Google Colab through ngrok, no local setup at all. [Yshay Yaacobi](https://www.conf42.com/Python_2022_Yshay_Yaacobi_instant_selfcontained_development_environments) of Livecycle attacked onboarding with dev containers, so a repo builds and runs on a new laptop on day one.

## Data, models and experiments

[Marco Carranza](https://www.conf42.com/Python_2022_Marco_Carranza_strategies_data_growth) of Teamcore Tech started with pandas memory tricks and moved to Vaex, Modin and PySpark as the data outgrows one machine, which is the right order to try them in. [Mark Needham](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) of StarTree built a real-time dashboard of Wikimedia recent changes with Streamlit, Apache Pinot and Apache Kafka. [Milecia McGregor](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models) of Iterative used DVC experiments to stop tracking hyperparameters, datasets and configurations by hand.

[Pawel Skrzypek and Anna Warno](https://www.conf42.com/Python_2022_Pawel_Skrzypek_Anna_Warno_ensembling_techniques_time_series_forecasting) of Omphalos Fund and 7bulls.com took ensembling for time series forecasting from simple combinations, the lesson of the M4 and M5 competitions, up to a neural network ensembler. [Kalyan Prasad](https://www.conf42.com/Python_2022_Kalyan_Prasad_financial_network_analysis) of Creative Crewz went from Euler's bridges to NetworkX graphs of financial returns, and [Aman Sharma](https://www.conf42.com/Python_2022_Aman_Sharma_data_everywhere) of twimbit listed why data projects stall: unclear goals, dirty data and too little transparency between technical and business teams.

## Cleaner code, safer changes

[Andrew Knight](https://www.conf42.com/Python_2022_Andrew_Knight_how_decorators_function) of Applitools explained how decorators function and when to use them, for cross-cutting concerns like logging, profiling, input validation and retries, each with its own unit tests. [Gil Zilberfeld](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) of TestinGil did TDD on a messy legacy calculator: a characterisation test first to pin down what works, then a bug fix, a feature and a little refactoring, without breaking anything that worked before.

## Classrooms and humans

The education track was the event's surprise. [Jeronimo Medina Madruga](https://www.conf42.com/Python_2022_Jeronimo_Medina_Madruga_create_better_math_lessons) showed how Python, games and music make maths lessons better than repetition, and [Tiago Bacciotti Moreira](https://www.conf42.com/Python_2022_Tiago_Bacciotti_Moreira_oop_teaching_tool_in_the_Information_systems_course) used game mechanics to teach object-oriented programming in Python, fighting a 69% dropout rate among technology students in Brazil.

[Mihailo Joksimovic](https://www.conf42.com/Python_2022_Mihailo_Joksimovic_fighting_imposter_syndrome) of JAGGAER admitted his imposter syndrome peaked while preparing the talk itself, and argued you can't conquer it, only fight it with techniques. [Rain Leander](https://www.conf42.com/Python_2022_Rain_Leander_regress_progress_childs_mindset_growth) of Cockroach Labs recommended a child's mindset for growth: play, stay curious, and be brave, which isn't the absence of fear.

## Thanks to the sponsors

Gold sponsors were [Cockroach Labs](https://www.cockroachlabs.com/) and [Microsoft](https://www.microsoft.com/en-ie/). Silver sponsors were [Cloudsmith](https://cloudsmith.com/?utm_source=conf_42&utm_medium=referral&utm_content=cloudsmith_homepage&utm_campaign=conf_42_python_event), [NuWorks Interactive Labs](https://ecommerce.nuworks.ph), [Applitools](https://applitools.com/?utm_source=virtual-event&utm_medium=events&utm_content=virtual-event&utm_term=220127-conf42-python-2022&utm_campaign=220127-conf42-python-2022), [TestinGil](https://www.everydayunittesting.com/), [Endava](https://www.endava.com/), [Jit](https://www.jit.io), [twimbit](https://twimbit.com/) and [Teamcore](https://www.youtube.com/watch?v=7YwcDJrgck4). Media partners included [Manning](https://www.manning.com) and [Packt](https://www.packtpub.com/).

The full lineup is on the [Conf42 Python 2022 page](https://www.conf42.com/python2022). Three weeks later the series moved to phones at [Conf42 Mobile 2022](https://www.conf42.com/mobile2022).
