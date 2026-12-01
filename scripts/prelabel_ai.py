"""Gán box nháp cho ai_images/ bằng Faster R-CNN (COCO), soát tay rồi xuất ai_images/boxes.xml.

  python scripts/prelabel_ai.py detect   # -> out/ai_boxes.json (sửa tay được) + out/ai_overlay/
  python scripts/prelabel_ai.py export   # out/ai_boxes.json -> ai_images/boxes.xml, kiểm bằng parse_xml
  python scripts/prelabel_ai.py overlay  # vẽ lại out/ai_overlay/ từ out/ai_boxes.json sau khi sửa
Lệnh detect cần torch + torchvision (không nằm trong requirements.txt).
"""
import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml, write_xml  # noqa: E402
from simkit.io import configure_cli_output  # noqa: E402
from simkit.labels import ROAD  # noqa: E402

IMAGES = ROOT / "ai_images"
BOXES = ROOT / "out/ai_boxes.json"
OVERLAY = ROOT / "out/ai_overlay"
TITLE = "Day17-ai-images"  # phải trùng title trong scripts/label_ai.py
COCO_TO_ROAD = {"person": "person", "car": "car", "truck": "car", "bus": "bus"}  # không gán xe máy, xe đạp
COLORS = {"person": "red", "car": "deepskyblue", "bus": "gold"}
MIN_SCORE, MIN_AREA = 0.5, 400  # bỏ vật nhỏ hơn khoảng 20x20 px


def image_sizes():
    sizes = {}
    for path in sorted(IMAGES.iterdir()):
        if path.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            with Image.open(path) as image:
                sizes[path.name] = image.size
    return sizes


def detect():
    import torch
    from torchvision.models.detection import FasterRCNN_ResNet50_FPN_V2_Weights, fasterrcnn_resnet50_fpn_v2
    from torchvision.ops import nms

    weights = FasterRCNN_ResNet50_FPN_V2_Weights.COCO_V1
    names = weights.meta["categories"]
    model = fasterrcnn_resnet50_fpn_v2(weights=weights, box_score_thresh=MIN_SCORE).eval().cuda()
    result = {}
    for name in image_sizes():
        with Image.open(IMAGES / name) as image:
            tensor = weights.transforms()(image.convert("RGB")).cuda()
        with torch.no_grad():
            out = model([tensor])[0]
        keep = [i for i, label in enumerate(out["labels"].tolist()) if names[label] in COCO_TO_ROAD]
        boxes, scores = out["boxes"][keep], out["scores"][keep]
        labels = [COCO_TO_ROAD[names[out["labels"][i]]] for i in keep]
        # car/truck/bus của cùng một xe hay bị trùng: NMS chung cho các lớp xe, riêng cho person.
        groups = torch.tensor([label == "person" for label in labels], dtype=torch.float32, device=boxes.device)
        kept = nms(boxes + groups[:, None] * 10000, scores, 0.6).tolist() if keep else []
        rows = []
        for i in sorted(kept):
            x1, y1, x2, y2 = (round(v, 1) for v in boxes[i].tolist())
            if (x2 - x1) * (y2 - y1) >= MIN_AREA:
                rows.append({"label": labels[i], "bounds": [x1, y1, x2, y2], "score": round(scores[i].item(), 3)})
        result[name] = rows
        print(name, len(rows))
    BOXES.parent.mkdir(exist_ok=True)
    BOXES.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    overlay()


def overlay():
    OVERLAY.mkdir(parents=True, exist_ok=True)
    for name, rows in json.loads(BOXES.read_text(encoding="utf-8")).items():
        with Image.open(IMAGES / name) as image:
            canvas = image.convert("RGB")
        draw = ImageDraw.Draw(canvas)
        for i, row in enumerate(rows):
            draw.rectangle(row["bounds"], outline=COLORS[row["label"]], width=2)
            draw.text((row["bounds"][0] + 2, row["bounds"][1] + 1), f"{i} {row['label'][0]}", fill=COLORS[row["label"]])
        canvas.save(OVERLAY / name)


def occluded(row, rows):
    """Bị che nếu một box khác ở gần camera hơn (đáy thấp hơn) phủ >= 20% box này. Ghi đè bằng "occluded" trong JSON."""
    if "occluded" in row:
        return row["occluded"]
    x1, y1, x2, y2 = row["bounds"]
    for other in rows:
        a1, b1, a2, b2 = other["bounds"]
        inter = max(0, min(x2, a2) - max(x1, a1)) * max(0, min(y2, b2) - max(y1, b1))
        if other is not row and b2 > y2 + 2 and inter >= 0.2 * (x2 - x1) * (y2 - y1):
            return True
    return False


def export():
    sizes = image_sizes()
    data = json.loads(BOXES.read_text(encoding="utf-8"))
    assert data.keys() == sizes.keys(), f"Danh sách ảnh lệch: {sorted(data.keys() ^ sizes.keys())}"
    found = {}
    for name, rows in data.items():
        w, h = sizes[name]
        found[name] = []
        for row in rows:
            x1, y1, x2, y2 = row["bounds"]
            bounds = [round(max(0, x1), 2), round(max(0, y1), 2), round(min(w, x2), 2), round(min(h, y2), 2)]
            truncated = bounds[0] <= 1 or bounds[1] <= 1 or bounds[2] >= w - 1 or bounds[3] >= h - 1
            found[name].append({"label": row["label"], "bounds": bounds,
                                "occluded": "1" if occluded(row, rows) else "0",
                                "attributes": {"truncated": "true" if truncated else "false"}})
    out = IMAGES / "boxes.xml"
    write_xml(out, TITLE, sizes, found)
    parsed = parse_xml(out, TITLE, sizes, ROAD)
    counts = {label: sum(b["label"] == label for boxes in parsed.values() for b in boxes) for label in ROAD}
    print(f"{out}: {len(parsed)} ảnh, {counts}")


if __name__ == "__main__":
    configure_cli_output()
    {"detect": detect, "export": export, "overlay": overlay}[sys.argv[1]]()
