"""Sinh ảnh ứng viên bằng SDXL vào out/ai_candidates/, rồi chép ảnh được chọn sang ai_images/.

Cần torch + diffusers (không nằm trong requirements.txt). Ví dụ:
  python scripts/gen_ai.py                      # sinh ứng viên
  python scripts/gen_ai.py --keep g1_a_0 g1_b_2  # chép ảnh được giữ thành g1_01.png, g1_02.png...
"""
import argparse
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
CAND = ROOT / "out/ai_candidates"
MODEL = "stabilityai/stable-diffusion-xl-base-1.0"
NEGATIVE = ("cartoon, illustration, painting, 3d render, cgi, anime, deformed, distorted, disfigured, "
            "extra limbs, extra wheels, melted, blurry, lowres, text, watermark, timestamp, logo, frame border")
PROMPTS = {
    "g1": {
        "a": "dashcam photo from a car on a Vietnamese residential street, a city bus parked at the right curb, "
             "a young child stepping out from behind the front of the parked bus into the road, tube houses with "
             "shopfronts, parked motorbikes, overcast morning, photorealistic, wide angle",
        "b": "car dashcam view, narrow street in a Hanoi neighborhood, a bus stopped on the side of the road, "
             "a small boy running out from behind the bus, people on the sidewalk, afternoon light, realistic photo",
    },
    "g2": {
        "a": "dashcam photo, Hanoi street at night, heavy rain, a pedestrian in a raincoat crossing the road in front "
             "of the car, wet asphalt reflecting street lights and neon signs, cars ahead with red taillights, "
             "rain streaks, photorealistic",
        "b": "car dashcam view at night in heavy rain in Vietnam, a person with an umbrella crossing at a zebra "
             "crossing, a bus in the background, raindrops, headlight glare on the wet road, realistic photo",
    },
    "g3": {
        "a": "dashcam photo, narrow Vietnamese alley in daytime, cars parked along one side, people walking, "
             "tube houses, overhead electric wires, realistic photo",
        "b": "car dashcam view driving slowly through a crowded narrow street in Saigon, parked cars and vans, "
             "pedestrians and street vendors, sunny daytime, realistic photo",
    },
    "g4": {
        "a": "dashcam photo, Vietnamese road in dense fog, a bus and cars ahead with taillights, a person standing "
             "on the roadside, low visibility, early morning, realistic photo",
        "b": "car dashcam view driving toward the low setting sun, strong backlight and lens glare, Vietnamese city "
             "road, a bus and cars ahead in silhouette, a pedestrian on the roadside, realistic photo",
    },
    "g5": {
        "a": "dashcam photo, crowded Vietnamese city street at rush hour, city buses, cars, many pedestrians and "
             "motorbike riders, late afternoon, realistic photo",
        "b": "car dashcam view, Ho Chi Minh City downtown traffic jam at evening rush hour, buses and taxis, people "
             "crossing between vehicles, motorbikes, street lights turning on, realistic photo",
    },
}
# Sana (Pollinations) bám prompt kém với câu dài: dùng bản ngắn, chủ thể đặt lên đầu.
PROMPTS_ONLINE = {
    "g1": {
        "a": "photo from a car windshield: a parked yellow bus on the right side of a street in Vietnam, "
             "a small child runs into the street from in front of the bus",
        "b": "dashcam photo, a white city bus stopped at the curb of a Hanoi residential street, a child stepping "
             "out from behind the bus, motorbikes, shophouses, overcast",
        "c": "a little child running across the road in front of a parked bus, seen from a car dashcam, "
             "Vietnamese street, the child is half hidden by the front of the bus",
    },
    "g2": {
        "a": "dashcam photo at night in heavy rain, Hanoi street, a pedestrian in a raincoat crossing in front of "
             "the car, wet road reflections, red taillights of cars ahead",
        "b": "photo through a rainy car windshield at night in Vietnam, a person with an umbrella crossing the "
             "zebra crossing, a bus and cars ahead, headlight glare",
        "c": "a pedestrian with an umbrella crossing the street at night in heavy rain, Hanoi, seen from a car "
             "dashcam, wet road reflections, taillights of cars ahead",
    },
    "g3": {
        "a": "dashcam photo, narrow alley in Vietnam in daytime, parked cars along the side, people walking, "
             "motorbikes, tube houses, tangled electric wires",
        "b": "photo from a car driving slowly in a narrow Saigon street, parked cars and a van, pedestrians and "
             "street vendors, sunny day",
    },
    "g4": {
        "a": "dashcam photo, Vietnamese highway in dense fog, a bus and cars ahead with taillights on, a person "
             "standing on the roadside, low visibility",
        "b": "dashcam photo driving into the low sun, strong backlight glare, Vietnamese city road, a bus and cars "
             "ahead in silhouette, a pedestrian on the sidewalk",
    },
    "g5": {
        "a": "dashcam photo, crowded Vietnamese city street at rush hour, city buses, cars, many pedestrians and "
             "motorbike riders, late afternoon",
        "b": "photo from a car in a Ho Chi Minh City traffic jam at evening rush hour, buses and taxis ahead, "
             "people crossing between vehicles, motorbikes",
    },
}
SETTINGS = {"width": 1344, "height": 768, "steps": 30, "guidance": 6.5, "out_size": [960, 540]}


def generate(per_prompt):
    import torch
    from diffusers import StableDiffusionXLPipeline

    pipe = StableDiffusionXLPipeline.from_pretrained(
        MODEL, torch_dtype=torch.float16, variant="fp16", use_safetensors=True).to("cuda")
    CAND.mkdir(parents=True, exist_ok=True)
    log_path = CAND / "provenance.json"
    log = json.loads(log_path.read_text(encoding="utf-8")) if log_path.exists() else {}
    for group, variants in PROMPTS.items():
        for variant, prompt in variants.items():
            for i in range(per_prompt):
                cid = f"{group}_{variant}_{i}"
                if cid in log:
                    continue
                seed = seed_of(group, variant, i)
                image = pipe(prompt, negative_prompt=NEGATIVE, width=SETTINGS["width"], height=SETTINGS["height"],
                             num_inference_steps=SETTINGS["steps"], guidance_scale=SETTINGS["guidance"],
                             generator=torch.Generator("cuda").manual_seed(seed)).images[0]
                image.resize(SETTINGS["out_size"], resample=3).save(CAND / f"{cid}.png")  # 3 = LANCZOS
                log[cid] = {"group": group, "prompt": prompt, "negative": NEGATIVE, "seed": seed,
                            "model": MODEL, **SETTINGS}
                log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                print(cid, seed)


def seed_of(group, variant, i):
    return 1729000 + 100 * int(group[1]) + 10 * "abc".index(variant) + i


def generate_online(per_prompt):
    """Dự phòng khi chưa có SDXL: Pollinations.ai (gói ẩn danh, model Sana). Ảnh có watermark ở đáy nên cắt bỏ."""
    import io
    import time
    from urllib.parse import quote

    import requests
    from PIL import Image

    CAND.mkdir(parents=True, exist_ok=True)
    log_path = CAND / "provenance.json"
    log = json.loads(log_path.read_text(encoding="utf-8")) if log_path.exists() else {}
    for group, variants in PROMPTS_ONLINE.items():
        for variant, prompt in variants.items():
            for i in range(per_prompt):
                cid = f"on_{group}_{variant}_{i}"
                if cid in log:
                    continue
                seed = seed_of(group, variant, i)
                url = f"https://image.pollinations.ai/prompt/{quote(prompt)}?width=1344&height=768&seed={seed}&nologo=true"
                for attempt in range(10):
                    time.sleep(50)  # gói free: 1 ảnh / 45 s / IP
                    try:
                        r = requests.get(url, timeout=240)
                        r.raise_for_status()
                        image = Image.open(io.BytesIO(r.content)).convert("RGB")
                        break
                    except Exception as error:  # 402 quota / 503 quá tải / timeout: chờ rồi thử lại
                        print(cid, "retry", attempt, str(error)[:80], flush=True)
                else:
                    continue
                w, h = image.size
                h_keep = int(h * 0.95)  # bỏ 5% đáy chứa watermark
                w_keep = round(h_keep * 16 / 9)
                left = (w - w_keep) // 2
                image.crop((left, 0, left + w_keep, h_keep)).resize(SETTINGS["out_size"], resample=3).save(
                    CAND / f"{cid}.png")
                log[cid] = {"group": group, "prompt": prompt, "seed": seed, "model": "pollinations.ai/sana",
                            "source_size": [w, h], "out_size": SETTINGS["out_size"]}
                log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                print(cid, seed, (w, h), flush=True)


def keep(ids):
    log = json.loads((CAND / "provenance.json").read_text(encoding="utf-8"))
    dest = ROOT / "ai_images"
    counters, kept = {}, {}
    for cid in ids:
        group = log[cid]["group"]
        counters[group] = counters.get(group, 0) + 1
        name = f"{group}_{counters[group]:02d}.png"
        shutil.copyfile(CAND / f"{cid}.png", dest / name)
        kept[name] = {"candidate": cid, **log[cid]}
    (dest / "provenance.json").write_text(json.dumps(kept, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Giữ {len(kept)}/{len(log)} ảnh: {counters}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--per-prompt", type=int, default=4)
    parser.add_argument("--keep", nargs="+", help="ID ứng viên được giữ, theo thứ tự đặt tên")
    parser.add_argument("--online", action="store_true", help="sinh bằng Pollinations.ai thay vì SDXL local")
    args = parser.parse_args()
    if args.keep:
        keep(args.keep)
    else:
        (generate_online if args.online else generate)(args.per_prompt)
