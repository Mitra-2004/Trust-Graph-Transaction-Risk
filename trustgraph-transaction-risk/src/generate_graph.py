from pathlib import Path
import numpy as np
import pandas as pd
import networkx as nx

rng = np.random.default_rng(7)
n = 5000
df = pd.DataFrame({
    "customer": rng.integers(1, 800, n),
    "merchant": rng.integers(1, 150, n),
    "device": rng.integers(1, 600, n),
    "ip": rng.integers(1, 1000, n),
    "amount": np.round(rng.lognormal(7, 1, n), 2)
})
Path("data").mkdir(exist_ok=True)
df.to_csv("data/transactions.csv", index=False)

G = nx.Graph()
for _, r in df.iterrows():
    c,m,d,ip = f"C{r.customer}",f"M{r.merchant}",f"D{r.device}",f"I{r.ip}"
    G.add_edge(c,m,kind="customer-merchant")
    G.add_edge(c,d,kind="customer-device")
    G.add_edge(d,ip,kind="device-ip")
nx.write_gpickle(G, "data/payment_graph.gpickle")
print("Created graph with", G.number_of_nodes(), "nodes and", G.number_of_edges(), "edges")
