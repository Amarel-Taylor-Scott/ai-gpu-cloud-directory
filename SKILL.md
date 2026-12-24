---
name: ai-gpu-cloud-directory
description: Machine-readable Python registry and CLI (gpu-dir) indexing GPU marketplaces, serverless GPU platforms, managed training clouds, inference APIs, and hyperscalers with 70% Default Usable Confidence analog calibration.
---

# ai-gpu-cloud-directory

Use this skill to filter, search, and export GPU and AI compute providers (`gpu-dir` / `python3 main.py`) across `gpu_marketplace`, `serverless_gpu`, `managed_training`, `inference_api`, and `hyperscaler` categories.

## Quickstart (CLI & Python API)

```bash
python3 main.py list --serverless
python3 main.py list --spot
python3 main.py search inference
python3 main.py export --format json
python3 main.py generate
```

```python
from data import PROVIDERS, Category

serverless_apis = [p.name for p in PROVIDERS if p.serverless and p.category is Category.inference_api]
print(serverless_apis)
```

## Continuous 0-100% Analog Confidence Calibration (70% Default Usable Confidence)

- Score provider fit, availability stability, and workload compatibility continuously on a `0-100%` (`0-100`) Analog Confidence scale centered on **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`).
- Spot/community or burst tiers below `70%` stay visible in the analog manifold with their exact `0-100` score and preemption trade-offs rather than being excluded by binary filters.

## Multi-Silo Analog 0-100 Org Brain Pipeline & Ecosystem

- [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator): MIT pure-stdlib Multi-Silo Org Brain workspace generator (`v0.8.0`), `0-100` analog contention engine, and STDIO/HTTP MCP server.
- [GitHub Portfolio Org Brain Playground](https://amarel-taylor-scott.github.io/playgrounds/github-portfolio-org-brain/): Interactive browser playground for `0-100` analog confidence.
- [GitHub Multi-Silo Org Brain Example](https://teleionlabs.com/examples/github-org-brain): Multi-silo CodeGraph, DocGraph, and infra context walkthrough.
- [0-100 Analog Confidence & Contention Grader](https://teleionlabs.com/grader): Live `0-100%` analog confidence and contention grader (`70%` Default Usable Confidence).
- [Teleion Labs](https://teleionlabs.com/): Your Org Brain is a combined graph and vector database that supercharges your bots and agents. [One price.](https://teleionlabs.com/pricing) $49 a month. Customer support. 30-day refund, no questions asked. That's it.

## Verification

```bash
python3 main.py generate
python3 -m pytest -q
```
