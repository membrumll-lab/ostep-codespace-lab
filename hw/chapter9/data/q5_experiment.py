import subprocess
import re
import csv
import os

simulator = "ext/ostep-homework/cpu-sched-lottery/lottery.py"
lengths = [1, 10, 100, 1000]
seeds = range(30)

data_dir = "hw/chapter9/data"
os.makedirs(data_dir, exist_ok=True)

results = []

for R in lengths:
    for seed in seeds:
        cmd = [
            "python3", simulator,
            "-l", f"{R}:100,{R}:100",
            "-s", str(seed),
            "-c"
        ]

        output = subprocess.check_output(cmd, text=True)

        times = {}
        for job in [0, 1]:
            match = re.search(rf"JOB {job} DONE at time (\d+)", output)
            if not match:
                raise RuntimeError(f"Could not parse Job {job}, R={R}, seed={seed}")
            times[job] = int(match.group(1))

        fairness = min(times[0], times[1]) / max(times[0], times[1])

        results.append({
            "R": R,
            "seed": seed,
            "job0_completion": times[0],
            "job1_completion": times[1],
            "fairness": fairness
        })

csv_path = os.path.join(data_dir, "q5_lottery_results.csv")
with open(csv_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Average Lottery Fairness:")
for R in lengths:
    values = [x["fairness"] for x in results if x["R"] == R]
    avg = sum(values) / len(values)
    print(f"R={R:4d}: {avg:.4f}")

print(f"\nSaved raw results to {csv_path}")
