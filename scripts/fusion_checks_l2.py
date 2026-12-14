"""Day 27 Level 2 checker: camera-LiDAR cross-checks and 3D cuboid QC on one sequence.

Usage:
  python fusion_checks_l2.py --seq data_day27/sequence_01 --thresholds thresholds.yaml --out flags_01.csv
  python fusion_checks_l2.py --seq ... --thresholds ... --health track_health_01.csv   # track table only

Branch A: only edit thresholds.yaml. Branch B: copy rule_template() to add rules.
The residual uses the same cuboid projection as CVAT >= v2.84 (see day27_geometry.py), so a
large residual here is what you will see as an offset cuboid outline in CVAT.
"""
import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np
import yaml

from day27_geometry import points_in_box, project_box, read_pcd_xyz, velo_to_cam

DEFAULTS = {
    "calib_deg": 0.5, "calib_min_frames": 3, "moving_px": 6.0, "moving_speed_ms": 1.0,
    "size_cv": 0.05, "yaw_jump_deg": 120, "v_max_car_ms": 50, "no_support_frames": 3,
    "min_points": 10, "match_gate_px": 120, "point_drop_ratio": 0.5, "ground_gap_m": 0.3,
    "car_size_range": {"l": [3.0, 6.0], "w": [1.4, 2.3], "h": [1.2, 2.2]},
    "rules_on": ["calib_step", "moving_only", "size_plausible", "size_drift", "implied_speed", "no_support",
                 "point_drop", "ground_gap"],
}
RULES = {}


def rule(name):
    """Register a rule function under `name` so thresholds.yaml can turn it on."""
    def wrap(func):
        RULES[name] = func
        return func
    return wrap


def flag(ctx, kind, rule_name, value, cam="", track_id="", frame_from="", frame_to=""):
    return {"seq": ctx["seq"], "kind": kind, "cam": cam, "track_id": track_id,
            "frame_from": frame_from, "frame_to": frame_to, "rule": rule_name, "value": value,
            "checked": "", "correct": ""}


def runs(frames, min_len=1):
    """Group sorted frame numbers into consecutive runs of at least min_len."""
    out, start, prev = [], None, None
    for frame in sorted(frames):
        if start is None or frame != prev + 1:
            if start is not None and prev - start + 1 >= min_len:
                out.append((start, prev))
            start = frame
        prev = frame
    if start is not None and prev - start + 1 >= min_len:
        out.append((start, prev))
    return out


def load_context(seq_dir, th):
    seq_dir = Path(seq_dir)
    labels = json.loads((seq_dir / "labels.json").read_text(encoding="utf-8"))["frames"]
    calib = json.loads((seq_dir / "calib_log.json").read_text(encoding="utf-8"))
    dets = {f["frame"]: f["cameras"] for f in json.loads((seq_dir / "detections_2d.json").read_text(encoding="utf-8"))["frames"]}
    tracks = {}
    for frame in labels:
        for obj in frame["objects"]:
            tracks.setdefault(obj["track_id"], []).append({**obj, "frame": frame["frame"], "t": frame["timestamp"]})
    speeds = {}
    for tid, rows in tracks.items():
        steps = [math.hypot(b["x"] - a["x"], b["y"] - a["y"]) / max(b["t"] - a["t"], 1e-6)
                 for a, b in zip(rows, rows[1:]) if b["frame"] == a["frame"] + 1]
        speeds[tid] = float(np.median(steps)) if steps else 0.0
    ctx = {"seq": seq_dir.name, "dir": seq_dir, "labels": labels, "calib": calib, "dets": dets,
           "tracks": tracks, "speeds": speeds, "th": th}
    ctx["residuals"] = residuals(ctx)
    return ctx


def residuals(ctx):
    """Per (frame, cam, track): pixel distance between projected cuboid centre and nearest 2D detection."""
    rows, size = [], ctx["calib"]["image_size"]
    for frame in ctx["labels"]:
        idx = frame["frame"]
        for cam, mounts in ctx["calib"]["cam_to_velo_by_frame"].items():
            extrinsic = velo_to_cam(mounts[idx])
            intrinsic = ctx["calib"]["intrinsic"][cam]
            dets = np.array(ctx["dets"][idx].get(cam) or np.zeros((0, 4)))
            centres = (dets[:, :2] + dets[:, 2:]) / 2 if len(dets) else dets
            for obj in frame["objects"]:
                box = project_box(obj, intrinsic, extrinsic, size)
                if box is None:
                    continue
                centre = np.array([(box[0] + box[2]) / 2, (box[1] + box[3]) / 2])
                if not (0 <= centre[0] <= size[0] and 0 <= centre[1] <= size[1]) or not len(centres):
                    continue
                dist = np.linalg.norm(centres - centre, axis=1)
                if dist.min() <= ctx["th"]["match_gate_px"]:
                    rows.append({"frame": idx, "cam": cam, "track_id": obj["track_id"], "px": float(dist.min()),
                                 "moving": ctx["speeds"][obj["track_id"]] > ctx["th"]["moving_speed_ms"]})
    return rows


@rule("calib_step")
def calib_step(ctx):
    """A camera whose median residual over all objects exceeds the calibration tolerance for N frames."""
    th, out = ctx["th"], []
    for cam, intrinsic in ctx["calib"]["intrinsic"].items():
        focal = intrinsic[0][0]
        per_frame = {}
        for row in ctx["residuals"]:
            if row["cam"] == cam:
                per_frame.setdefault(row["frame"], []).append(row["px"])
        deg = {f: math.degrees(math.atan(np.median(v) / focal)) for f, v in per_frame.items()}
        bad = [f for f, d in deg.items() if d > th["calib_deg"]]
        for start, end in runs(bad, th["calib_min_frames"]):
            value = np.median([deg[f] for f in range(start, end + 1)])
            out.append(flag(ctx, "calib", "calib_step", f"{value:.2f} deg", cam, "", start, end))
    return out


@rule("moving_only")
def moving_only(ctx):
    """Moving objects offset much more than parked ones on the same camera: time-sync signature."""
    th, out = ctx["th"], []
    for cam in ctx["calib"]["intrinsic"]:
        gaps = {}
        for frame in {r["frame"] for r in ctx["residuals"] if r["cam"] == cam}:
            rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == frame]
            moving = [r["px"] for r in rows if r["moving"]]
            static = [r["px"] for r in rows if not r["moving"]]
            if moving and static:
                gaps[frame] = float(np.median(moving) - np.median(static))
        bad = [f for f, g in gaps.items() if g > th["moving_px"]]
        for start, end in runs(bad, th["calib_min_frames"]):
            value = np.median([gaps[f] for f in range(start, end + 1)])
            out.append(flag(ctx, "sync", "moving_only", f"moving-static {value:.1f} px", cam, "", start, end))
    return out


@rule("size_plausible")
def size_plausible(ctx):
    """Cuboid dimensions outside the plausible range for the class."""
    out, ranges = [], ctx["th"]["car_size_range"]
    for tid, rows in ctx["tracks"].items():
        bad = [r["frame"] for r in rows if any(not lo <= r[k] <= hi for k, (lo, hi) in ranges.items())]
        for start, end in runs(bad):
            worst = max((r for r in rows if start <= r["frame"] <= end), key=lambda r: r["l"])
            out.append(flag(ctx, "label", "size_plausible",
                            f"l={worst['l']:.2f} w={worst['w']:.2f} h={worst['h']:.2f}", "", tid, start, end))
    return out


@rule("size_drift")
def size_drift(ctx):
    """Size changing inside a track (vs its first 3 frames) and heading flips between frames."""
    th, out = ctx["th"], []
    for tid, rows in ctx["tracks"].items():
        ref = {k: np.median([r[k] for r in rows[:3]]) for k in ("l", "w", "h")}
        bad = [r["frame"] for r in rows if max(abs(r[k] - ref[k]) / ref[k] for k in ref) > 2 * th["size_cv"]]
        for start, end in runs(bad):
            change = max(abs(r["l"] - ref["l"]) / ref["l"] for r in rows if start <= r["frame"] <= end)
            out.append(flag(ctx, "label", "size_drift", f"{change:.0%} vs first frames", "", tid, start, end))
        flips = []
        for prev, cur in zip(rows, rows[1:]):
            jump = abs((cur["yaw"] - prev["yaw"] + math.pi) % (2 * math.pi) - math.pi)
            if math.degrees(jump) > th["yaw_jump_deg"]:
                flips.append(cur["frame"])
        for prev_flip, next_flip in zip(flips[::2], flips[1::2] + [None]):
            end = next_flip - 1 if next_flip is not None else rows[-1]["frame"]
            out.append(flag(ctx, "label", "yaw_flip", "heading jump > threshold", "", tid, prev_flip, end))
    return out


@rule("implied_speed")
def implied_speed(ctx):
    """Track centre moving faster than a car can between consecutive frames (often an ID switch)."""
    th, out = ctx["th"], []
    for tid, rows in ctx["tracks"].items():
        for prev, cur in zip(rows, rows[1:]):
            dt = max(cur["t"] - prev["t"], 1e-6)
            speed = math.hypot(cur["x"] - prev["x"], cur["y"] - prev["y"]) / dt
            if speed > th["v_max_car_ms"]:
                out.append(flag(ctx, "label", "implied_speed", f"{speed:.0f} m/s", "", tid, prev["frame"], cur["frame"]))
    return out


def frame_cloud(ctx, frame):
    """LiDAR cloud of one frame, read once per run and shared by every rule."""
    clouds = ctx.setdefault("clouds", {})
    if frame not in clouds:
        clouds[frame] = read_pcd_xyz(ctx["dir"] / f"lidar/{frame:06d}.pcd")
    return clouds[frame]


def box_point_counts(ctx):
    """Cache {(track_id, frame): LiDAR points inside the cuboid, road points ignored}."""
    counts = ctx.setdefault("box_points", {})
    for tid, rows in ctx["tracks"].items():
        for row in rows:
            if (tid, row["frame"]) not in counts:
                cloud = frame_cloud(ctx, row["frame"])
                above_floor = cloud[cloud[:, 2] > row["z"] - row["h"] / 2 + 0.2]  # ignore road points
                counts[(tid, row["frame"])] = points_in_box(above_floor, row)
    return counts


def no_support_frames(ctx, tid):
    """Frames of track `tid` that no_support reports (< min_points for >= no_support_frames in a row)."""
    th, counts = ctx["th"], box_point_counts(ctx)
    low = [r["frame"] for r in ctx["tracks"][tid] if counts[(tid, r["frame"])] < th["min_points"]]
    return {f for start, end in runs(low, th["no_support_frames"]) for f in range(start, end + 1)}


@rule("no_support")
def no_support(ctx):
    """Cuboid with almost no LiDAR points inside for several consecutive frames."""
    th, out = ctx["th"], []
    for tid in ctx["tracks"]:
        for start, end in runs(no_support_frames(ctx, tid)):
            out.append(flag(ctx, "support", "no_support", f"< {th['min_points']} pts", "", tid, start, end))
    return out


@rule("point_drop")
def point_drop(ctx):
    """Branch B: points inside a box fall below point_drop_ratio x the track's own median (box slid off the car).

    Frames already reported by no_support (when that rule is on) are left out, so one fault gives one flag.
    """
    th, out, counts = ctx["th"], [], box_point_counts(ctx)
    for tid, rows in ctx["tracks"].items():
        per_frame = {r["frame"]: counts[(tid, r["frame"])] for r in rows}
        med = float(np.median(list(per_frame.values())))
        if med <= 0:  # never supported: nothing to compare against (no_support's job)
            continue
        covered = no_support_frames(ctx, tid) if "no_support" in th["rules_on"] else set()
        bad = [f for f, n in per_frame.items() if n < th["point_drop_ratio"] * med and f not in covered]
        for start, end in runs(bad):
            worst = min(per_frame[f] for f in range(start, end + 1))
            out.append(flag(ctx, "support", "point_drop", f"{worst} pts vs median {med:.0f} ({worst / med:.0%})",
                            "", tid, start, end))
    return out


def local_ground_z(ctx, row, sectors=8, min_sectors=4):
    """Ground height under a box centre: plane fitted to the low points of each angular sector of a ring
    around the box, after removing points under the footprint of the other boxes in the same frame.
    Returns None when fewer than `min_sectors` sectors have ground samples (too occluded to judge)."""
    cloud = frame_cloud(ctx, row["frame"])
    rel = cloud[:, :2] - [row["x"], row["y"]]
    reach = max(row["l"], row["w"]) / 2
    dist = np.hypot(rel[:, 0], rel[:, 1])
    keep = (dist > reach + 0.5) & (dist < reach + 4.0)
    for other in ctx["frames_index"][row["frame"]]:
        if other is row:
            continue
        cos, sin = math.cos(other["yaw"]), math.sin(other["yaw"])
        dx, dy = cloud[:, 0] - other["x"], cloud[:, 1] - other["y"]
        inside = (np.abs(dx * cos + dy * sin) <= other["l"] / 2 + 0.3) & (np.abs(-dx * sin + dy * cos) <= other["w"] / 2 + 0.3)
        keep &= ~inside
    pts, ang = cloud[keep], np.arctan2(rel[keep, 1], rel[keep, 0])
    sector = ((ang + math.pi) / (2 * math.pi) * sectors).astype(int) % sectors
    reps = []
    for s in range(sectors):
        part = pts[sector == s]
        if len(part) >= 5:
            low = part[part[:, 2] <= np.percentile(part[:, 2], 20)]
            reps.append(np.median(low, axis=0))
    if len(reps) < min_sectors:
        return None
    reps = np.array(reps)
    design = np.c_[np.ones(len(reps)), reps[:, 0] - row["x"], reps[:, 1] - row["y"]]
    coef = np.linalg.lstsq(design, reps[:, 2], rcond=None)[0]
    return float(coef[0])


@rule("ground_gap")
def ground_gap(ctx):
    """Branch B: cuboid bottom floating above / sunk below the local ground estimated from LiDAR around it."""
    th, out = ctx["th"], []
    index = {}
    for rows in ctx["tracks"].values():
        for row in rows:
            index.setdefault(row["frame"], []).append(row)
    ctx["frames_index"] = index
    for tid, rows in ctx["tracks"].items():
        gaps = {}
        for row in rows:
            ground = local_ground_z(ctx, row)
            if ground is not None:
                gaps[row["frame"]] = (row["z"] - row["h"] / 2) - ground
        bad = [f for f, g in gaps.items() if abs(g) > th["ground_gap_m"]]
        for start, end in runs(bad):
            worst = max((gaps[f] for f in range(start, end + 1) if f in gaps), key=abs)
            out.append(flag(ctx, "label", "ground_gap", f"bottom {worst:+.2f} m vs ground", "", tid, start, end))
    return out


def rule_template(ctx):
    """Copy me (branch B). Rename, add @rule("your_name") above, add the name to rules_on.

    ctx["tracks"][tid] -> list of per-frame dicts (x y z l w h yaw frame t);
    ctx["residuals"] -> list of {frame, cam, track_id, px, moving}; ctx["th"] -> thresholds.
    Return a list of flag(ctx, kind, rule_name, value, cam, track_id, frame_from, frame_to).
    Example idea: cuboid bottom floating > 0.3 m above the ground plane z = -1.8.
    """
    out = []
    for tid, rows in ctx["tracks"].items():
        bad = [r["frame"] for r in rows if (r["z"] - r["h"] / 2) - (-1.8) > 0.3]
        for start, end in runs(bad):
            out.append(flag(ctx, "label", "floating", "bottom > 0.3 m above ground", "", tid, start, end))
    return out


def track_health(ctx, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["seq", "track_id", "frames", "speed_ms", "l_mean", "size_cv", "max_yaw_jump_deg",
                         "median_residual_px"])
        for tid, rows in sorted(ctx["tracks"].items()):
            dims = np.array([[r["l"], r["w"], r["h"]] for r in rows])
            cv = float((dims.std(0) / dims.mean(0)).max())
            yaw_jumps = [abs((b["yaw"] - a["yaw"] + math.pi) % (2 * math.pi) - math.pi) for a, b in zip(rows, rows[1:])]
            res = [r["px"] for r in ctx["residuals"] if r["track_id"] == tid]
            writer.writerow([ctx["seq"], tid, len(rows), round(ctx["speeds"][tid], 2), round(dims[:, 0].mean(), 2),
                             round(cv, 4), round(math.degrees(max(yaw_jumps, default=0)), 1),
                             round(float(np.median(res)), 1) if res else ""])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seq", required=True)
    parser.add_argument("--thresholds", required=True)
    parser.add_argument("--out")
    parser.add_argument("--health")
    args = parser.parse_args()
    th = {**DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}
    ctx = load_context(args.seq, th)
    if args.health:
        track_health(ctx, args.health)
    if args.out:
        unknown = [name for name in th["rules_on"] if name not in RULES]
        if unknown:
            raise SystemExit(f"unknown rules in rules_on: {unknown}; available: {sorted(RULES)}")
        flags = [f for name in th["rules_on"] for f in RULES[name](ctx)]
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(flag(ctx, "", "", "").keys()))
            writer.writeheader()
            writer.writerows(flags)
        print(f"{ctx['seq']}: {len(flags)} flags -> {args.out}")


if __name__ == "__main__":
    main()
