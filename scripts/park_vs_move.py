"""Nhánh B · bảng xe đỗ / xe chạy theo sequence × camera (không dùng ảnh, chỉ residual của fusion_checks_l2).

Mỗi dòng: trung vị residual px của track đứng yên và track chạy (theo moving_speed_ms), chênh lệch,
frame bắt đầu lệch (đoạn >= calib_min_frames frame liền có góc > calib_deg hoặc chênh chạy−đỗ > moving_px),
trung vị đỗ/chạy trong đoạn lệch, và chữ ký: calib (đỗ lệch như chạy) / sync (chỉ xe chạy lệch) / khong.

Chạy: python scripts/park_vs_move.py --thresholds ket-qua/thresholds.yaml --out ket-qua/xe_do_xe_chay.csv data/sequence_01 ...
"""
import argparse
import csv
import math
from pathlib import Path

import numpy as np
import yaml

from fusion_checks_l2 import DEFAULTS, load_context, runs


def med(values):
    return round(float(np.median(values)), 1) if values else ""


def merge(spans):
    """Union of (start, end) frame spans, sorted."""
    out = []
    for start, end in sorted(spans):
        if out and start <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out


def classify(parked, moving, focal, th):
    """calib: parked cars off by more than calib_deg; sync: only moving cars off; else undecided."""
    calib_px = focal * math.tan(math.radians(th["calib_deg"]))
    if parked and float(np.median(parked)) > calib_px:
        return "calib"
    if parked and moving and float(np.median(moving) - np.median(parked)) > th["moving_px"]:
        return "sync"
    return "chua_phan_biet"


def camera_rows(ctx):
    """One row per (camera, deviating span); a camera with no span gets one row with signature 'khong'."""
    th, out = ctx["th"], []
    for cam, intrinsic in sorted(ctx["calib"]["intrinsic"].items()):
        focal = intrinsic[0][0]
        rows = [r for r in ctx["residuals"] if r["cam"] == cam]
        frames = sorted({r["frame"] for r in rows})
        deg, gap = {}, {}
        for f in frames:
            here = [r for r in rows if r["frame"] == f]
            deg[f] = math.degrees(math.atan(np.median([r["px"] for r in here]) / focal))
            mov = [r["px"] for r in here if r["moving"]]
            par = [r["px"] for r in here if not r["moving"]]
            if mov and par:
                gap[f] = float(np.median(mov) - np.median(par))
        spans = merge(runs([f for f in frames if deg[f] > th["calib_deg"]], th["calib_min_frames"])
                      + runs([f for f, g in gap.items() if g > th["moving_px"]], th["calib_min_frames"]))
        parked = [r["px"] for r in rows if not r["moving"]]
        moving = [r["px"] for r in rows if r["moving"]]
        base = {
            "seq": ctx["seq"], "cam": cam,
            "n_parked": len(parked), "parked_px": med(parked),
            "n_moving": len(moving), "moving_px": med(moving),
            "moving_minus_parked_px": round(float(np.median(moving) - np.median(parked)), 1) if parked and moving else "",
            "max_deg": round(max(deg.values()), 2) if deg else "",
            "max_gap_px": round(max(gap.values()), 1) if gap else "",
        }
        for span in spans or [None]:
            inside = [r for r in rows if span and span[0] <= r["frame"] <= span[1]]
            before = [r for r in rows if span and r["frame"] < span[0]]
            par_in = [r["px"] for r in inside if not r["moving"]]
            mov_in = [r["px"] for r in inside if r["moving"]]
            out.append({
                **base,
                "signature": classify(par_in, mov_in, focal, th) if span else "khong",
                "frame_from": span[0] if span else "", "frame_to": span[1] if span else "",
                "parked_px_in_span": med(par_in), "moving_px_in_span": med(mov_in),
                "parked_px_before_span": med([r["px"] for r in before if not r["moving"]]),
                "moving_px_before_span": med([r["px"] for r in before if r["moving"]]),
            })
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seqs", nargs="+")
    parser.add_argument("--thresholds", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--visibility", help="CSV tùy chọn: frame, cam, track, residual px, moving (để chọn lượt mở ảnh)")
    args = parser.parse_args()
    th = {**DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}
    table, vis = [], []
    for seq in args.seqs:
        ctx = load_context(seq, th)
        table += camera_rows(ctx)
        vis += [{"seq": ctx["seq"], **r, "px": round(r["px"], 1), "speed_ms": round(ctx["speeds"][r["track_id"]], 2)}
                for r in ctx["residuals"]]
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(table[0]))
        writer.writeheader()
        writer.writerows(table)
    if args.visibility:
        with open(args.visibility, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(vis[0]))
            writer.writeheader()
            writer.writerows(vis)
    for row in table:
        print(row)


if __name__ == "__main__":
    main()
