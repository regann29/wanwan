---
name: animate
description: Animate a character image with the motion of a video, or replace the person in a video with a character, using Wan2.2-Animate. Use for character animation or replacement.
---
# Wan-Animate

Ask which mode: **animation** (the character copies the video's motion) or **replacement** (the character replaces the person in the video).
Only use a real person's image or video with their permission.

1. Preprocess, from the Wan2.2 folder:

```bash
python ./wan/modules/animate/preprocess/preprocess_data.py \
  --ckpt_path <CKPT>/process_checkpoint --video_path <VIDEO> --refer_path <IMAGE> \
  --save_path <OUT> --resolution_area 1280 720 <MODE_FLAGS>
```
   - Animation: `--retarget_flag`, plus `--use_flux` if the pose is not front-facing.
   - Replacement: `--replace_flag --iterations 3 --k 7 --w_len 1 --h_len 1`

2. Generate (add `--run` after the user agrees):

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/wan_run.py" --repo <WAN_DIR> --task animate-14B \
  --ckpt_dir <CKPT> --src_root_path <OUT> --refert_num 1
```
   For replacement, add `--replace_flag --use_relighting_lora`.
