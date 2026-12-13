"""游戏常量与字体加载。"""

import os

import pygame as pg

# Windows 常见中文字体，按优先级尝试，避免 SysFont 在部分注册表配置下崩溃
FONT_CANDIDATES = (
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simsun.ttc",
)


def load_font(size: int):
    """优先加载系统中文字体，找不到时退回 pygame 默认字体。"""
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return pg.font.Font(path, size)
            except Exception:
                continue
    return pg.font.Font(None, size)


# —— 游戏元素尺寸（屏幕像素，固定，不随放大系数缩放）——
SEGMENT_DISTANCE = 20  # 初始蛇身点间距
INITIAL_SNAKE_LENGTH = 10  # 初始蛇身点数（越大拖尾越长）
HEAD_RADIUS = 12  # 蛇头半径（碰撞与绘制共用）
FOOD_RADIUS = 12  # 食物半径
SNAKE_LINE_WIDTH = 10  # 蛇身线宽
WALL_THICKNESS = 6  # 边界墙厚度
SNAKE_HEAD_CLEARANCE = 120  # 生成障碍物时蛇头周围保留的空白半径
OBSTACLE_GAP = 24  # 障碍物与蛇身/障碍物之间的最小间隙

# 难度随实际画面大小调制（以 640x480 世界面积为基准）
BASELINE_WORLD_AREA = 640 * 480
OBSTACLE_SIZE_GROWTH = 0.6   # 画面线性 2x → 障碍物尺寸 1.6x
OBSTACLE_COUNT_GROWTH = 0.6  # 画面线性 2x → 障碍物数量 1.6x
MAX_WORLD_DIFFICULTY = 2.0   # 尺寸/数量系数上限

# 指尖死区（屏幕像素）：小于该位移视为识别抖动，不计入
FINGER_DEADZONE = 5.0
