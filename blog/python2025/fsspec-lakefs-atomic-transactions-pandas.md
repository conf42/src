# fsspec makes cloud storage feel local, and lakeFS adds transactions

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/fsspec-lakefs-atomic-transactions-pandas

In short: At Conf42 Python 2025, Guy Hardonag of Treeverse shows how fsspec unifies storage for Pandas and PyArrow, and how lakefs-spec turns branches into transactions.

Pandas already speaks S3, and the reason is a library most people never import directly. At Conf42 Python 2025, Guy Hardonag, a founding engineer at Treeverse (the company behind lakeFS), explained fsspec, the filesystem interface that lets Pandas, PyArrow and TensorFlow treat local disks and object stores the same way. Then he showed the payoff of implementing it for lakeFS: multi-step writes that land on main as one atomic merge.

Guy works on lakeFS, so the second half is a lakeFS demo. The fsspec explanation stands on its own.

## Local files were easy; the cloud made everyone write connectors

Locally, everything just works: point `pd.read_csv` or a TensorFlow loader at a path. Moving to the cloud brings redundancy, scale, sharing and security, and also friction. Guy lists the usual workarounds. Syncing files up and down with the AWS CLI or boto3 works until it becomes error-prone and hard to maintain. Library-specific connectors help, but each library supports a different set of object stores, maintains its own implementation, and configures it differently.

## One interface, many backends

fsspec replaces that with a single filesystem abstraction for local and remote storage, plus shared features such as caching, transactions and concurrency, implemented once. For users, swapping S3 for another provider means changing the filesystem initialisation and the paths. Often you don't initialise anything: call `open` with a URL and fsspec picks up credentials from your environment the way the AWS CLI does. For library authors, integration comes free: Pandas uses fsspec under the hood, so any backend that implements it works with Pandas.

For storage providers, the job is to subclass `AbstractFileSystem`. It defines the methods a backend should supply and builds default behaviour on top of them. Read-only backends can leave write methods such as `put`, `touch` and `rm` unimplemented, and backends with async support can implement `AsyncFileSystem` instead. You register a new protocol through a setuptools entry point, register it manually, or send a pull request to fsspec's list of known implementations.

## lakeFS branches turn out to be transactions

lakeFS sits on top of an object store and adds Git-style commit, branch, merge, revert and tag, without copying data: a commit is a set of pointers, so a new branch over terabytes of data is instant. The lakefs-spec package, contributed by a company from the community rather than by Treeverse, implements fsspec for it. Most methods map straight to lakeFS SDK calls.

The elegant part is transactions. Starting one creates an ephemeral branch; your writes and commits happen there in isolation; finishing it merges back with a regular lakeFS merge, so everything appears on the target branch at once. Guy's take is that fsspec's transaction interface and lakeFS's commit model simply line up.

## The demo

Guy creates a lakeFS repository with sample data on lakeFS Cloud, then reads a file with plain Pandas using a `lakefs://` URI. Then he opens a transaction against the repo's main branch, filters the lakes data set down to Canadian lakes, writes them as Parquet and commits, does the same for Germany, and closes the transaction. In the UI, the ephemeral branch held two commits and then vanished; main has both files and a merge commit, with blame showing which commit added what.

## Who should watch

Data engineers juggling Pandas or PyArrow across local and cloud storage should watch the first half. Anyone who has wanted atomic multi-file writes on object storage, or who maintains a storage backend, should watch the second.

## Related Conf42 talks

- [Milecia McGregor: Using Reproducible Experiments To Create Better Machine Learning Models](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models), where data versioning earns its keep.
- [Tomas Neubauer: Streaming DataFrames: A New Way to Process Streaming Data in Python](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data), DataFrames when the data never stops arriving.
- [Joe Karlsson: Save The World And Money with MongoDB Data Lakes](https://www.conf42.com/Cloud_Native_2021_Joe_Karlsson_save_the_world_data_lakes), another take on querying object storage.

[Watch Guy Hardonag's talk](https://www.conf42.com/Python_2025_Guy_Hardonag_file_systems_python)

[Watch the talk on YouTube](https://youtu.be/7yZ8KVknLZw).

## Watch the talk

[Distributed File Systems Made Easy with Python's fsspec](https://www.conf42.com/Python_2025_Guy_Hardonag_file_systems_python) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
