"""GPU & AI Cloud Directory — curated registry.

A catalog of cloud providers for AI/ML compute: GPU marketplaces, serverless-GPU
platforms, managed-training / bare-metal GPU clouds, model-inference APIs, and
hyperscaler GPU offerings. Entries are public commercial services catalogued with
links — nothing is vendored here.

Each entry records: name, category, whether it offers serverless/on-demand
functions, whether it has a spot/community (cheaper, preemptible) tier, a short
note, and a homepage. Pricing and availability change constantly — ALWAYS check
the provider for current GPUs and prices. Curation is best-effort and
community-correctable via PRs; uncertain entries are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    gpu_marketplace = "gpu_marketplace"
    serverless_gpu = "serverless_gpu"
    managed_training = "managed_training"
    inference_api = "inference_api"
    hyperscaler = "hyperscaler"

    @property
    def label(self) -> str:
        return {
            "gpu_marketplace": "GPU Marketplaces (rent by the hour)",
            "serverless_gpu": "Serverless GPU Platforms",
            "managed_training": "Managed Training / Bare-Metal Clouds",
            "inference_api": "Model Inference APIs",
            "hyperscaler": "Hyperscalers",
        }[self.value]


@dataclass(frozen=True)
class Provider:
    name: str
    category: Category
    homepage: str
    serverless: bool = False   # serverless / pay-per-second functions
    spot: bool = False         # spot / community / preemptible tier
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public GPU/AI cloud providers (links only).
# All are commercial services; verify current GPUs/pricing on each homepage.
# ---------------------------------------------------------------------------
PROVIDERS: list[Provider] = [
    # --- GPU marketplaces ---
    Provider("RunPod", Category.gpu_marketplace, "https://www.runpod.io",
             serverless=True, spot=True,
             note="Community + secure GPU cloud with pods and serverless endpoints.",
             tags=("pods", "serverless", "popular")),
    Provider("Vast.ai", Category.gpu_marketplace, "https://vast.ai", spot=True,
             note="Marketplace renting GPUs from many hosts; very low spot prices.",
             tags=("marketplace", "cheap")),
    Provider("TensorDock", Category.gpu_marketplace, "https://www.tensordock.com", spot=True,
             note="GPU marketplace with on-demand and spot instances.",
             tags=("marketplace",)),
    Provider("Cudo Compute", Category.gpu_marketplace, "https://www.cudocompute.com", spot=True,
             note="Distributed GPU/CPU marketplace.",
             tags=("marketplace", "distributed")),
    Provider("Paperspace", Category.gpu_marketplace, "https://www.paperspace.com",
             note="GPU machines + Gradient notebooks (now part of DigitalOcean).",
             tags=("notebooks", "digitalocean")),
    Provider("Hyperbolic", Category.gpu_marketplace, "https://hyperbolic.xyz", serverless=True, spot=True,
             note="Open-access GPU marketplace + inference.",
             tags=("marketplace", "inference")),

    # --- Serverless GPU platforms ---
    Provider("Modal", Category.serverless_gpu, "https://modal.com", serverless=True,
             note="Run Python functions/containers on GPUs with pay-per-second billing.",
             tags=("python", "functions", "popular")),
    Provider("Beam", Category.serverless_gpu, "https://www.beam.cloud", serverless=True,
             note="Serverless GPU runtime for AI workloads.",
             tags=("serverless",)),
    Provider("Fal", Category.serverless_gpu, "https://fal.ai", serverless=True,
             note="Serverless platform optimized for generative media inference.",
             tags=("generative-media", "fast")),
    Provider("Replicate", Category.serverless_gpu, "https://replicate.com", serverless=True,
             note="Run and fine-tune open models via a simple API (Cog).",
             tags=("models", "api")),
    Provider("Cerebrium", Category.serverless_gpu, "https://www.cerebrium.ai", serverless=True,
             note="Serverless infrastructure for deploying ML/LLM apps.",
             tags=("deploy", "serverless")),
    Provider("Baseten", Category.serverless_gpu, "https://www.baseten.co", serverless=True,
             note="Model serving + autoscaling inference (Truss).",
             tags=("serving", "autoscale")),

    # --- Managed training / bare-metal clouds ---
    Provider("Lambda", Category.managed_training, "https://lambdalabs.com",
             note="GPU cloud, on-demand instances, and reserved clusters for training.",
             tags=("clusters", "training")),
    Provider("CoreWeave", Category.managed_training, "https://www.coreweave.com",
             note="Large-scale GPU cloud built for AI/HPC.",
             tags=("scale", "hpc")),
    Provider("Crusoe", Category.managed_training, "https://crusoe.ai",
             note="Energy-first GPU cloud for AI training/inference.",
             tags=("energy", "training")),
    Provider("Nebius", Category.managed_training, "https://nebius.com",
             note="Full-stack AI cloud (GPUs, managed services).",
             tags=("ai-cloud",)),
    Provider("DataCrunch", Category.managed_training, "https://datacrunch.io", spot=True,
             note="GPU cloud with on-demand and spot instances.",
             tags=("on-demand",)),
    Provider("Genesis Cloud", Category.managed_training, "https://www.genesiscloud.com",
             note="GPU cloud for training and inference.",
             tags=("training",)),

    # --- Model inference APIs ---
    Provider("Together AI", Category.inference_api, "https://www.together.ai", serverless=True,
             note="Inference + fine-tuning for open models; GPU clusters too.",
             tags=("open-models", "fine-tuning")),
    Provider("Fireworks AI", Category.inference_api, "https://fireworks.ai", serverless=True,
             note="Fast, production inference for open models.",
             tags=("fast", "production")),
    Provider("Groq", Category.inference_api, "https://groq.com", serverless=True,
             note="Ultra-low-latency LPU inference for LLMs.",
             tags=("lpu", "low-latency")),
    Provider("DeepInfra", Category.inference_api, "https://deepinfra.com", serverless=True,
             note="Low-cost, pay-per-token inference for many models.",
             tags=("cheap", "tokens")),
    Provider("Novita AI", Category.inference_api, "https://novita.ai", serverless=True,
             note="Model APIs + GPU instances for AI products.",
             tags=("apis", "gpu")),

    # --- Hyperscalers ---
    Provider("AWS", Category.hyperscaler, "https://aws.amazon.com/ai/",
             note="EC2 GPU/Trainium/Inferentia, SageMaker, and Bedrock.",
             tags=("ec2", "sagemaker", "bedrock")),
    Provider("Google Cloud", Category.hyperscaler, "https://cloud.google.com/gpu",
             note="Cloud GPUs/TPUs and Vertex AI.",
             tags=("tpu", "vertex")),
    Provider("Microsoft Azure", Category.hyperscaler,
             "https://azure.microsoft.com/en-us/solutions/high-performance-computing/",
             note="N-series GPUs and Azure Machine Learning / AI Foundry.",
             tags=("n-series", "azure-ml")),
    Provider("Oracle Cloud (OCI)", Category.hyperscaler, "https://www.oracle.com/cloud/compute/gpu/",
             note="OCI bare-metal/VM GPU instances and superclusters.",
             tags=("bare-metal", "superclusters")),
]
