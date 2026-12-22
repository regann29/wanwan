---
name: setup
description: Check or prepare a local Wan2.2 install (GPU, packages, model weights). Use before the first generation or when a run fails on a missing dependency or checkpoint.
---
# Wan2.2 setup

1. Ask for the Wan2.2 folder (it contains `generate.py`), or ask before cloning https://github.com/Wan-Video/Wan2.2.
2. Check `nvidia-smi` and the Python/torch version (torch 2.4.0 or newer). Without an NVIDIA GPU, say the models cannot run here and stop.
3. Match GPU memory to a model:
   - 24 GB or more: `ti2v-5B` with `--low_vram`.
   - 80 GB or more, or multiple GPUs: the 14B models.
4. Show the install and download commands, and run them only after the user agrees. They are large.
   - `pip install -r requirements.txt` (install `flash_attn` last if it fails)
   - Speech: also `requirements_s2v.txt`. Animate: also `requirements_animate.txt`.
   - `huggingface-cli download Wan-AI/Wan2.2-<MODEL> --local-dir ./Wan2.2-<MODEL>`
     where MODEL is T2V-A14B, I2V-A14B, TI2V-5B, S2V-14B or Animate-14B.
