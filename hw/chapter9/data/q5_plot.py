import matplotlib.pyplot as plt
import csv

data_file = "hw/chapter9/data/q5_lottery_results.csv"

lengths = [1, 10, 100, 1000]
lottery_avg = []

with open(data_file, newline="") as f:
    rows = list(csv.DictReader(f))

for R in lengths:
    values = [float(row["fairness"]) for row in rows if int(row["R"]) == R]
    lottery_avg.append(sum(values) / len(values))

stride = [(2 * R - 1) / (2 * R) for R in lengths]

plt.figure(figsize=(8, 5))
plt.plot(lengths, lottery_avg, marker="o", label="Lottery (30 trials average)")
plt.plot(lengths, stride, marker="s", label="Stride (theoretical)")
plt.xscale("log")
plt.xlabel("Job Length (R)")
plt.ylabel("Fairness (F)")
plt.title("Lottery vs. Stride Scheduling Fairness")
plt.ylim(0.45, 1.01)
plt.grid(True)
plt.legend()

output = "hw/chapter9/data/q5_fairness.png"
plt.savefig(output, dpi=300, bbox_inches="tight")
plt.show()

print(f"Graph saved to {output}")
