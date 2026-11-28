# Chapter 9: Lottery Scheduling

## Q1. Run the lottery scheduler with three different random seeds

### Seed 1

Command:
`python3 ext/ostep-homework/cpu-sched-lottery/lottery.py -j 3 -s 1 -c`

Job configuration:
- Job 0: length = 1, tickets = 84
- Job 1: length = 7, tickets = 25
- Job 2: length = 4, tickets = 44

Observed completion order:
- Job 0 completed at time 2.
- Job 2 completed at time 6.
- Job 1 completed at time 12.

Completion order: Job 0 -> Job 2 -> Job 1.

### Seed 2

Command:
`python3 ext/ostep-homework/cpu-sched-lottery/lottery.py -j 3 -s 2 -c`

Job configuration:
- Job 0: length = 9, tickets = 94
- Job 1: length = 8, tickets = 73
- Job 2: length = 6, tickets = 30

Observed completion order:
- Job 0 completed at time 14.
- Job 1 completed at time 22.
- Job 2 completed at time 23.

Completion order: Job 0 -> Job 1 -> Job 2.

### Seed 3

Command:
`python3 ext/ostep-homework/cpu-sched-lottery/lottery.py -j 3 -s 3 -c`

Job configuration:
- Job 0: length = 2, tickets = 54
- Job 1: length = 3, tickets = 60
- Job 2: length = 6, tickets = 6

Observed completion order:
- Job 1 completed at time 4.
- Job 0 completed at time 5.
- Job 2 completed at time 11.

Completion order: Job 1 -> Job 0 -> Job 2.

### Observation

The completion order changes with different random seeds. Lottery scheduling selects jobs probabilistically according to their ticket counts, so the execution order is not deterministic. A job with more tickets has a higher probability of being selected, but the actual order of execution may vary across runs.

## Q2. Run a job with very few tickets against a job with many tickets

Command used for each seed (0 through 9):
`python3 ext/ostep-homework/cpu-sched-lottery/lottery.py -l 10:1,10:100 -s N -c`

Job configuration:
- Job 0: length = 10, tickets = 1
- Job 1: length = 10, tickets = 100

I ran the experiment using seeds 0 through 9.

| Seed | Job 0 runs before Job 1 finishes |
|---|---:|
| 0 | 0 |
| 1 | 0 |
| 2 | 1 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |

Only seed 2 resulted in Job 0 running before Job 1 finished. In that run, Job 0 was selected once before Job 1 completed, so Job 1 finished at time 11. In all other seeds, Job 1 ran uninterrupted for 10 time units and finished at time 10.

In 10 experiments, Job 0 ran before Job 1 finished only once. This demonstrates that lottery scheduling is probabilistic rather than deterministic. Although Job 0 has only 1 ticket and Job 1 has 100 tickets, Job 0 still has a small chance of being selected while both jobs are runnable. The probability of selecting Job 0 in a lottery when both jobs are runnable is 1/101.

## Q3. Two jobs with equal tickets

Command used for each seed (0 through 4):
`python3 ext/ostep-homework/cpu-sched-lottery/lottery.py -l 100:100,100:100 -s N -c`

Job configuration:
- Job 0: length = 100, tickets = 100
- Job 1: length = 100, tickets = 100

I ran the experiment using seeds 0 through 4.

| Seed | Job 0 Completion Time | Job 1 Completion Time | Unfairness |
|---|---:|---:|---:|
| 0 | 192 | 200 | 8 |
| 1 | 200 | 196 | 4 |
| 2 | 200 | 190 | 10 |
| 3 | 196 | 200 | 4 |
| 4 | 200 | 199 | 1 |

Unfairness is calculated as the absolute difference between the two job completion times.

The results show that even when both jobs have the same number of tickets, their completion times are not always identical. Lottery scheduling selects jobs randomly, so one job may receive more CPU time earlier than the other. Across these five experiments, the unfairness ranged from 1 to 10 time units. The results demonstrate that lottery scheduling provides probabilistic fairness rather than perfectly deterministic fairness in every run.

## Q4. How does the unfairness change as the quantum size increases?

I used the same two jobs as in Q3, with equal lengths and ticket allocations, but increased the quantum size to 10 and kept the random seed at 0.

Command:
`python3 ext/ostep-homework/cpu-sched-lottery/lottery.py -l 100:100,100:100 -q 10 -s 0 -c`

Job configuration:
- Job 0: length = 100, tickets = 100
- Job 1: length = 100, tickets = 100
- Quantum size = 10
- Seed = 0

Observed completion times:
- Job 0 completed at time 200.
- Job 1 completed at time 150.

Unfairness = |200 - 150| = 50.

In Q3, with the default quantum size of 1 and the same seed, the unfairness was 8. When the quantum size was increased to 10, the unfairness increased to 50 in this experiment.

A larger quantum allows a selected job to run for a longer period before another lottery is conducted. This reduces the frequency of scheduling decisions and can increase the variation in how CPU time is distributed between jobs. The experiment suggests that increasing the quantum size can make lottery scheduling less fair over shorter periods of execution.

## Q5. Lottery Fairness Graph and Stride Comparison

We ran 30 trials (seeds 0–29) for each job length R = 1, 10, 100, and 1000. In each trial, two jobs with equal ticket counts (100 tickets each) were simulated using the lottery scheduler. Fairness was calculated as:

F = min(T0, T1) / max(T0, T1)

where T0 and T1 are the completion times of the two jobs.

The average lottery fairness results are:

| Job Length (R) | Lottery Average Fairness |
|---:|---:|
| 1 | 0.5000 |
| 10 | 0.8467 |
| 100 | 0.9437 |
| 1000 | 0.9833 |

For comparison, the stride scheduler fairness given in the lecture is:

F_stride = (2R - 1) / (2R)

| Job Length (R) | Lottery (30 trials average) | Stride (theoretical) |
|---:|---:|---:|
| 1 | 0.5000 | 0.5000 |
| 10 | 0.8467 | 0.9500 |
| 100 | 0.9437 | 0.9950 |
| 1000 | 0.9833 | 0.9995 |

The graph shows that lottery scheduling fairness improves as job length increases, approaching 1. However, lottery scheduling is probabilistic, so it can exhibit variation in completion times. Stride scheduling, based on the theoretical formula provided in the lecture, achieves higher fairness for these job lengths.

The stride values are theoretical comparisons and were not obtained by running a stride simulator.

The experiment data and graph are saved in the data directory:
- q5_lottery_results.csv
- q5_fairness.png
- q5_experiment.py
- q5_plot.py
