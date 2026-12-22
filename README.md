# Reinforcement Learning for Inventory Management

A study of inventory control under stochastic demand and delayed deliveries.

The objective is to minimise average inventory costs, including ordering,
holding and backlog costs.

## Methods

- Classical (s, S) policy as a benchmark
- Analytical approach based on the Hadley–Whitin method
- Tabular Q-learning
- Deep Q-learning (DQN)
- Q-learning with tile coding

## Experiments

We consider four state representations:

- Current inventory
- Inventory position
- Delivery indicators
- Full delivery pipeline

Experiments are conducted for two sets of inventory parameters
and different training budgets, from 50,000 to 2,000,000 steps.

We also study an analytical approach to finding the reorder
point and order quantity.

## Main findings

Inventory position provides a good balance between state complexity
and learning efficiency.

Full pipeline information requires substantially more training in
tabular Q-learning, while DQN achieves good results with fewer
environment interactions.

## Repository

- `notebooks/` — model implementations
- `notebooks/results/` — experimental data and plots
- `summary.csv` — numerical results
- `report/` — mathematical formulation, results and discussion