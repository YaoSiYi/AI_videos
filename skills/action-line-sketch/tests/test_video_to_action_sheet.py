import json
import subprocess
import sys
import tempfile
import unittest
import struct
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "video_to_action_sheet.py"


def write_blank_png(path, width=320, height=240):
    raw = b"".join(b"\x00" + (b"\xff\xff\xff" * width) for _ in range(height))
    compressed = zlib.compress(raw)

    def chunk(kind, payload):
        return (
            struct.pack(">I", len(payload))
            + kind
            + payload
            + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
        )

    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", compressed)
        + chunk(b"IEND", b"")
    )


def read_rgb_png(path):
    data = path.read_bytes()
    assert data.startswith(b"\x89PNG\r\n\x1a\n")
    offset = 8
    width = height = None
    payloads = []
    while offset < len(data):
        size = struct.unpack(">I", data[offset : offset + 4])[0]
        kind = data[offset + 4 : offset + 8]
        payload = data[offset + 8 : offset + 8 + size]
        offset += 12 + size
        if kind == b"IHDR":
            width, height, bit_depth, color_type, *_ = struct.unpack(">IIBBBBB", payload)
            assert bit_depth == 8
            assert color_type == 2
        elif kind == b"IDAT":
            payloads.append(payload)
        elif kind == b"IEND":
            break

    raw = zlib.decompress(b"".join(payloads))
    row_size = width * 3
    pixels = []
    cursor = 0
    for _ in range(height):
        filter_type = raw[cursor]
        assert filter_type == 0
        cursor += 1
        row = raw[cursor : cursor + row_size]
        cursor += row_size
        pixels.extend(tuple(row[i : i + 3]) for i in range(0, len(row), 3))
    return pixels


class ActionSheetTests(unittest.TestCase):
    def test_builds_action_sheet_from_frames_and_pose_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            frames_dir = tmp_path / "frames"
            frames_dir.mkdir()

            for idx in range(3):
                write_blank_png(frames_dir / f"frame_{idx:03d}.png")

            pose_data = {
                "frames": [
                    {
                        "frame": "frame_000.png",
                        "landmarks": {
                            "left_shoulder": [120, 80],
                            "right_shoulder": [180, 80],
                            "left_elbow": [112, 120],
                            "right_elbow": [188, 120],
                            "left_wrist": [108, 160],
                            "right_wrist": [192, 160],
                            "left_hip": [130, 150],
                            "right_hip": [170, 150],
                            "left_knee": [125, 195],
                            "right_knee": [175, 195],
                        },
                    },
                    {
                        "frame": "frame_001.png",
                        "landmarks": {
                            "left_shoulder": [128, 78],
                            "right_shoulder": [188, 78],
                            "left_elbow": [128, 112],
                            "right_elbow": [212, 102],
                            "left_wrist": [128, 150],
                            "right_wrist": [238, 82],
                            "left_hip": [138, 148],
                            "right_hip": [178, 148],
                            "left_knee": [132, 195],
                            "right_knee": [182, 195],
                        },
                    },
                    {
                        "frame": "frame_002.png",
                        "landmarks": {
                            "left_shoulder": [136, 76],
                            "right_shoulder": [196, 76],
                            "left_elbow": [144, 108],
                            "right_elbow": [230, 96],
                            "left_wrist": [150, 144],
                            "right_wrist": [268, 68],
                            "left_hip": [146, 146],
                            "right_hip": [186, 146],
                            "left_knee": [142, 195],
                            "right_knee": [194, 195],
                        },
                    },
                ]
            }
            pose_json = tmp_path / "pose.json"
            pose_json.write_text(json.dumps(pose_data), encoding="utf-8")

            output_dir = tmp_path / "out"
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--frames-dir",
                    str(frames_dir),
                    "--pose-json",
                    str(pose_json),
                    "--output-dir",
                    str(output_dir),
                    "--cols",
                    "3",
                ],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((output_dir / "action_sheet.png").exists())
            self.assertTrue((output_dir / "motion_summary.json").exists())

            summary = json.loads((output_dir / "motion_summary.json").read_text())
            self.assertEqual(summary["frame_count"], 3)
            self.assertGreaterEqual(summary["primary_motion_count"], 1)
            self.assertGreaterEqual(summary["support_motion_count"], 1)

            pixels = read_rgb_png(output_dir / "action_sheet.png")
            red_pixels = sum(1 for r, g, b in pixels if r > 180 and g < 90 and b < 90)
            blue_pixels = sum(1 for r, g, b in pixels if b > 150 and r < 100 and g < 170)
            self.assertGreater(red_pixels, 20)
            self.assertGreater(blue_pixels, 20)


if __name__ == "__main__":
    unittest.main()
