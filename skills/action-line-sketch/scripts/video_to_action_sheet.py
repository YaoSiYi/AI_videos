#!/usr/bin/env python3
"""Create a black-line action sheet with red/blue motion arrows.

This MVP intentionally has no third-party dependency. It consumes sampled frame
names plus pose landmarks and emits a PNG action sheet for review or prompting.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import zlib
from pathlib import Path


BLACK = (18, 18, 18)
GRAY = (210, 210, 210)
LIGHT_GRAY = (240, 240, 240)
RED = (220, 38, 38)
BLUE = (37, 99, 235)
WHITE = (255, 255, 255)

SKELETON = [
    ("left_shoulder", "right_shoulder"),
    ("left_shoulder", "left_elbow"),
    ("left_elbow", "left_wrist"),
    ("right_shoulder", "right_elbow"),
    ("right_elbow", "right_wrist"),
    ("left_shoulder", "left_hip"),
    ("right_shoulder", "right_hip"),
    ("left_hip", "right_hip"),
    ("left_hip", "left_knee"),
    ("left_knee", "left_ankle"),
    ("right_hip", "right_knee"),
    ("right_knee", "right_ankle"),
]

PRIMARY_JOINTS = [
    "left_wrist",
    "right_wrist",
    "left_elbow",
    "right_elbow",
    "left_ankle",
    "right_ankle",
    "left_knee",
    "right_knee",
]

SUPPORT_JOINTS = [
    "left_hip",
    "right_hip",
    "left_shoulder",
    "right_shoulder",
]


class Canvas:
    def __init__(self, width: int, height: int, color=WHITE):
        self.width = width
        self.height = height
        self.pixels = bytearray(color * width * height)

    def set(self, x: int, y: int, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i : i + 3] = bytes(color)

    def line(self, x1, y1, x2, y2, color=BLACK, thickness=1):
        x1, y1, x2, y2 = map(lambda value: int(round(value)), (x1, y1, x2, y2))
        dx = abs(x2 - x1)
        dy = -abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx + dy
        x, y = x1, y1
        radius = max(0, thickness // 2)
        while True:
            for oy in range(-radius, radius + 1):
                for ox in range(-radius, radius + 1):
                    self.set(x + ox, y + oy, color)
            if x == x2 and y == y2:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x += sx
            if e2 <= dx:
                err += dx
                y += sy

    def rect(self, x1, y1, x2, y2, color=GRAY, thickness=1):
        self.line(x1, y1, x2, y1, color, thickness)
        self.line(x2, y1, x2, y2, color, thickness)
        self.line(x2, y2, x1, y2, color, thickness)
        self.line(x1, y2, x1, y1, color, thickness)

    def circle(self, cx, cy, radius, color=BLACK):
        cx, cy, radius = int(round(cx)), int(round(cy)), int(round(radius))
        for y in range(cy - radius, cy + radius + 1):
            for x in range(cx - radius, cx + radius + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius**2:
                    self.set(x, y, color)

    def arrow(self, x1, y1, x2, y2, color, thickness=3):
        self.line(x1, y1, x2, y2, color, thickness)
        angle = math.atan2(y2 - y1, x2 - x1)
        head = max(10, thickness * 5)
        spread = math.radians(28)
        for sign in (-1, 1):
            hx = x2 - head * math.cos(angle + sign * spread)
            hy = y2 - head * math.sin(angle + sign * spread)
            self.line(x2, y2, hx, hy, color, thickness)

    def save_png(self, path: Path):
        rows = []
        row_size = self.width * 3
        for y in range(self.height):
            start = y * row_size
            rows.append(b"\x00" + bytes(self.pixels[start : start + row_size]))
        raw = b"".join(rows)

        def chunk(kind, payload):
            return (
                struct.pack(">I", len(payload))
                + kind
                + payload
                + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
            )

        path.write_bytes(
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", self.width, self.height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b"")
        )


def png_size(path: Path) -> tuple[int, int] | None:
    try:
        data = path.read_bytes()[:32]
    except FileNotFoundError:
        return None
    if data.startswith(b"\x89PNG\r\n\x1a\n") and data[12:16] == b"IHDR":
        return struct.unpack(">II", data[16:24])
    return None


def normalize_landmarks(raw):
    landmarks = {}
    for name, value in raw.items():
        if isinstance(value, dict):
            x, y = value.get("x"), value.get("y")
        else:
            x, y = value[:2]
        if x is not None and y is not None:
            landmarks[name] = (float(x), float(y))
    return landmarks


def load_pose_frames(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    frames = data.get("frames", data if isinstance(data, list) else [])
    normalized = []
    for idx, frame in enumerate(frames):
        landmarks = normalize_landmarks(frame.get("landmarks", {}))
        if landmarks:
            normalized.append(
                {
                    "index": frame.get("index", idx),
                    "frame": frame.get("frame") or frame.get("image") or f"frame_{idx:03d}.png",
                    "landmarks": landmarks,
                }
            )
    if not normalized:
        raise SystemExit(f"No pose frames found in {path}")
    return normalized


def bounds_for_frames(frames):
    xs, ys = [], []
    for frame in frames:
        for x, y in frame["landmarks"].values():
            xs.append(x)
            ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)


def transform(point, bounds, panel):
    min_x, min_y, max_x, max_y = bounds
    x, y = point
    px, py, pw, ph = panel
    margin = 28
    span_x = max(1, max_x - min_x)
    span_y = max(1, max_y - min_y)
    scale = min((pw - margin * 2) / span_x, (ph - margin * 2) / span_y)
    used_w = span_x * scale
    used_h = span_y * scale
    ox = px + (pw - used_w) / 2
    oy = py + (ph - used_h) / 2
    return ox + (x - min_x) * scale, oy + (y - min_y) * scale


def displacement(prev, current, joint):
    if joint not in prev["landmarks"] or joint not in current["landmarks"]:
        return None
    x1, y1 = prev["landmarks"][joint]
    x2, y2 = current["landmarks"][joint]
    return joint, x1, y1, x2, y2, math.hypot(x2 - x1, y2 - y1)


def strongest_motion(prev, current, joints):
    moves = [displacement(prev, current, joint) for joint in joints]
    moves = [move for move in moves if move and move[-1] >= 8]
    return max(moves, key=lambda move: move[-1]) if moves else None


def center_of(names, landmarks):
    pts = [landmarks[name] for name in names if name in landmarks]
    if not pts:
        return None
    return sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)


def draw_frame(canvas, frame, prev, panel, bounds):
    px, py, pw, ph = panel
    canvas.rect(px, py, px + pw - 1, py + ph - 1, GRAY, 1)
    for offset in range(24, int(ph), 48):
        canvas.line(px + 1, py + offset, px + pw - 2, py + offset, LIGHT_GRAY, 1)

    landmarks = frame["landmarks"]
    for a, b in SKELETON:
        if a in landmarks and b in landmarks:
            ax, ay = transform(landmarks[a], bounds, panel)
            bx, by = transform(landmarks[b], bounds, panel)
            canvas.line(ax, ay, bx, by, BLACK, 3)

    for point in landmarks.values():
        x, y = transform(point, bounds, panel)
        canvas.circle(x, y, 4, BLACK)

    primary = support = None
    if prev:
        primary = strongest_motion(prev, frame, PRIMARY_JOINTS)
        support = strongest_motion(prev, frame, SUPPORT_JOINTS)
        if primary:
            _, x1, y1, x2, y2, _ = primary
            ax1, ay1 = transform((x1, y1), bounds, panel)
            ax2, ay2 = transform((x2, y2), bounds, panel)
            canvas.arrow(ax1, ay1, ax2, ay2, RED, 4)
        prev_center = center_of(["left_hip", "right_hip"], prev["landmarks"])
        curr_center = center_of(["left_hip", "right_hip"], frame["landmarks"])
        if curr_center and prev_center and math.hypot(curr_center[0] - prev_center[0], curr_center[1] - prev_center[1]) >= 4:
            bx1, by1 = transform(prev_center, bounds, panel)
            bx2, by2 = transform(curr_center, bounds, panel)
            canvas.arrow(bx1, by1, bx2, by2, BLUE, 3)
        elif support:
            _, x1, y1, x2, y2, _ = support
            bx1, by1 = transform((x1, y1), bounds, panel)
            bx2, by2 = transform((x2, y2), bounds, panel)
            canvas.arrow(bx1, by1, bx2, by2, BLUE, 3)
    return primary, support


def make_action_sheet(frames, output_dir: Path, cols: int, panel_width: int, panel_height: int):
    rows = math.ceil(len(frames) / cols)
    canvas = Canvas(cols * panel_width, rows * panel_height, WHITE)
    bounds = bounds_for_frames(frames)
    primary_count = 0
    support_count = 0
    motion_notes = []

    for idx, frame in enumerate(frames):
        col = idx % cols
        row = idx // cols
        panel = (col * panel_width, row * panel_height, panel_width, panel_height)
        primary, support = draw_frame(canvas, frame, frames[idx - 1] if idx else None, panel, bounds)
        if primary:
            primary_count += 1
            motion_notes.append({"frame": frame["frame"], "primary_joint": primary[0], "distance": round(primary[-1], 2)})
        if support:
            support_count += 1

    output_dir.mkdir(parents=True, exist_ok=True)
    canvas.save_png(output_dir / "action_sheet.png")
    (output_dir / "motion_summary.json").write_text(
        json.dumps(
            {
                "frame_count": len(frames),
                "primary_motion_count": primary_count,
                "support_motion_count": support_count,
                "motion_notes": motion_notes,
                "style": "white background, black pose line art, red primary motion arrows, blue support/center arrows",
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (output_dir / "action_prompt.md").write_text(
        "# Action Reconstruction Prompt\n\n"
        "Use the action sheet as a motion reference. Preserve the pose order, body direction, "
        "red-arrow primary motion, and blue-arrow weight shift/support direction.\n",
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(description="Build a black-line action sheet from pose landmarks.")
    parser.add_argument("--frames-dir", type=Path, required=True, help="Directory containing sampled frame image files.")
    parser.add_argument("--pose-json", type=Path, required=True, help="JSON with frames[].landmarks.")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--cols", type=int, default=4)
    parser.add_argument("--panel-width", type=int, default=320)
    parser.add_argument("--panel-height", type=int, default=240)
    args = parser.parse_args()

    if not args.frames_dir.exists():
        raise SystemExit(f"Frames directory not found: {args.frames_dir}")
    frames = load_pose_frames(args.pose_json)

    first_size = png_size(args.frames_dir / frames[0]["frame"])
    if first_size and (args.panel_width, args.panel_height) == (320, 240):
        args.panel_width, args.panel_height = first_size

    make_action_sheet(frames, args.output_dir, max(1, args.cols), args.panel_width, args.panel_height)
    print(f"Wrote {args.output_dir / 'action_sheet.png'}")
    print(f"Wrote {args.output_dir / 'motion_summary.json'}")
    print(f"Wrote {args.output_dir / 'action_prompt.md'}")


if __name__ == "__main__":
    main()
