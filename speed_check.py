import math

# 三档测试角速度
speeds = [1.57, 3.14, 4.71]

# 将弧度每秒转换为度每秒
for speed in speeds:
    degree = math.degrees(speed)
    print(f"{speed} rad/s = {degree:.2f} °/s")
    