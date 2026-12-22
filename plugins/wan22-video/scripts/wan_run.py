#!/usr/bin/env python3
"""Check inputs and build a Wan2.2 generate.py command. Prints it; runs only with --run.
Unknown options are passed through to generate.py."""
import argparse, os, shlex, subprocess, sys

LAND = ["1280*720", "720*1280"]
A14B = LAND + ["832*480", "480*832"]
TASKS = {
    "t2v-A14B": {"sizes": A14B, "need": []},
    "i2v-A14B": {"sizes": A14B, "need": ["image"]},
    "ti2v-5B": {"sizes": ["1280*704", "704*1280"], "need": []},
    "s2v-14B": {"sizes": A14B + ["1024*704", "704*1024", "1280*704", "704*1280"], "need": ["image"]},
    "animate-14B": {"sizes": LAND, "need": ["src_root_path"]},
}

def main():
    p = argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument("--repo", required=True, help="Wan2.2 folder containing generate.py")
    p.add_argument("--task", required=True, choices=TASKS)
    p.add_argument("--ckpt_dir", required=True)
    p.add_argument("--size")
    p.add_argument("--prompt")
    p.add_argument("--image")
    p.add_argument("--audio")
    p.add_argument("--src_root_path")
    p.add_argument("--enable_tts", action="store_true")
    p.add_argument("--frame_num", type=int)
    p.add_argument("--gpus", type=int, default=1)
    p.add_argument("--low_vram", action="store_true")
    p.add_argument("--run", action="store_true")
    a, extra = p.parse_known_args()
    spec, errors = TASKS[a.task], []

    size = a.size or spec["sizes"][0]
    if size not in spec["sizes"]:
        errors.append(f"size {size} not supported; use one of {', '.join(spec['sizes'])}")
    # generate.py silently falls back to its example files, so require real inputs.
    for name in spec["need"]:
        if not getattr(a, name):
            errors.append(f"--{name} is required for {a.task}")
    if a.task != "animate-14B" and not a.prompt:
        errors.append("--prompt is required")
    if a.task == "s2v-14B":
        if not a.audio and not a.enable_tts:
            errors.append("give --audio, or --enable_tts")
        if a.enable_tts and not {"--tts_prompt_audio", "--tts_text"} <= set(extra):
            errors.append("TTS needs --tts_prompt_audio and --tts_text")
    if a.frame_num and (a.frame_num - 1) % 4:
        errors.append("--frame_num must be 4n+1 (for example 81)")
    if not os.path.isfile(os.path.join(a.repo, "generate.py")):
        errors.append("generate.py not found in --repo")
    # Relative paths are resolved from the repo folder, where generate.py runs.
    for name in ("ckpt_dir", "image", "audio", "src_root_path"):
        value = getattr(a, name)
        if value and not os.path.exists(os.path.join(a.repo, value)):
            errors.append(f"--{name} not found: {value}")
    if errors:
        sys.exit("\n".join("ERROR: " + e for e in errors))

    cmd = [sys.executable, "generate.py"]
    if a.gpus > 1:
        cmd = [sys.executable, "-m", "torch.distributed.run", f"--nproc_per_node={a.gpus}",
               "generate.py", "--dit_fsdp", "--t5_fsdp", "--ulysses_size", str(a.gpus)]
    cmd += ["--task", a.task, "--ckpt_dir", a.ckpt_dir, "--size", size]
    for name in ("prompt", "image", "audio", "src_root_path", "frame_num"):
        if getattr(a, name):
            cmd += [f"--{name}", str(getattr(a, name))]
    if a.enable_tts:
        cmd.append("--enable_tts")
    if a.low_vram:
        cmd += ["--offload_model", "True", "--convert_model_dtype"]
        if a.gpus == 1:
            cmd.append("--t5_cpu")
    cmd += extra
    print(shlex.join(cmd), flush=True)
    if a.run:
        sys.exit(subprocess.run(cmd, cwd=a.repo).returncode)

if __name__ == "__main__":
    main()
