# TrustGraph — Merchant & Transaction Risk Network

A graph-analytics portfolio project modeling synthetic customers, merchants, devices and IP addresses as a connected payment ecosystem.

## Implemented features
- Generates 5,000 synthetic transactions using a fixed random seed.
- Builds an undirected graph with customer–merchant, customer–device and device–IP edges.
- Displays transaction counts, unique customer and merchant counts, and the top 15 merchants by transaction count in Streamlit.
- Lists up to 25 devices ranked by distinct customer and merchant counts, with transaction counts for context.

The dashboard reads the transaction CSV rather than the serialized graph. Merchant transaction counts are not graph degree; repeated relationships collapse into single edges in the graph. Device rankings are exploratory signals, not validated fraud scores. Card entities, automated cluster detection and fraud classification are not implemented.

## Run

From the repository root:

```bash
cd trustgraph-transaction-risk
python -m pip install -r requirements.txt
python -m pip install 'networkx<3'
python src/generate_graph.py
streamlit run dashboard/app.py
```

The current generator uses `nx.write_gpickle`, which was removed in NetworkX 3. The compatibility constraint above is a workaround for the existing code. Generation overwrites `data/transactions.csv` and `data/payment_graph.gpickle`; use a disposable checkout if preserving prior outputs matters. Only deserialize pickle files from trusted sources.

This project uses synthetic data for educational purposes, not production fraud decisions.

The generator uses exclusive upper bounds for entity IDs (customers 1–799, merchants 1–149, devices 1–599, IPs 1–999). These are identifier ranges, not guaranteed observed unique counts. The graph uses typed prefixes so identical numeric IDs in different entity classes remain distinct.

## Regression test

From this project directory, after installing the dependencies and the NetworkX compatibility version above, run `python -m unittest discover -s tests -v`. The graph test generates artifacts in a temporary directory and compares the typed edges against the generated CSV. It does not overwrite the project's existing data files.
