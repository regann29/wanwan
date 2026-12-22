# wan22-tools

A Claude Code plugin marketplace for running Wan2.2. It contains no model code or weights; it calls your own Wan2.2 folder.

## Test locally
    /plugin marketplace add /path/to/wan22-marketplace
    /plugin install wan22-video@wan22-tools

## Publish
1. Put your name in `.claude-plugin/marketplace.json`.
2. Push this folder to a GitHub repository.
3. Users run `/plugin marketplace add <owner>/<repo>`.

## Needs
Python, an NVIDIA GPU (24 GB or more), and the Wan2.2 code and weights.
