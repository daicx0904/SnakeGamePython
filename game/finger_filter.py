"""指尖位置死区滤波：抑制手部识别抖动（抽搐）。"""


class FingerFilter:
    """软死区滤波。

    - 位移 <= deadzone：认为是抖动，保持上一次的输出不变；
    - 位移 > deadzone：输出时扣掉 deadzone 半径，保留方向，避免“粘住后突然跳变”。
    """

    def __init__(self, deadzone: float = 5.0):
        self.deadzone = float(deadzone)
        self._last: tuple[float, float] | None = None

    def reset(self) -> None:
        self._last = None

    def __call__(self, point):
        if point is None:
            self._last = None
            return None

        x, y = float(point[0]), float(point[1])

        if self._last is None:
            self._last = (x, y)
            return self._last

        lx, ly = self._last
        dx, dy = x - lx, y - ly
        dist = (dx * dx + dy * dy) ** 0.5

        # 死区内：忽略抖动
        if dist <= self.deadzone:
            return self._last

        # 软死区：扣掉死区半径后输出
        ratio = (dist - self.deadzone) / dist
        self._last = (lx + dx * ratio, ly + dy * ratio)
        return self._last
