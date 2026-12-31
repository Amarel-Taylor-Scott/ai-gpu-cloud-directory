"""GPU & AI Cloud Directory - curated registry.

A catalog of cloud providers for AI/ML compute: GPU marketplaces, serverless-GPU
platforms, managed-training / bare-metal GPU clouds, model-inference APIs, and
hyperscaler GPU offerings. Entries are public commercial services catalogued with
links - nothing is vendored here.

Each entry records: name, category, whether it offers serverless/on-demand
functions, whether it has a spot/community (cheaper, preemptible) tier, a short
note, and a homepage. Pricing and availability change constantly - ALWAYS check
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
    oss_orchestration = "oss_orchestration"

    @property
    def label(self) -> str:
        return {
            "gpu_marketplace": "GPU Marketplaces (rent by the hour)",
            "serverless_gpu": "Serverless GPU Platforms",
            "managed_training": "Managed Training / Bare-Metal Clouds",
            "inference_api": "Model Inference APIs",
            "hyperscaler": "Hyperscalers",
            "oss_orchestration": "Open-Source Multi-Cloud GPU & Serving Orchestrators",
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
# Registry - curated, public GPU/AI cloud providers (links only).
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
    Provider("Apidly Cloud", Category.managed_training, "https://apidly.com",
             note="Managed GPU servers for AI, billed by the second, with an API, CLI and MCP server.",
             tags=("api", "per-second")),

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

    # --- Open-source multi-cloud GPU & serving orchestrators ---
    Provider("SkyPilot", Category.oss_orchestration, "https://github.com/skypilot-org/skypilot",
             spot=True,
             note="Apache-2.0 multi-cloud AI compute orchestrator provisioning and failing over spot and on-demand GPUs across clouds and Kubernetes.",
             tags=("open-source", "multi-cloud", "spot-failover", "orchestration")),
    Provider("dstack", Category.oss_orchestration, "https://github.com/dstackai/dstack",
             serverless=True, spot=True,
             note="MPL-2.0 open-source GPU container orchestrator unifying dev environments, training tasks, and autoscaled services across GPU clouds.",
             tags=("open-source", "multi-cloud", "containers", "orchestration")),
    Provider("vLLM", Category.oss_orchestration, "https://github.com/vllm-project/vllm",
             note="Apache-2.0 high-throughput LLM serving and batch inference engine powered by PagedAttention and continuous batching.",
             tags=("open-source", "inference", "paged-attention", "serving")),
    Provider("SGLang", Category.oss_orchestration, "https://github.com/sgl-project/sglang",
             note="Apache-2.0 fast LLM and VLM serving framework featuring RadixAttention prefix caching and structured output decoding.",
             tags=("open-source", "inference", "radix-attention", "serving")),
    Provider("BentoML", Category.oss_orchestration, "https://github.com/bentoml/BentoML",
             serverless=True,
             note="Apache-2.0 Python model serving framework for autoscaling GPU inference APIs, batch job queues, and compound AI pipelines.",
             tags=("open-source", "serving", "serverless", "pipelines")),
    Provider("GPUStack", Category.oss_orchestration, "https://github.com/gpustack/gpustack",
             note="Apache-2.0 GPU cluster manager orchestrating heterogeneous NVIDIA, AMD, and Apple Silicon nodes for vLLM and SGLang deployments.",
             tags=("open-source", "cluster-manager", "vllm", "heterogeneous-gpu")),
    Provider("KubeRay", Category.oss_orchestration, "https://github.com/kuberay-project/kuberay",
             spot=True,
             note="Apache-2.0 Kubernetes operator deploying and autoscaling distributed Ray training, batch data processing, and Ray Serve GPU clusters.",
             tags=("open-source", "kubernetes", "ray", "distributed")),
    Provider("Volcano", Category.oss_orchestration, "https://github.com/volcano-sh/volcano",
             spot=True,
             note="Apache-2.0 CNCF cloud-native batch scheduling system providing gang-scheduling, fair-share queues, and topology-aware GPU allocation.",
             tags=("open-source", "kubernetes", "batch-scheduling", "cncf")),
    Provider("AIBrix", Category.oss_orchestration, "https://github.com/vllm-project/aibrix",
             serverless=True,
             note="Apache-2.0 cloud-native vLLM control plane providing high-density LoRA multiplexing, KV-cache-aware routing, and GPU autoscaling.",
             tags=("open-source", "vllm", "lora", "routing")),
    Provider("Triton Inference Server", Category.oss_orchestration, "https://github.com/triton-inference-server/server",
             note="BSD-3-Clause multi-framework GPU and CPU inference server supporting TensorRT-LLM, vLLM, PyTorch, ONNX, and dynamic batching.",
             tags=("open-source", "inference", "tensorrt", "dynamic-batching")),
]
