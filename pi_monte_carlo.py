"""用蒙特卡洛方法估算圆周率 π。

想法：在一个边长为 2 的正方形里画一个半径为 1 的圆（内切圆）。
随机往正方形里撒点，落在圆内的比例 ≈ 圆面积 / 正方形面积 = π/4。
所以 π ≈ 4 × (圆内点数 / 总点数)。撒的点越多，估算越准。
"""

import random  # 借用 Python 自带的随机数工具


def estimate_pi(num_points):
    """撒 num_points 个随机点，返回 π 的估算值。"""
    inside = 0  # 计数器：落在圆内的点数，一开始是 0

    for _ in range(num_points):  # 把下面三行重复 num_points 次
        x = random.uniform(-1, 1)  # 随机取一个 -1 到 1 之间的横坐标
        y = random.uniform(-1, 1)  # 随机取一个 -1 到 1 之间的纵坐标
        if x * x + y * y <= 1:  # 勾股定理：到圆心的距离平方 <= 半径平方(1)，即在圆内
            inside += 1  # 在圆内，计数器加 1

    return 4 * inside / num_points  # π ≈ 4 × 圆内比例


if __name__ == "__main__":
    for n in [100, 1_000, 10_000, 100_000, 1_000_000]:
        print(f"撒 {n:>9,} 个点，π ≈ {estimate_pi(n):.6f}")
