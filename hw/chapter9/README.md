# Chapter 9: Lottery Scheduling

This directory contains solutions and experiments for Chapter 9 scheduling exercises.

## Contents

- `answers.md`: Answers and analysis for Q1–Q5.
- `commands.txt`: Commands used to run the experiments.
- `data/q5_experiment.py`: Runs 30 lottery trials for each job length.
- `data/q5_lottery_results.csv`: Raw experimental results.
- `data/q5_plot.py`: Generates the fairness comparison graph.
- `data/q5_fairness.png`: Lottery vs. theoretical Stride fairness graph.

## Q5 Experiment

Two jobs with equal ticket counts (100 tickets each) were simulated for job lengths 1, 10, 100, and 1000. Each length was tested using 30 seeds (0–29).

Fairness was calculated as:

F = min(T0, T1) / max(T0, T1)

The Stride comparison uses the theoretical formula from the lecture:

F_stride = (2R - 1) / (2R)

## Reproducing the Graph

Run the experiment:

    python3 hw/chapter9/data/q5_experiment.py

Generate the graph using the virtual environment:

    hw/chapter9/data/venv/bin/python hw/chapter9/data/q5_plot.py

The generated graph is saved as `data/q5_fairness.png`.
