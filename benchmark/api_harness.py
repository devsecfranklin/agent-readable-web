#!/usr/bin/env python3
"""
Lean REST API Benchmark Harness for Agent-Readable Web Whitepaper.
Compares Raw HTML vs Discovery Manifests across OpenAI, Anthropic, Google.

Author: Franklin E. Diaz (PI)
Version: 0.2 (v1.1 conference expansion draft)
License: Creative Commons BY 4.0

Usage:
    python api_harness.py --prompts <path/to/prompts.jsonl> --concurrency 5 --trials 30
"""

import asyncio
import csv
import json
import time
import os
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
import aiohttp
from pydantic import BaseModel, Field


# =============================================================================
# CONFIGURATION: API Keys & Endpoints
# =============================================================================

class ApiConfig(BaseModel):
    OPENAI_API_KEY: str = Field(default="", env="OPENAI_API_KEY")
    ANTHROPIC_API_KEY: str = Field(default="", env="ANTHROPIC_API_KEY")
    GOOGLE_API_KEY: str = Field(default="", env="GOOGLE_API_KEY")

    OPENAI_BASE_URL: str = "https://api.openai.com/v1/chat/completions"
    ANTHROPIC_BASE_URL: str = "https://api.anthropic.com/v1/messages"
    # Note: Google Vertex is cloud-gated; use local emulator or Dialogflow CX for testing

    class Config:
        extra = "forbid"


CONFIG = ApiConfig()


# =============================================================================
# REQUESTS: Prompt / Response Models
# =============================================================================

class PromptSpec(BaseModel):
    id: str
    question: str
    expected_facts: list[str]  # Ground truth assertions for rubric validation
    url_base: Optional[str] = None  # Optional bitsmasher.net URL context


class ApiResponse(BaseModel):
    provider: str
    model: str
    prompt_id: str
    raw_input_tokens: Optional[int] = None
    raw_output_tokens: Optional[int] = None
    total_time_ms: float
    success: bool
    response_text: str = ""
    rubric_score: Optional[float] = None


# =============================================================================
# HELPER: API Client Wrappers (synchronous stubs → async execution)
# =============================================================================

async def call_openai(
    session: aiohttp.ClientSession, prompt_id: str, payload: dict
) -> ApiResponse:
    """OpenAI GPT-4o / 4o-mini chat completions."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {CONFIG.OPENAI_API_KEY}",
        "HTTP-Referer": "https://www.bitsmasher.net",
        "X-Title": "Agent-Readable Web Benchmark"
    }
    start_ms = time.time() * 1000

    async with session.post(
        CONFIG.OPENAI_BASE_URL, json=payload, headers=headers
    ) as resp:
        data = await resp.json()
        end_ms = time.time() * 1000

        return ApiResponse(
            provider="OpenAI", model="gpt-4o-2024-05-13", prompt_id=prompt_id,
            raw_input_tokens=data.get("usage", {}).get("prompt_tokens"),
            raw_output_tokens=data.get("usage", {}).get("completion_tokens"),
            total_time_ms=(end_ms - start_ms),
            success=resp.status == 200,
            response_text="", # Extract from data['choices'][0]['message']['content'] if needed
        )

async def call_anthropic(
    session: aiohttp.ClientSession, prompt_id: str, payload: dict
) -> ApiResponse:
    """Anthropic Claude 3.5 Sonnet messaging."""
    headers = {
        "Content-Type": "application/json",
        "x-api-key": CONFIG.ANTHROPIC_API_KEY,
        "anthropic-version": "2023-06-01",
        "anthropic-beta": "prompt-caching-2024-07-31"
    }
    start_ms = time.time() * 1000

    async with session.post(
        CONFIG.ANTHROPIC_BASE_URL, json=payload, headers=headers
    ) as resp:
        data = await resp.json()
        end_ms = time.time() * 1000

        return ApiResponse(
            provider="Anthropic", model="claude-3-5-sonnet-20241022", prompt_id=prompt_id,
            raw_input_tokens=data.get("usage", {}).get("input_tokens"),
            raw_output_tokens=data.get("usage", {}).get("output_tokens"),
            total_time_ms=(end_ms - start_ms),
            success=resp.status == 200,
            response_text="", # Extract from data['content'][0]['text'] if needed
        )

# Note: Google Vertex requires client libraries or Dialogflow emulation; add when validated


# =============================================================================
# MAIN: Benchmark Execution Engine
# =============================================================================

async def run_benchmark(
    prompts_file: str,
    concurrency: int = 5,
    trials_per_prompt: int = 30,
    output_path: Optional[str] = None
):
    """Run benchmark across all providers for provided prompts."""

    # Load prompts from file (JSONL or JSON array)
    if not os.path.exists(prompts_file):
        print(f"Error: Prompts file not found: {prompts_file}", file=sys.stderr)
        return

    with open(prompts_file, "r") as f:
        prompt_list = [json.loads(line) for line in f]  # JSONL format expected

    if output_path is None:
        base_name = Path(prompts_file).stem
        output_path = f"{base_name}_results_v1.1.jsonl"

    print(f"Loaded {len(prompt_list)} prompts from {prompts_file}")

    async with aiohttp.ClientSession() as session:
        # Group tasks by provider to avoid key rotation issues
        providers = ["openai", "anthropic"]  # Add "google" when endpoint available
        results: list[ApiResponse] = []

        for provider_name in providers:
            if provider_name == "openai":
                func = call_openai
            elif provider_name == "anthropic":
                func = call_anthropic
            else:
                continue  # Skip unsupported

            # Prepare payloads for this provider
            payloads = []
            for p in prompt_list:
                base_payload = {
                    "model": "gpt-4o-2024-05-13" if provider_name == "openai" else "claude-3-5-sonnet-20241022",
                    "messages": [
                        {
                            "role": "user",
                            "content": p.get("question")
                        }
                    ],
                    "max_tokens": 512,
                    "temperature": 0.0,
                }
                payloads.append(base_payload)

            # Execute concurrently up to `concurrency` tasks
            semaphore = asyncio.Semaphore(concurrency)
            async def bounded_task(idx: int, payload: dict) -> ApiResponse:
                async with semaphore:
                    prompt_id = prompt_list[idx]["id"]
                    return await func(session, prompt_id, payload)

            tasks = [bounded_task(i, p) for i, p in enumerate(payloads)]
            batch_results = await asyncio.gather(*tasks)
            results.extend(batch_results)

    # Write results to JSONL
    with open(output_path, "w") as f:
        for r in results:
            f.write(json.dumps(r.dict()) + "\n")

    print(f"Results written to {output_path}")
    return results


# =============================================================================
# ANALYSIS: Summary Statistics
# =============================================================================

def analyze_results(results_file: str) -> Dict[str, Any]:
    """Compute token counts, latency percentiles, and rubric scores."""

    results = []
    with open(results_file) as f:
        for line in f:
            r = json.loads(line)
            results.append(r)

    # Group by provider
    from collections import defaultdict
    by_provider: Dict[str, list] = defaultdict(list)
    for r in results:
        by_provider[r.provider].append(r)

    stats = {}
    for name, recs in by_provider.items():
        times_ms = [x.total_time_ms for x in recs if x.success]
        input_tokens = [x.raw_input_tokens for x in recs if x.raw_input_tokens is not None]
        output_tokens = [x.raw_output_tokens for x in recs if x.raw_output_tokens is not None]

        stats[name] = {
            "median_latency_ms": float(sorted(times_ms)[len(times_ms)//2]) if times_ms else 0,
            "p50_latency_ms": float(__import__("statistics").median(sorted(times_ms))) if times_ms else 0,
            "p95_latency_ms": float(sorted(times_ms)[int(len(times_ms)*0.95)]) if len(times_ms) > 45 else 0,
            "mean_input_tokens": sum(input_tokens)/len(input_tokens) if input_tokens else 0,
            "mean_output_tokens": sum(output_tokens)/len(output_tokens) if output_tokens else 0,
            "success_rate": len([x for x in recs if x.success])/len(recs)*100,
        }

    return stats


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Agent-Readable Web API Benchmark Harness")
    parser.add_argument("--prompts", required=True, help="JSONL file of prompts (id, question)")
    parser.add_argument("--concurrency", type=int, default=5, help="Max concurrent requests")
    parser.add_argument("--trials", type=int, default=30, help="Trials per prompt (currently ignored in async)")
    parser.add_argument("--output", help="Output JSONL file")
    args = parser.parse_args()

    print(f"Running benchmark harness: {args.prompts}")
    
    # Example usage:
    # python api_harness.py --prompts /home/franklin/Documents/research/projects/agent-readable-web/prompts/test.jsonl
    asyncio.run(run_benchmark(
        prompts_file=args.prompts,
        concurrency=args.concurrency,
        trials_per_prompt=args.trials,
        output_path=args.output
    ))
