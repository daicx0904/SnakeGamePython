import numpy as np

import app
from finger_filter import FingerFilter


def _make_game(winsize=(1280, 960), scale=2.0):
    g = object.__new__(app.Game)
    g.winsize = winsize
    g.scale_factor = scale
    g.index_filter = FingerFilter(5.0)
    g.thumb_filter = FingerFilter(5.0)
    return g


def test_get_finger_positions_mirrors_and_scales():
    g = _make_game()

    landmarks = [[(0, 0)] * 21]
    landmarks[0][8] = (100, 50)
    landmarks[0][4] = (60, 40)

    index_pos, thumb_pos = g.get_finger_positions(landmarks)
    assert index_pos == (1080, 100)
    assert thumb_pos == (1160, 80)


def test_get_finger_positions_empty():
    g = _make_game()
    assert g.get_finger_positions([]) == (None, None)


def test_get_finger_positions_filters_jitter():
    g = _make_game(winsize=(640, 480), scale=1.0)

    lm1 = [[(0, 0)] * 21]
    lm1[0][8] = (100, 100)
    lm1[0][4] = (50, 50)
    first_index, _ = g.get_finger_positions(lm1)

    lm2 = [[(0, 0)] * 21]
    lm2[0][8] = (102, 100)  # 2px 抖动，应被死区过滤
    lm2[0][4] = (50, 50)
    second_index, _ = g.get_finger_positions(lm2)

    assert second_index == first_index


def test_cv2_to_pygame_swaps_axes():
    g = object.__new__(app.Game)
    img = np.zeros((48, 64, 3), np.uint8)
    surf = g.cv2_to_pygame(img)
    assert surf.get_size() == (64, 48)
