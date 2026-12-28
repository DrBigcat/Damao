"""蒙特卡洛模拟定投收益分布。

问题：每月定投 3000 元、投 20 年，假设市场"平均年化 8%"、
年波动率 20%（接近 A 股宽基指数的水平），最终能攒下多少？

"平均 8%"只是一个平均数。真实市场每年涨跌不一，
蒙特卡洛模拟 10000 种可能的市场路径，看结果的分布。
"""

import random
import statistics

MONTHLY = 3000        # 每月定投金额（元）
YEARS = 20            # 定投年数
MEAN_RETURN = 0.08    # 年化平均收益率 8%
VOLATILITY = 0.20     # 年波动率 20%：涨跌幅的典型偏离程度
PATHS = 10_000        # 模拟 10000 种未来

random.seed(42)  # 固定随机种子，结果可复现、方便讨论


def simulate_one_path():
    """模拟一种未来：逐月投入，账户随市场涨跌，返回最终金额。"""
    balance = 0.0
    monthly_mean = MEAN_RETURN / 12
    monthly_vol = VOLATILITY / (12 ** 0.5)  # 年波动换算成月波动：除以根号12
    for _ in range(YEARS * 12):  # 20 年 = 240 个月
        balance += MONTHLY  # 先投入这个月的 3000
        monthly_return = random.gauss(monthly_mean, monthly_vol)  # 这个月的涨跌幅
        balance *= (1 + monthly_return)  # 账户随市场涨跌
    return balance


results = [simulate_one_path() for _ in range(PATHS)]  # 跑 10000 种未来
results.sort()  # 从小到大排队，方便看分位数

invested = MONTHLY * YEARS * 12  # 总投入本金
print(f"总投入本金：{invested:,} 元（每月 {MONTHLY} × {YEARS} 年）")
print(f"最差 5% 的情况（第5百分位）：{results[int(PATHS*0.05)]:,.0f} 元")
print(f"中位数（第50百分位）：{statistics.median(results):,.0f} 元")
print(f"平均值：{statistics.mean(results):,.0f} 元")
print(f"最好 5% 的情况（第95百分位）：{results[int(PATHS*0.95)]:,.0f} 元")
loss = sum(1 for r in results if r < invested) / PATHS
print(f"最终金额低于本金的概率：{loss:.1%}")
# 对照组：如果每年雷打不动涨 8%，结果是多少？
fixed = sum(MONTHLY * (1 + MEAN_RETURN/12) ** (YEARS*12 - m) for m in range(YEARS*12))
print(f"对照：如果每月固定涨 8%/12，结果是 {fixed:,.0f} 元")
