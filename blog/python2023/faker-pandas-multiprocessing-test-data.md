# Fake 60,000 employees across every CPU core with Faker and pandas

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/faker-pandas-multiprocessing-test-data

In short: Mario Garcia (Percona) at Conf42 Python 2023 on generating test data for MySQL, PostgreSQL and MongoDB with Faker, pandas and multiprocessing

Your schema is ready and your app is half-written, but the tables are empty. At Conf42 Python 2023, Mario Garcia, Technical Evangelist at Percona, walked through a small Python data generator that fills MySQL, PostgreSQL or MongoDB with realistic fake rows: Faker makes the data, pandas holds it, and `multiprocessing` spreads the work across every core but one.

It's a practical, follow-along talk with a public repo (mattdark/data-generator on GitHub), not a theory lecture. Bring a terminal.

## Dataset or generator?

Garcia lays out the two options. Grab a dataset from somewhere like Kaggle and massage it with pandas before inserting it, or generate your own. Percona has a data generator in one of its repositories, but it only works for MySQL, which is the gap the talk fills: one approach that covers Postgres and MongoDB too.

The dependencies are short: pandas, SQLAlchemy, tqdm for a progress bar, Faker, plus the drivers PyMySQL, psycopg2 and pymongo. He uses Anaconda with an `environment.yml` (Python 3.10), but a `requirements.txt` and pip work the same. For MySQL and Postgres you create the `company` database up front; MongoDB creates the database and the `employees` collection when the script first writes.

## What Faker actually gives you

Faker works through providers and their properties. Initialise a `Faker()` generator, call `fake.name()` in a loop, and you get ten random names that change on every run. The built-in providers cover person (name, first and last name), address (address, city, country), job, company and internet (email, company email), and the community maintains more. The demo table uses eight of them: first name, last name, job, company, address, city, country and email.

## Divide the rows, not the patience

Generating rows one at a time on a single core is the slow part, and by default Python uses one core. His fix is to split the job. The script reads `cpu_count()` and subtracts one, so on a 16-core machine it uses 15 and leaves one free. "This way we avoid that the computer freezes when using all the cpu cores available," Mario Garcia said at Conf42 Python 2023.

Each worker runs a `create_dataframe` function that builds its share of the 60,000 records (60,000 divided by the worker count, so 4,000 each on 15 cores) into a pandas DataFrame, and a `multiprocessing.Pool` maps it across the workers. `pd.concat` stitches the pieces into one frame. He shows the effect in Percona Monitoring and Management: every core busy at once instead of one pegged and the rest idle.

## One DataFrame, three databases

The connection module uses SQLAlchemy's `create_engine` and `sessionmaker` for MySQL (`mysql+pymysql`) and Postgres (`postgresql+psycopg2`), and `MongoClient` from pymongo for MongoDB.

For the schema he skips SQLAlchemy's schema definition language (it covers MySQL, Postgres and SQLite, not MongoDB) and leans on pandas instead. A plain dict maps each column to a SQLAlchemy type such as `String(50)` or `String(200)`, and `DataFrame.to_sql` writes the table with `if_exists='append'` and that dict as `dtype`. For MongoDB, `to_dict('records')` turns the frame into a list of dicts and `insert_many` drops them into the collection.

The last step fixes what `to_sql` leaves out: a primary key. MySQL gets `ALTER TABLE employees ADD id INT NOT NULL AUTO_INCREMENT PRIMARY KEY FIRST`, so the column lands at the front. Postgres has no AUTO_INCREMENT, so it gets `ADD COLUMN id SERIAL PRIMARY KEY` instead, one of those small dialect differences that bites at 5pm on a Friday.

## Who should watch

Developers who need a populated database for testing, schema validation or a demo, and anyone who hasn't used Faker yet. Experienced pandas users will notice the DataFrame is filled cell by cell with `.loc`, which is the main reason it needs all those cores; the structure of the script is the useful takeaway. The repo, the Faker provider docs and SQLAlchemy's schema docs are in his resources list.

## Related Conf42 talks

- Dave Stokes on [the MySQL Shell for SQL, NoSQL and JSON](https://www.conf42.com/Python_2021_Dave_Stokes_MySQL_shell_sql_nosql_JSON) at Conf42 Python 2021.
- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Adam Furmanek on [observability for PostgreSQL and MySQL](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) at Conf42 DevOps 2024.

[Watch Mario Garcia's talk](https://www.conf42.com/Python_2023_Mario_Garcia_generate_test_data_database_project)

[Watch the talk on YouTube](https://youtu.be/eJ6sm-LLhOc).

## Watch the talk

[How To Generate Test Data for Your Database Project](https://www.conf42.com/Python_2023_Mario_Garcia_generate_test_data_database_project) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
