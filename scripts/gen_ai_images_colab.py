# Chạy trên Google Colab (Runtime -> Change runtime type -> T4 GPU). Dán cả file vào một ô và chạy.
# Sinh 8 ảnh ứng viên cho mỗi nhóm G1–G5 bằng SDXL base 1.0, kèm meta.json ghi prompt và seed.
# Mất khoảng 10–15 phút. Xong thì tải ai_candidates.zip ở thanh Files bên trái.
import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "diffusers", "transformers", "accelerate"], check=True)

import json, os, time, shutil
import torch
from diffusers import StableDiffusionXLPipeline, AutoencoderKL

MODEL = "stabilityai/stable-diffusion-xl-base-1.0"
N = 8
STYLE = (", photorealistic, wide angle car dashboard camera view, eye level from driver seat, road ahead, "
         "realistic proportions, sharp focus")
NEG = ("cartoon, illustration, painting, anime, 3d render, cgi, deformed body, extra limbs, distorted face, "
       "warped wheels, melted car, duplicate, text, watermark, logo, blurry, aerial view, top-down view, fisheye")
PROMPTS = {
    "g1": "dashcam photo, Vietnamese residential street, a large city bus parked at the curb on the right, a young child "
          "stepping out from behind the front of the parked bus into the road, motorbikes parked, daytime overcast",
    "g2": "dashcam photo, Hanoi street at night, heavy rain, raindrops, a pedestrian with umbrella crossing the road in "
          "front of the car, wet asphalt with reflections of street lights and shop signs, cars ahead with red tail lights",
    "g3": "dashcam photo, narrow Vietnamese alley in daytime, cars parked along both sides, several people walking, "
          "houses with balconies and shop fronts, motorbikes",
    "g4": "dashcam photo, Vietnamese highway in dense morning fog, a bus and cars ahead with lights on, a person standing "
          "on the roadside, low visibility, grey atmosphere",
    "g5": "dashcam photo, crowded Vietnamese city street at evening rush hour, a city bus, many cars, pedestrians on the "
          "sidewalk and crossing, motorbikes, traffic jam, Ho Chi Minh City",
}

# VAE fp16-fix tránh ảnh đen/NaN khi chạy SDXL ở float16.
vae = AutoencoderKL.from_pretrained("madebyollin/sdxl-vae-fp16-fix", torch_dtype=torch.float16)
pipe = StableDiffusionXLPipeline.from_pretrained(MODEL, vae=vae, torch_dtype=torch.float16, variant="fp16",
                                                 use_safetensors=True).to("cuda")
pipe.set_progress_bar_config(disable=True)

out = "ai_candidates"
os.makedirs(out, exist_ok=True)
meta = []
for g, p in PROMPTS.items():
    for i in range(N):
        seed = 1700 + 100 * int(g[1]) + i
        t = time.time()
        img = pipe(p + STYLE, negative_prompt=NEG, width=1024, height=576, num_inference_steps=30, guidance_scale=7.0,
                   generator=torch.Generator("cuda").manual_seed(seed)).images[0]
        name = f"{g}_c{i:02d}.png"
        img.save(f"{out}/{name}")
        meta.append({"file": name, "group": g, "seed": seed, "prompt": p + STYLE, "negative": NEG, "model": MODEL,
                     "vae": "madebyollin/sdxl-vae-fp16-fix", "steps": 30, "guidance": 7.0, "size": [1024, 576]})
        print(name, f"{time.time() - t:.1f}s", flush=True)
json.dump(meta, open(f"{out}/meta.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
shutil.make_archive("ai_candidates", "zip", out)
print("Xong: tải ai_candidates.zip ở thanh Files")
