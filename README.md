# Mobility Operations Analytics | Demand, Capacity & Waiting Times

A reproducible **single-server queue simulation** illustrating how changing service demand or available capacity can affect waiting times. The model provides a small example of operational scenario analysis and KPI communication.

**Status:** educational demonstration with **synthetic stochastic events**. This is not a validated transportation or vertiport model and does not represent results from a completed master's thesis.

## Decision question

How sensitive might request waiting times be to demand and service-capacity changes when other assumptions are held fixed?

## Model assumptions

- Exponential interarrival times (Poisson arrivals).
- Independent exponential service durations.
- Single server; first-come, first-served discipline.
- Arrivals close after 240 minutes; existing requests finish afterward.
- One fixed random seed improves reproducibility, **not** statistical confidence.

## Run

```bash
python -m pip install -r requirements.txt
python mobility_sim.py --output outputs
```

The script writes request-level CSV files, a `scenario_summary.csv` table and a `waiting_time_scenarios.png` chart.

## Illustrative scenarios

| Scenario | Arrival rate (requests/min) | Service rate (requests/min) |
| --- | ---: | ---: |
| Baseline | 0.7 | 1.0 |
| Higher demand | 0.9 | 1.0 |
| Lower capacity | 0.7 | 0.8 |

These parameters are **illustrative assumptions**, not measured operational rates.

## KPIs

- Number of requests in the four-hour arrival window.
- Mean waiting time.
- 90th percentile waiting time.
- Time of final completion after the arrival window.

## Interpretation and limitations

Scenario outputs illustrate the workflow, not causal estimates or real-world planning recommendations. A research-grade model would require multiple independent replications, uncertainty intervals, calibrated and validated inputs, realistic operational constraints and sensitivity testing. This example deliberately does **not** implement wind forecasts, airspace, vehicle turnaround, battery constraints or actual vertiport dispatching.

## Potential extensions

Multiple replications and confidence intervals; multiple servers; time-varying demand; resource constraints; and, separately, empirically grounded weather-sensitive transport planning.

**Skills demonstrated:** Python, quantitative simulation, scenarios, KPIs, operations analytics, visualization.

**Author:** Mírian Kelly Miranda Drago


---

## Related project: Aether — Climate & Energy Investment Intelligence Agent

[Explore Aether](aether/README.md): a separate evidence-first Python agent prototype for investigating unusual German electricity prices using public market and weather data, bounded tool orchestration and auditable revenue scenarios. Five offline tests passed; live-data and local LLM validation remain outstanding.
