
# OSTEP Chapter 8 - MLFQ Homework Answers

## Q1 - Random Workloads

I generated three workloads with two jobs, two queues, and no I/O.

| Experiment | Job 0 Runtime | Job 1 Runtime | Avg Response Time | Avg Turnaround Time |
|---|---:|---:|---:|---:|
| 1 | 17 ms | 8 ms | 5.00 ms | 21.50 ms |
| 2 | 19 ms | 2 ms | 5.00 ms | 16.50 ms |
| 3 | 5 ms | 8 ms | 2.50 ms | 9.00 ms |

The results show how different job lengths affect response time and turnaround time under MLFQ scheduling.

## Q2 - Reproduce Chapter Examples

### Example 1
Command:
`python3 mlfq.py -n 3 -q 10 -l 0,200,0 -c`

A single job runs for 200 ms without I/O. It gradually moves to lower priority queues as it consumes CPU time.

### Example 2
Command:
`python3 mlfq.py -n 3 -q 10 -l 0,180,0:100,20,0 -c`

A second job arrives at time 100 ms. The new job receives CPU time immediately because it enters the highest priority queue.

### Example 3
Command:
`python3 mlfq.py -n 3 -q 10 -i 9 -S -l 0,120,0:0,20,1 -c`

The -S option allows a job to remain at the same priority after issuing I/O under the older scheduling rules.

### Example 4 - Gaming the Scheduler
Command:
`python3 mlfq.py -n 3 -q 10 -i 1 -S -l 0,100,0:0,100,9 -c`

A job that frequently performs I/O can take advantage of the older MLFQ rules and maintain a higher priority.

### Example 5 - Figure 8.7
Command:
`python3 mlfq.py -n 3 -Q 10,20,40 -l 0,110,0:0,110,0 -c`

Different quantum lengths are configured for different priority queues. This demonstrates how the scheduler uses different time slices at different priority levels.

## Q3 - Round Robin

Command:
`python3 mlfq.py -n 1 -q 10 -l 0,30,0:0,30,0:0,30,0 -c`

To make MLFQ behave like Round Robin, configure the scheduler with only one queue using the -n 1 option.

## Q4 - Gaming MLFQ

Command:
`python3 mlfq.py -n 3 -q 10 -i 1 -S -l 0,100,0:0,100,9 -c`

The workload demonstrates how a job can exploit the older MLFQ rules by frequently issuing I/O and remaining at a higher priority level.

## Q5 - Priority Boost Interval

The highest queue quantum is 10 ms.

To guarantee that a long-running job receives at least 5% of the CPU:

10 / S >= 0.05

10 >= 0.05S

S <= 200 ms

Therefore, the scheduler should boost jobs at least every 200 ms to guarantee at least 5% CPU time for a long-running job.

## Q6 - Effect of the -I Option

I ran two experiments using the same workload, one without the -I option and one with the -I option enabled.

The -I option moves jobs that finish I/O to the front of their current priority queue.

### Without -I
- Average response time: 2.50 ms
- Average turnaround time: 197.50 ms

### With -I
- Average response time: 2.50 ms
- Average turnaround time: 197.50 ms

In this workload, enabling -I did not change the final response or turnaround statistics. However, it changes the queue placement of jobs after I/O completion and can affect scheduling order in other workloads.
