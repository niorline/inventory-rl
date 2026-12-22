import pandas as pd
from pathlib import Path

summary = pd.read_csv("summary.csv", sep=";")
summary = summary[summary["algorithm"] != "Q_tile"]

for path in Path("notebooks/results/DQN").rglob("results.csv"):
    if "recovered" in path.parts:
        continue

    df = pd.read_csv(path, sep=";")
    df = df.rename(columns={"lr": "learning_rate"})
    df["algorithm"] = "DQN"
    df["aggregate_source"] = "results_csv"
    df["seed_scores_source"] = "results_csv"

    summary = pd.concat([summary, df], ignore_index=True)

for path in Path("notebooks/results/Q_learning").rglob("results.csv"):
    if "recovered" in path.parts:
        continue

    df = pd.read_csv(path, sep=";")
    df = df.rename(columns={"alpha": "learning_rate"})
    df["algorithm"] = "Q_learning"
    df["aggregate_source"] = "results_csv"
    df["seed_scores_source"] = "results_csv"

    summary = pd.concat([summary, df], ignore_index=True)

for path in Path("notebooks/results/Q_tile").rglob("results.csv"):
    if "recovered" in path.parts:
        continue

    df = pd.read_csv(path, sep=";")
    df = df.rename(columns={"alpha": "learning_rate"})
    df["algorithm"] = "Q_tile"
    df["aggregate_source"] = "results_csv"
    df["seed_scores_source"] = "not_available"

    summary = pd.concat([summary, df], ignore_index=True)

summary = summary.drop_duplicates(
    subset=["algorithm", "case", "mode", "steps"],
    keep="last"
)

summary.to_csv(
    "summary.csv",
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print(summary[["algorithm", "case", "mode", "steps", "mean", "std"]])
print("Total experiments:", len(summary))