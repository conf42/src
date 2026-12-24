# Oracle's Autonomous Database is a robot DBA that never asks for a raise

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/oracle-autonomous-database-dba-robot

In short: Rich Niemiec (Viscosity North America) at Conf42 DevOps 2024 on Oracle ADW and ATP, in-database machine learning and why the DBA job changes rather than ends

Rich Niemiec, Chief Innovation Officer at Viscosity North America and a long-time Oracle author, spends his Conf42 DevOps 2024 talk asking the question every DBA has asked about automation: will the robot take my job? His answer, after a fast tour of Oracle Autonomous Data Warehouse (ADW) and Autonomous Transaction Processing (ATP): it takes the patching, tuning and provisioning, and leaves you the work that is closer to the business.

Fair warning on scope: this is an Oracle-centric talk with a lot of ground covered, from database provisioning to support vector machines to Gartner hype cycles and Twilight Zone clips. It works best as a tour of what autonomous Oracle could do at the start of 2024.

## Why a self-driving database?

Niemiec frames autonomy against DBA workload: 78% of DBAs report unplanned downtime, automation is lacking, and two out of three struggle to give full security protection. Oracle's answer, first shipped with the 18c database, is a database that is self-driving, self-securing and self-repairing: it applies patches before you know there was a risk, tunes itself, and recovers on its own. Viewed that way, the autonomous database "is really a robot. It just doesn't get up and walk around," Rich Niemiec said at Conf42 DevOps 2024. Like Alexa and Siri, it works 24/7 and never asks for a raise.

He also slips in practical advice for Oracle shops: be on at least 19c, the long-term release, with 23 next and innovation releases in between.

## ADW or ATP?

The two flavours are tuned for opposite query shapes:

- **ADW** stores data in columnar format with in-memory column storage and data summaries. Good for analytics: summing a column, computing all the salaries.
- **ATP** stores rows and caches individual records in memory, with automatic indexing. Good for response time: finding one salary.

Where a workload sits in between, he leans towards ATP. ATP's automatic indexing is the interesting part: machine learning watches the SQL on the system, proposes candidate indexes and execution plan changes, and applies them after testing and validation. Under both sits Exadata with Real Application Clusters for node failover and Active Data Guard for regional failover, which he says gives an SLA of 99.995%.

## How long does it take to stand one up?

This is where the demo earns its keep, because the numbers are refreshingly small. Provisioning an ATP database took two minutes; ADW took a minute and 20 seconds. Stopping took 25 seconds, restarting 30, and scaling from one CPU to two was a menu click. You can also set an auto start-stop schedule, take full clones or refreshable clones, and use a performance hub to see which SQL is eating database time, I/O or CPU.

He points to the free tier at oracle.com/cloud/free and its 30-day trial of everything else, and compares the always-free allowance with AWS: two databases instead of one, four instances instead of one, 200 GB of block volume instead of 30. He also reminds the audience who still has to watch the bill, shut idle databases down and write the security policies: the DBA or the DevOps engineer.

## Machine learning without leaving the database

The second half moves to Oracle Machine Learning notebooks (Zeppelin-based, with Jupyter available), SQL, PL/SQL, Python or R. His method is the classic one: start from the business problem, pick the function (classification, clustering, anomaly detection, regression, association rules, time series), then the algorithm, train on 60% of the data and test on the other 40%.

The examples are memorable: a one-class support vector machine to flag anomalous customers, a decision tree telling a lawyer to take a $30,000 settlement because proceeding loses $2,500 on average, a classifier picking who will buy a Chicago Bears credit card. AutoML is the punchline: a notebook that took him two or three days by hand was rebuilt, with every algorithm tried and scored, in four minutes.

He closes with generative AI: the transformer as the leap past RNNs, hallucinations as the catch, grounding on your own data (via Oracle's Cohere partnership), and Oracle's new vector search, illustrated with a house-hunting app that finds a home like yours in another state.

## Who should watch

Oracle DBAs and DevOps engineers running Oracle who want a quick picture of what ADW, ATP and in-database ML can take off their plate. If you do not run Oracle, the job-security argument and the AutoML anecdote are the transferable bits.

## Related Conf42 talks

- Adam Furmanek on [observability for PostgreSQL and MySQL](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql), from the same event.
- Jan Karremans on [running databases on Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes).
- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases).

[Watch Rich Niemiec's talk](https://www.conf42.com/DevOps_2024_Rich_Niemiec_player_piano_adw_atp)

[Watch the talk on YouTube](https://youtu.be/X77RbNjmTHo).

## Watch the talk

[Player Piano - The World of ADW & ATP](https://www.conf42.com/DevOps_2024_Rich_Niemiec_player_piano_adw_atp) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
