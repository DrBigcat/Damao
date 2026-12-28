"""蒙特卡洛估算 π 的散点图：亲眼看随机点落在圆内还是圆外。"""

import random

import matplotlib
matplotlib.use("Agg")  # 不弹窗，直接存成图片文件
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

random.seed(42)  # 固定随机种子，让这张图每次生成都一样，方便对照讨论

NUM_POINTS = 2000
inside_x, inside_y = [], []    # 圆内点的坐标，分别存横、纵
outside_x, outside_y = [], []  # 圆外点的坐标

for _ in range(NUM_POINTS):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    if x * x + y * y <= 1:
        inside_x.append(x)   # append = 往列表末尾加一个
        inside_y.append(y)
    else:
        outside_x.append(x)
        outside_y.append(y)

pi_est = 4 * len(inside_x) / NUM_POINTS  # len = 列表里有几个元素

fig, ax = plt.subplots(figsize=(7, 7))
ax.scatter(outside_x, outside_y, s=8, color="#c0c0c0", label=f"outside: {len(outside_x)}")
ax.scatter(inside_x, inside_y, s=8, color="#2e7d32", label=f"inside: {len(inside_x)}")
ax.add_patch(Circle((0, 0), 1, fill=False, edgecolor="#1b5e20", linewidth=2))
ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_aspect("equal")  # 横纵比例一致，圆才是圆的
ax.set_title(f"Monte Carlo pi: {NUM_POINTS} points, pi ≈ {pi_est:.4f}")
ax.legend(loc="upper right")
fig.tight_layout()
fig.savefig("pi_scatter.png", dpi=150)
print(f"圆内 {len(inside_x)} 个，圆外 {len(outside_x)} 个，π ≈ {pi_est:.4f}")
