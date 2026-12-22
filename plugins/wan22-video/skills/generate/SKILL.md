---
name: generate
description: Generate a video with a local Wan2.2 from text, from an image, or from an image plus speech or audio. Use when the user asks to make, generate or render a video.
---
# Generate a video

Pick the task from the inputs:

| Inputs | 24 GB GPU | 80 GB or multi-GPU |
|---|---|---|
| Text | ti2v-5B | t2v-A14B |
| Image and text | ti2v-5B | i2v-A14B |
| Image and audio or speech | not listed for 24 GB | s2v-14B |

For a driving video plus a character image, use the `animate` skill.

Run the wrapper without `--run` first, show the command, and add `--run` once the user agrees:

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/wan_run.py" --repo <WAN_DIR> --task <TASK> \
  --ckpt_dir <CKPT> --prompt "<PROMPT>" [--image <FILE>] [--audio <FILE>] \
  [--size 1280*720] [--gpus N] [--low_vram]
```

- Quote sizes (`"1280*704"`). ti2v-5B uses 1280*704 or 704*1280.
- Use absolute paths for inputs.
- Pass other `generate.py` options (`--base_seed`, `--sample_steps`, `--save_file`) as they are.
- Runs are long. Run in the background with a log file and report the saved file path.
- On out of memory, add `--low_vram` or choose a smaller size.
