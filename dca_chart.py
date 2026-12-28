"""定投蒙特卡洛结果的分布图（直方图）。"""
import random
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MONTHLY, YEARS, MEAN_RETURN, VOLATILITY, PATHS = 3000, 20, 0.08, 0.20, 10_000
random.seed(42)

def simulate_one_path():
    balance = 0.0
    for _ in range(YEARS * 12):
        balance += MONTHLY
        balance *= 1 + random.gauss(MEAN_RETURN / 12, VOLATILITY / 12 ** 0.5)
    return balance

results = [simulate_one_path() / 10_000 for _ in range(PATHS)]  # 换算成万元
invested = MONTHLY * YEARS * 12 / 10_000
median = statistics.median(results)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(results, bins=60, color="#4a7ebb", edgecolor="white", linewidth=0.3)
ax.axvline(invested, color="#c0392b", linestyle="--", label=f"principal: {invested:.0f} (10k CNY)")
ax.axvline(median, color="#2e7d32", linestyle="--", label=f"median: {median:.0f} (10k CNY)")
ax.set_xlabel("final amount after 20 years (10k CNY)")
ax.set_ylabel("number of simulated futures")
ax.set_title("DCA Monte Carlo: 3000/month, 20 years, mean 8%, vol 20%")
ax.set_xlim(0, 400)
ax.legend()
fig.tight_layout()
fig.savefig("dca_distribution.png", dpi=150)
print("saved")
