import matplotlib.pyplot as plt
import math
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei']  # 使用黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题
sigma = 'σ'

def approximate_shape_with_squares(cx, cy, size, square_size, shape_type):
    """
    用边长为 square_size 的小正方形近似表示一个几何图形，限制正方形完全在图形内，并返回正方形列表。

    :param cx: 几何图形中心的x坐标
    :param cy: 几何图形中心的y坐标
    :param size: 几何图形的大小参数（半径、边长等）
    :param square_size: 正方形的边长
    :param shape_type: 几何图形的类型（'circle', 'trapezoid', 'triangle', 'pentagon'）
    :return: 完全在几何图形内的小正方形左下角坐标列表
    """
    squares = []

    # 遍历所有可能的正方形左下角坐标
    for x in range(int((cx - size) / square_size), int((cx + size) / square_size) + 1):
        for y in range(int((cy - size) / square_size), int((cy + size) / square_size) + 1):
            # 正方形的四个角点
            corners = [
                (x * square_size, y * square_size),  # 左下角
                ((x + 1) * square_size, y * square_size),  # 右下角
                (x * square_size, (y + 1) * square_size),  # 左上角
                ((x + 1) * square_size, (y + 1) * square_size)  # 右上角
            ]

            # 检查四个角点是否都在几何图形内
            if all(is_point_in_shape(px, py, cx, cy, size, shape_type) for px, py in corners):
                squares.append((x * square_size, y * square_size))

    return squares

def is_point_in_shape(px, py, cx, cy, size, shape_type):
    """
    检查点 (px, py) 是否在指定的几何图形内。

    :param px: 点的x坐标
    :param py: 点的y坐标
    :param cx: 几何图形中心的x坐标
    :param cy: 几何图形中心的y坐标
    :param size: 几何图形的大小参数（半径、边长等）
    :param shape_type: 几何图形的类型（'circle', 'trapezoid', 'triangle', 'pentagon'）
    :return: 如果点在几何图形内，返回 True，否则返回 False
    """
    # if shape_type == 'circle':
    if shape_type == '圆形':
        return (cx - px) ** 2 + (cy - py) ** 2 <= size ** 2
    # elif shape_type == 'trapezoid':
    elif shape_type == '梯形':
        # 等腰梯形的参数
        top_width = size
        bottom_width = 2 * size
        height = size
        # 检查点是否在梯形内
        return (abs(px - cx) <= (bottom_width - (bottom_width - top_width) * (py - (cy - height / 2)) / height) / 2) and (cy - height / 2 <= py <= cy + height / 2)
    # elif shape_type == 'triangle':
    elif shape_type == '三角形':
        # 正三角形的参数
        side_length = size
        height = side_length * math.sqrt(3) / 2
        # 检查点是否在三角形内
        return (py >= cy - height / 2) and (abs(px - cx) <= (side_length / 2) * (1 - (py - (cy - height / 2)) / height))
    # elif shape_type == 'pentagon':
    elif shape_type == '五边形':
        # 正五边形的参数
        radius = size
        # 检查点是否在五边形内
        angle = math.atan2(py - cy, px - cx)
        distance = math.sqrt((px - cx) ** 2 + (py - cy) ** 2)
        return distance <= radius * math.cos(math.pi / 5) / math.cos(angle % (2 * math.pi / 5) - math.pi / 5)
    else:
        raise ValueError("Unsupported shape type")

def calculate_approximating_rate(area, squares, square_size):
    """
    计算几何图形的面积、所有小正方形的面积，并返回近似度（百分比）。

    :param area: 几何图形的面积
    :param squares: 小正方形列表
    :param square_size: 正方形的边长
    :return: 近似度（百分比）
    """
    # 小正方形的总面积
    square_area = len(squares) * (square_size ** 2)

    # 近似度（百分比）
    approximating_rate = (square_area / area) * 100

    return approximating_rate

def run_experiment(cx, cy, max_size, square_size, shape_type):
    """
    运行实验，生成不同大小下的正方形数量和近似度数据。

    :param cx: 几何图形中心的x坐标
    :param cy: 几何图形中心的y坐标
    :param max_size: 最大大小参数（半径、边长等）
    :param square_size: 正方形的边长
    :param shape_type: 几何图形的类型（'circle', 'trapezoid', 'triangle', 'pentagon'）
    :return: 正方形数量列表和近似度列表
    """
    num_squares_list = []
    approximating_rate_list = []

    for size in range(1, max_size + 1):
        squares = approximate_shape_with_squares(cx, cy, size, square_size, shape_type)
        area = calculate_shape_area(size, shape_type)
        approximating_rate = calculate_approximating_rate(area, squares, square_size)

        num_squares_list.append(len(squares))
        approximating_rate_list.append(approximating_rate)

        # 打印当前大小和近似度
        print(f"Shape: {shape_type}, Size: {size}, Approximating Rate: {approximating_rate:.2f}%")

    return num_squares_list, approximating_rate_list

def calculate_shape_area(size, shape_type):
    """
    计算几何图形的面积。

    :param size: 几何图形的大小参数（半径、边长等）
    :param shape_type: 几何图形的类型（'circle', 'trapezoid', 'triangle', 'pentagon'）
    :return: 几何图形的面积
    """
    # if shape_type == 'circle':
    if shape_type == '圆形':
        return math.pi * size ** 2
    # elif shape_type == 'trapezoid':
    elif shape_type == '梯形':
        top_width = size
        bottom_width = 2 * size
        height = size
        return (top_width + bottom_width) * height / 2
    # elif shape_type == 'triangle':
    elif shape_type == '三角形':
        side_length = size
        return (math.sqrt(3) / 4) * side_length ** 2
    # elif shape_type == 'pentagon':
    elif shape_type == '五边形':
        radius = size
        return (5 / 2) * radius ** 2 * math.sin(2 * math.pi / 5)
    else:
        raise ValueError("Unsupported shape type")

def smooth_curve(data, window_size):
    """
    对数据进行平滑处理（移动平均）。

    :param data: 原始数据
    :param window_size: 滑动窗口大小
    :return: 平滑后的数据
    """
    window = np.ones(window_size) / window_size
    return np.convolve(data, window, mode='valid')

# def plot_results(results, window_size=5):
#     """
#     绘制正方形数量与近似度的曲线图。
#
#     :param results: 包含不同几何图形的正方形数量和近似度数据的字典
#     :param window_size: 滑动窗口大小
#     """
#     plt.figure(figsize=(10, 6))
#
#     for shape_type, (num_squares_list, approximating_rate_list) in results.items():
#         # 对近似度曲线进行平滑处理
#         smoothed_approximating_rate = smooth_curve(approximating_rate_list, window_size)
#         plt.plot(num_squares_list[:len(smoothed_approximating_rate)], smoothed_approximating_rate, marker='.', linestyle='-', label=shape_type)
#
#     plt.xlabel("Number of Squares")
#     plt.ylabel("Approximating Rate (%)")
#     plt.title("Approximating Rate vs Number of Squares (Smoothed)")
#     plt.grid(True)
#     plt.legend()
#     plt.savefig("statistic_curve6.png", dpi=300)
#     plt.show()

def plot_results(results, window_size=5, max_squares=100000):
    """
    绘制正方形数量与近似度的曲线图。

    :param results: 包含不同几何图形的正方形数量和近似度数据的字典
    :param window_size: 滑动窗口大小
    :param max_squares: x轴的最大值（正方形数量的上限）
    """
    plt.figure(figsize=(10, 6))

    for shape_type, (num_squares_list, approximating_rate_list) in results.items():
        # 对近似度曲线进行平滑处理
        smoothed_approximating_rate = smooth_curve(approximating_rate_list, window_size)
        # 只绘制正方形数量小于等于 max_squares 的部分
        valid_indices = [i for i, num_squares in enumerate(num_squares_list) if num_squares <= max_squares]
        plt.plot(
            [num_squares_list[i] for i in valid_indices[:len(smoothed_approximating_rate)]],
            smoothed_approximating_rate[:len(valid_indices)],
            marker='.', linestyle='-', label=shape_type
        )

    plt.xlabel("正方形数量 N ", fontsize=16)
    plt.ylabel("近似度 σ (%)", fontsize=16)
    #plt.title("Approximation Degree vs Number of Squares")
    plt.grid(True)
    plt.legend(fontsize=16)
    plt.xlim(0, max_squares)  # 设置x轴范围

    plt.xticks(fontsize=16)  # x轴刻度字号
    plt.yticks(fontsize=16)  # y轴刻度字号
    plt.savefig("statistic_curve中文2.png", dpi=300)
    # plt.show()

# 实验参数
cx, cy = 0, 0  # 几何图形中心坐标
max_size = 30  # 最大大小参数（半径、边长等）
square_size = 0.1  # 正方形边长

# 运行实验
# results = {}
# for shape_type in ['circle', 'trapezoid', 'triangle', 'pentagon']:
#     if shape_type == 'triangle':
#         max_size = 50
#     else:
#         max_size = 30
#     num_squares_list, approximating_rate_list = run_experiment(cx, cy, max_size, square_size, shape_type)
#     results[shape_type] = (num_squares_list, approximating_rate_list)
# 中文版
results = {}
for shape_type in ['圆形', '梯形', '三角形', '五边形']:
    if shape_type == '三角形':
        max_size = 50
    else:
        max_size = 30
    num_squares_list, approximating_rate_list = run_experiment(cx, cy, max_size, square_size, shape_type)
    results[shape_type] = (num_squares_list, approximating_rate_list)

# 绘制结果
plot_results(results)