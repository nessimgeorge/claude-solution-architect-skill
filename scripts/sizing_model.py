#!/usr/bin/env python3
"""Cost, latency-budget and payback sizing for an LLM workload.

Edit config.json (or pass --config) and run:
    python sizing_model.py --config config.example.json

The output is JSON, so an agent can cite exact figures rather than estimating them.
All prices are placeholders: verify against current vendor pricing.
"""
import argparse
import json


def component_cost(c, prices, cache_read_multiplier):
    pin, pout = prices[c["tier"]]
    n = c.get("count", 1)
    cached = c["input_tokens"] * c.get("cached_share", 0.0)
    fresh = c["input_tokens"] - cached
    per_call = (cached * pin * cache_read_multiplier + fresh * pin + c["output_tokens"] * pout) / 1e6
    return round(per_call * n, 4)


def request_cost(components, prices, crm):
    parts = {c["name"]: component_cost(c, prices, crm) for c in components}
    return round(sum(parts.values()), 4), parts


def annual_value(v):
    return sum(line["annual_value"] for line in v["benefit_lines"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.example.json")
    cfg = json.load(open(ap.parse_args().config))

    prices = cfg["prices_per_mtok"]  # {tier: [input, output]}
    crm = cfg.get("cache_read_multiplier", 0.1)
    p50, p50_parts = request_cost(cfg["profiles"]["p50"], prices, crm)
    p95, p95_parts = request_cost(cfg["profiles"]["p95"], prices, crm)
    tail = cfg.get("p95_share_of_traffic", 0.2)
    blended = (1 - tail) * p50 + tail * p95

    monthly = {k: round(v * blended, 2) for k, v in cfg["volume_per_month"].items()}
    out = {
        "cost_per_request": {"p50": p50, "p95": p95, "blended": round(blended, 4),
                             "p50_components": p50_parts, "p95_components": p95_parts},
        "monthly_model_cost": monthly,
        "targets": cfg.get("targets", {}),
    }
    t = cfg.get("targets", {})
    out["target_check"] = {
        "p50_within_target": p50 <= t.get("p50_cost", float("inf")),
        "p95_within_target": p95 <= t.get("p95_cost", float("inf")),
    }

    if "value" in cfg:
        v = cfg["value"]
        gross = annual_value(v)
        run = v["annual_run_cost_ex_model"] + 12 * max(monthly.values())
        net = gross - run
        payback = round(v["build_cost"] / (net / 12), 1) if net > 0 else None
        out["value"] = {"gross_annual": round(gross), "annual_run_cost": round(run),
                        "net_annual": round(net), "build_cost": v["build_cost"],
                        "payback_months": payback}
        # Sensitivity: scale each benefit line independently
        sens = {}
        for line in v["benefit_lines"]:
            for f in v.get("sensitivity_factors", [0, 0.5, 1, 1.5]):
                g = gross - line["annual_value"] + line["annual_value"] * f
                n = g - run
                sens[f"{line['name']} x{f}"] = round(v["build_cost"] / (n / 12), 1) if n > 0 else None
        out["value"]["payback_sensitivity_months"] = sens

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
