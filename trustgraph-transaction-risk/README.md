# TrustGraph — Merchant & Transaction Risk Network

A graph-analytics portfolio project that models customers, cards, merchants, devices and IP addresses as a connected payment ecosystem.

## Highlights
- Builds a heterogeneous transaction graph
- Identifies highly connected entities
- Calculates simple entity-risk signals
- Detects suspicious clusters
- Provides an interactive Streamlit visualization

## Run
```bash
pip install -r requirements.txt
python src/generate_graph.py
streamlit run dashboard/app.py
```

This project uses synthetic data for educational purposes.
