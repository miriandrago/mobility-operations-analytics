"""Illustrative discrete-event queue simulation, NOT a calibrated transport model."""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def simulate(arrival_rate: float, service_rate: float, duration_min: int, seed: int = 42) -> pd.DataFrame:
    if min(arrival_rate, service_rate, duration_min) <= 0:
        raise ValueError("Rates and duration must be positive")
    rng = np.random.default_rng(seed)
    t, next_free, i = 0.0, 0.0, 0
    rows = []
    while True:
        t += rng.exponential(1 / arrival_rate)
        if t >= duration_min:
            break
        service = rng.exponential(1 / service_rate)
        start = max(t, next_free)
        finish = start + service
        rows.append({
            "request_id": i, "arrival_min": t, "start_min": start,
            "finish_min": finish, "wait_min": start - t, "service_min": service
        })
        next_free = finish
        i += 1
    return pd.DataFrame(rows, columns=[
        "request_id", "arrival_min", "start_min", "finish_min", "wait_min", "service_min"
    ])

def run(output: Path):
    output.mkdir(parents=True, exist_ok=True)
    scenarios = {
        "baseline": (0.7, 1.0), "higher_demand": (0.9, 1.0),
        "lower_capacity": (0.7, 0.8)
    }
    report = []
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for name, (arrival_rate, service_rate) in scenarios.items():
        df = simulate(arrival_rate, service_rate, 240, seed=42)
        df.to_csv(output / f"{name}_requests.csv", index=False)
        report.append({
            "scenario": name, "requests": len(df),
            "mean_wait_min": df.wait_min.mean(),
            "p90_wait_min": df.wait_min.quantile(.9),
            "last_completion_min": df.finish_min.max()
        })
        ax.plot(df.arrival_min, df.wait_min, label=name, alpha=.8)
    ax.set(xlabel="Arrival time (min)", ylabel="Queue wait (min)",
           title="Illustrative single-server queue scenarios")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / "waiting_time_scenarios.png", dpi=160)
    plt.close(fig)
    result = pd.DataFrame(report)
    result.to_csv(output / "scenario_summary.csv", index=False)
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    print(run(parser.parse_args().output).to_string(index=False))
