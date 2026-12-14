"""Kiểm 2 luật nhánh B (point_drop, ground_gap) trên point cloud giả, không dùng ảnh.

Chạy: python tests/test_rules_b.py
"""
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import fusion_checks_l2 as fc  # noqa: E402
from day27_geometry import write_pcd_xyz  # noqa: E402

GROUND_Z = -1.8
FRAMES = 7
RNG = np.random.default_rng(0)


def ground(slope_x=0.0):
    xs, ys = np.meshgrid(np.arange(-10, 40, 0.25), np.arange(-20, 20, 0.25))
    xs, ys = xs.ravel(), ys.ravel()
    return np.c_[xs, ys, GROUND_Z + slope_x * xs]


def car_points(box, n):
    half = np.array([box["l"], box["w"], box["h"]]) / 2 - 0.05
    return RNG.uniform(-half, half, size=(n, 3)) + [box["x"], box["y"], box["z"]]


def box(x, y, bottom=GROUND_Z, h=1.5):
    return {"x": x, "y": y, "z": bottom + h / 2, "l": 4.4, "w": 1.9, "h": h, "yaw": 0.0}


def build(tmp, spec, slope_x=0.0):
    """spec: {tid: (box_fn(frame), points_fn(frame))}. Writes one PCD per frame, returns ctx."""
    (tmp / "lidar").mkdir()
    tracks = {tid: [] for tid in spec}
    for frame in range(FRAMES):
        cloud = [ground(slope_x)]
        for tid, (box_fn, pts_fn) in spec.items():
            b = box_fn(frame)
            if pts_fn(frame):
                cloud.append(car_points(b, pts_fn(frame)))
            tracks[tid].append({**b, "track_id": tid, "frame": frame, "t": frame * 0.1})
        write_pcd_xyz(tmp / f"lidar/{frame:06d}.pcd", np.vstack(cloud))
    th = {**fc.DEFAULTS, "point_drop_ratio": 0.5, "ground_gap_m": 0.3}
    return {"seq": "sequence_fake", "dir": tmp, "tracks": tracks, "th": th}


def spans(flags, rule):
    return sorted((f["track_id"], f["frame_from"], f["frame_to"]) for f in flags if f["rule"] == rule)


def run(ctx, *rules):
    return [f for name in rules for f in fc.RULES[name](ctx)]


def test_point_drop_and_no_duplicate():
    """t1 bình thường; t2 mất điểm 1 frame (no_support cần 3 frame nên bỏ qua) -> point_drop;
    t3 mất điểm 3 frame liền -> chỉ no_support, không cờ trùng; t4 ghost 0 điểm -> chỉ no_support."""
    spec = {
        1: (lambda f: box(10, 6), lambda f: 300),
        2: (lambda f: box(10, -6), lambda f: 30 if f == 3 else 300),
        3: (lambda f: box(25, 6), lambda f: 0 if f in (2, 3, 4) else 300),
        4: (lambda f: box(25, -6), lambda f: 0),
    }
    with tempfile.TemporaryDirectory() as tmp:
        ctx = build(Path(tmp), spec)
        flags = run(ctx, "no_support", "point_drop")
        assert spans(flags, "point_drop") == [(2, 3, 3)], flags
        assert spans(flags, "no_support") == [(3, 2, 4), (4, 0, FRAMES - 1)], flags
        assert all(f["kind"] == "support" for f in flags)
        # Tắt no_support thì point_drop tự báo đoạn t3, vẫn bỏ ghost (trung vị 0).
        ctx["th"] = {**ctx["th"], "rules_on": ["point_drop"]}
        assert spans(run(ctx, "point_drop"), "point_drop") == [(2, 3, 3), (3, 2, 4)]


def test_ground_gap_flat_float_sink_neighbours():
    """t1 đúng mặt đất, kẹp giữa t2 và t3 đỗ sát 0,4 m; t4 lơ lửng 0,6 m ở frame 2–3; t5 lún 0,5 m ở frame 5."""
    spec = {
        1: (lambda f: box(10, 0), lambda f: 300),
        2: (lambda f: box(10, 2.3), lambda f: 300),
        3: (lambda f: box(10, -2.3), lambda f: 300),
        4: (lambda f: box(25, 8, bottom=GROUND_Z + (0.6 if f in (2, 3) else 0)), lambda f: 300),
        5: (lambda f: box(25, -8, bottom=GROUND_Z - (0.5 if f == 5 else 0)), lambda f: 300),
    }
    with tempfile.TemporaryDirectory() as tmp:
        flags = run(build(Path(tmp), spec), "ground_gap")
    assert spans(flags, "ground_gap") == [(4, 2, 3), (5, 5, 5)], flags
    values = {f["track_id"]: f["value"] for f in flags}
    assert "+0.6" in values[4] and "-0.5" in values[5], values
    assert all(f["kind"] == "label" for f in flags)


def test_ground_gap_slope():
    """Dốc 10% theo x: box đặt đúng cao độ mặt dốc tại tâm không bị cờ; box lơ lửng 0,5 m vẫn bị cờ."""
    slope = 0.10
    spec = {
        1: (lambda f: box(15, 0, bottom=GROUND_Z + slope * 15), lambda f: 300),
        2: (lambda f: box(25, 8, bottom=GROUND_Z + slope * 25 + (0.5 if f == 4 else 0)), lambda f: 300),
    }
    with tempfile.TemporaryDirectory() as tmp:
        flags = run(build(Path(tmp), spec, slope_x=slope), "ground_gap")
    assert spans(flags, "ground_gap") == [(2, 4, 4)], flags


def test_park_vs_move_classification():
    """cam01: 1 xe đỗ + 4 xe chạy, chỉ xe chạy lệch 20 px ở f0–4 (gộp vẫn > 0.5°) -> sync, không phải calib;
    cam03: mọi xe lệch 20 px ở f10–14 -> calib; cam05: hai đoạn (sync f0–3, calib f10–13) -> 2 dòng."""
    from park_vs_move import camera_rows

    def res(cam, frame, tid, px, moving):
        return {"frame": frame, "cam": cam, "track_id": tid, "px": px, "moving": moving}

    rows = []
    for f in range(20):
        rows.append(res("cam01", f, 1, 2.0, False))
        rows += [res("cam01", f, t, 20.0 if f <= 4 else 2.0, True) for t in (2, 3, 4, 5)]
        rows += [res("cam03", f, t, 20.0 if 10 <= f <= 14 else 2.0, t > 2) for t in (1, 2, 3)]
        sync, calib = f <= 3, 10 <= f <= 13
        rows += [res("cam05", f, 1, 20.0 if calib else 2.0, False), res("cam05", f, 2, 20.0 if (sync or calib) else 2.0, True)]
    focal = [[1000, 0, 960], [0, 1000, 510], [0, 0, 1]]
    ctx = {"seq": "sequence_fake", "residuals": rows, "th": {**fc.DEFAULTS, "moving_px": 5.5},
           "calib": {"intrinsic": {"cam01": focal, "cam03": focal, "cam05": focal}}}
    got = [(r["cam"], r["signature"], r["frame_from"], r["frame_to"]) for r in camera_rows(ctx)]
    assert got == [("cam01", "sync", 0, 4), ("cam03", "calib", 10, 14),
                   ("cam05", "sync", 0, 3), ("cam05", "calib", 10, 13)], got


def main():
    assert "point_drop" in fc.RULES and "ground_gap" in fc.RULES, "chưa đăng ký luật nhánh B"
    assert {"point_drop_ratio", "ground_gap_m"} <= set(fc.DEFAULTS)
    assert {"point_drop", "ground_gap"} <= set(fc.DEFAULTS["rules_on"])
    test_point_drop_and_no_duplicate()
    test_ground_gap_flat_float_sink_neighbours()
    test_ground_gap_slope()
    test_park_vs_move_classification()
    print("test_rules_b: OK")


if __name__ == "__main__":
    main()
