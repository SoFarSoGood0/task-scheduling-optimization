# Task Scheduling Optimization

A study that solves a satellite task scheduling problem with three different approaches and
compares their results: **Greedy**, **Simulated Annealing (SA)**, and **Genetic Algorithm (GA)**.

## Problem

A satellite has a list of candidate tasks. Each task has a start/end time, a priority score, and an
energy (battery) cost. The goal is to **maximize the total priority score of the scheduled tasks**
subject to the following constraints:

- **Battery constraint:** The total energy cost of the selected tasks cannot exceed the satellite's battery capacity.
- **Time-overlap constraint:** Two tasks whose time intervals overlap cannot be scheduled together.

## Algorithms

| File | Method | Description |
|------|--------|-------------|
| [greedy_scheduler.py](greedy_scheduler.py) | Greedy | Sorts tasks by priority in descending order and adds them one by one as long as the constraints allow. Fast, but can get stuck in a local optimum. |
| [sa_scheduler.py](sa_scheduler.py) | Simulated Annealing | Starts from a random ordering; accepts neighbor solutions (swaps) with a temperature-dependent probability to escape local optima. |
| [ga_scheduler.py](ga_scheduler.py) | Genetic Algorithm | Evolves a population over generations using order crossover (OX), swap mutation, and elitism. |

Helper files:

- [data_generator.py](data_generator.py) — Generates a random synthetic task dataset.
- [benchmark.py](benchmark.py) — Runs the three algorithms on the same dataset and compares their score and runtime with `matplotlib`.
- [tasks_50.json](tasks_50.json) — A sample dataset of 50 tasks.

## Installation

```bash
pip install matplotlib
```

> The algorithm files only use the standard library; `matplotlib` is required only for `benchmark.py`.

## Usage

Run each algorithm on its own:

```bash
python greedy_scheduler.py
python sa_scheduler.py
python ga_scheduler.py
```

Generate the benchmark comparison chart:

```bash
python benchmark.py
```

Create a new dataset:

```bash
python data_generator.py
```

## Data Format

Each task consists of the following fields:

```json
{
    "task_id": 1,
    "start_time": 120,
    "end_time": 135,
    "duration": 15,
    "priority": 8,
    "energy_cost": 12.4
}
```

## Parameters

The default battery capacity is `max_battery = 200.0`. The algorithm settings
(`max_iterations`, `cooling_rate` for SA; `pop_size`, `generations`, `mutation_rate` for GA)
can be adjusted via the function parameters in the corresponding files.
