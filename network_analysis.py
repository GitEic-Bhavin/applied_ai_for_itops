import pandas as pd
import numpy as np

# Create a fake traffic log
data = {
    'origin': ['LB', 'LB', 'WS1', 'WS2', 'LB', 'WS2', 'LB', 'WS1'],
    'destination': ['WS1', 'WS2', 'DB', 'DB', 'WS2', 'DB', 'WS1', 'DB'],
    'payload_kb': [120, 450, 110, 480, 510, 495, 130, 115]
}

# Load into a DataFrame (This is our "Raw File")
df = pd.DataFrame(data)

print("--- Raw Traffic Logs ---")
print(df.head())

# Save it to a CSV to simulate "loading a file"
df.to_csv('network_traffic.csv', index=False)

# --- STEP 2: Load and Process Data ---
# This is where your actual analysis starts
traffic_df = pd.read_csv('network_traffic.csv')
print("Read csv raw files: ", traffic_df)

# Grouping to find total traffic between pairs (Aggregating)
agg_traffic = traffic_df.groupby(['origin', 'destination'])['payload_kb'].sum().reset_index()

print("Group data: ", agg_traffic)


import networkx as nx
  
# --- STEP 3: Build the Network Graph ---
G = nx.Graph()
for _, row in agg_traffic.iterrows():
    # Adding an edge with a 'weight' attribute
    G.add_edge(row['origin'], row['destination'], weight=row['payload_kb'])

print("Network Nodes:", G.nodes())
print("Network Edges with Weights:", G.edges(data=True))