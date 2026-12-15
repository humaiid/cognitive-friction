#!/usr/bin/env python3
"""
adoption_risk_model.py

Builds the comparative tables and charts for "The Frictionless Mind".

What this script does
---------------------
1. Loads Microsoft AI Economy Institute's published AI diffusion series
   (share of the working-age population, 15-64, that used a generative AI
   product in each period). The raw CSV is the file Microsoft publishes on
   GitHub. If the local copy is missing, the script downloads it.
2. Loads a small curated file of other documented metrics (Oxford Insights
   readiness ranks, Eurostat enterprise and individual use, KPMG survey
   figures). Every row carries a source_id and a verification_status.
3. Writes tables and figures to outputs/.

What this script does NOT do
----------------------------
It does not estimate, impute or invent any national value. A missing value
stays missing and shows as "n/a". The two derived quantities it reports are
plain arithmetic on published numbers and are labelled as such:
  * growth_pp      = Q2 2026 diffusion minus H1 2025 diffusion (percentage points)
  * people_firms_gap_pp = Microsoft working-age diffusion minus Eurostat
                          enterprise AI use. These use different denominators
                          (people vs firms). The gap is a prompt for questions,
                          not a measurement of anything.
There is no composite "risk score". The paper argues why one would be
dishonest with the data that exists today.

Usage
-----
    python src/adoption_risk_model.py            # uses local raw data
    python src/adoption_risk_model.py --refresh  # re-downloads Microsoft CSV
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import urllib.request
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "microsoft_ai_diffusion_q2_2026.csv"
CURATED = ROOT / "data" / "country_metrics_curated.csv"
SOURCES = ROOT / "data" / "sources.csv"
OUT_TAB = ROOT / "outputs" / "tables"
OUT_FIG = ROOT / "outputs" / "figures"
PROCESSED = ROOT / "data" / "processed"

MSFT_URL = (
    "https://raw.githubusercontent.com/microsoft/ai-diffusion-report/"
    "main/data/AI_Diffusion_Q22026_Update.csv"
)

FOCAL = [
    "United Arab Emirates",
    "Singapore",
    "Ireland",
    "France",
    "Norway",
    "United Kingdom",
    "Denmark",
    "United States",
    "China",
]
PERIODS = ["H1 2025", "H2 2025", "Q1 2026", "Q2 2026"]

# Reference palette (dataviz skill, light mode). Blue = focal series,
# orange = highlighted entity, grays = context and text.
BLUE = "#257de0"
ORANGE = "#f47230"
GRAY = "#b8b8b8"
TEXT = "#191919"
TEXT2 = "#666666"
GRID = "#e6e6e6"


def fetch_raw(refresh: bool) -> None:
    if RAW.exists() and not refresh:
        return
    RAW.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {MSFT_URL}")
    with urllib.request.urlopen(MSFT_URL, timeout=60) as r:  # noqa: S310
        RAW.write_bytes(r.read())


def load_diffusion() -> pd.DataFrame:
    # Microsoft's file is saved in Mac Roman ("Türkiye" breaks under UTF-8).
    df = pd.read_csv(RAW, encoding="mac_roman")
    df.columns = ["economy"] + PERIODS
    for p in PERIODS:
        df[p] = df[p].astype(str).str.rstrip("%").astype(float)
    df["rank_q2_2026"] = df["Q2 2026"].rank(ascending=False, method="min").astype(int)
    df["growth_pp"] = (df["Q2 2026"] - df["H1 2025"]).round(1)
    return df.sort_values("rank_q2_2026").reset_index(drop=True)


def load_curated() -> pd.DataFrame:
    cur = pd.read_csv(CURATED)
    src = pd.read_csv(SOURCES)
    missing = set(cur["source_id"]) - set(src["source_id"])
    if missing:
        sys.exit(f"Curated metrics cite unknown source ids: {missing}")
    return cur


def wide_metric(cur: pd.DataFrame, metric: str) -> pd.Series:
    sub = cur[cur["metric_id"] == metric].set_index("country")["value"]
    return pd.to_numeric(sub, errors="coerce")


def build_focal_table(diff: pd.DataFrame, cur: pd.DataFrame) -> pd.DataFrame:
    t = diff[diff["economy"].isin(FOCAL)].copy()
    t = t.set_index("economy").reindex(FOCAL)
    t["oxford_gair_rank_2025"] = wide_metric(cur, "oxford_gair_rank").reindex(FOCAL)
    t["oxford_gair_score_2025"] = wide_metric(cur, "oxford_gair_score").reindex(FOCAL)
    t["eurostat_enterprise_ai_2025"] = wide_metric(cur, "eurostat_enterprise_ai").reindex(FOCAL)
    t["eurostat_individual_genai_2025"] = wide_metric(cur, "eurostat_individual_genai").reindex(FOCAL)
    t["people_firms_gap_pp"] = (t["Q2 2026"] - t["eurostat_enterprise_ai_2025"]).round(1)
    cols = [
        "rank_q2_2026", "H1 2025", "Q2 2026", "growth_pp",
        "oxford_gair_rank_2025", "oxford_gair_score_2025",
        "eurostat_enterprise_ai_2025", "eurostat_individual_genai_2025",
        "people_firms_gap_pp",
    ]
    return t[cols].reset_index().rename(columns={"index": "economy"})


def write_tables(diff: pd.DataFrame, focal: pd.DataFrame, cur: pd.DataFrame) -> None:
    OUT_TAB.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    diff.to_csv(PROCESSED / "microsoft_diffusion_clean.csv", index=False)
    focal.to_csv(OUT_TAB / "focal_country_table.csv", index=False)

    flagged = cur[cur["verification_status"] != "verified_primary"]
    flagged.to_csv(OUT_TAB / "values_to_verify.csv", index=False)

    def fmt(v, pct=False):
        if pd.isna(v):
            return "n/a"
        if isinstance(v, float) and v.is_integer() and not pct:
            return str(int(v))
        return f"{v:.1f}" if pct else str(v)

    lines = [
        "| Economy | Diffusion rank (of 147) | H1 2025 % | Q2 2026 % | Change, pp "
        "| Oxford readiness rank (of 195) | Firms using AI % (Eurostat) "
        "| People using gen AI % (Eurostat) |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for _, r in focal.iterrows():
        lines.append(
            f"| {r['economy']} | {fmt(r['rank_q2_2026'])} | {fmt(r['H1 2025'], True)} "
            f"| {fmt(r['Q2 2026'], True)} | +{fmt(r['growth_pp'], True)} "
            f"| {fmt(r['oxford_gair_rank_2025'])} | {fmt(r['eurostat_enterprise_ai_2025'], True)} "
            f"| {fmt(r['eurostat_individual_genai_2025'], True)} |"
        )
    (OUT_TAB / "focal_country_table.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    world_note = (
        "Diffusion = share of people aged 15-64 who used a generative AI product in the "
        "period (Microsoft AI Economy Institute, telemetry-based, modelled). Oxford rank = "
        "Government AI Readiness Index 2025, corrected January 2026 edition. Eurostat firm "
        "figure = enterprises with 10+ employees using at least one AI technology, 2025. "
        "Eurostat people figure = individuals 16-74 using generative AI tools in previous "
        "3 months, 2025. n/a = no comparable published figure.\n"
    )
    (OUT_TAB / "focal_country_table_notes.txt").write_text(world_note, encoding="utf-8")


def style_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TEXT2, labelsize=9)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def fig_diffusion_bars(focal: pd.DataFrame, world_q2: float) -> None:
    d = focal.sort_values("Q2 2026")
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=200)
    colors = [ORANGE if e == "United Arab Emirates" else BLUE for e in d["economy"]]
    ax.barh(d["economy"], d["Q2 2026"], color=colors, height=0.6, edgecolor="white", linewidth=2)
    ax.barh(d["economy"], d["H1 2025"], color="none", height=0.6, edgecolor=TEXT2,
            linewidth=0.9, linestyle=(0, (2, 2)))
    for y, (q2, h1) in enumerate(zip(d["Q2 2026"], d["H1 2025"])):
        ax.text(q2 + 1, y, f"{q2:.1f}%", va="center", fontsize=8.5, color=TEXT)
    ax.axvline(world_q2, color=TEXT2, linewidth=1)
    ax.text(world_q2 + 0.6, len(d) - 0.55, f"World {world_q2:.1f}%", fontsize=8, color=TEXT2)
    ax.set_xlim(0, 85)
    ax.set_ylim(-0.6, len(d) - 0.2)
    ax.set_xlabel("Share of working-age population (15-64) using generative AI, %", color=TEXT2, fontsize=9)
    ax.set_title("AI diffusion, Q2 2026 (filled) vs H1 2025 (dashed outline)",
                 loc="left", fontsize=11, color=TEXT)
    style_axes(ax)
    ax.tick_params(axis="y", labelcolor=TEXT)
    fig.text(0.01, 0.01, "Source: Microsoft AI Economy Institute, Global AI Diffusion Q2 2026 (telemetry-based estimate).",
             fontsize=7, color=TEXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT_FIG / "fig1_diffusion_focal.png")
    fig.savefig(OUT_FIG / "fig1_diffusion_focal.svg")
    plt.close(fig)


def fig_use_vs_readiness(focal: pd.DataFrame) -> None:
    d = focal.dropna(subset=["oxford_gair_rank_2025"])
    fig, ax = plt.subplots(figsize=(7.2, 5), dpi=200)
    for _, r in d.iterrows():
        c = ORANGE if r["economy"] == "United Arab Emirates" else BLUE
        ax.scatter(r["Q2 2026"], r["oxford_gair_rank_2025"], s=70, color=c,
                   edgecolor="white", linewidth=2, zorder=3)
        off = {"United Kingdom": (-8, -12), "France": (6, 2)}.get(r["economy"], (6, 4))
        ha = "right" if r["economy"] == "United Kingdom" else "left"
        ax.annotate(r["economy"], (r["Q2 2026"], r["oxford_gair_rank_2025"]),
                    xytext=off, textcoords="offset points", fontsize=8.5, color=TEXT, ha=ha)
    ax.invert_yaxis()
    ax.set_xlim(10, 80)
    ax.set_ylim(21, 0)
    ax.set_yticks([1, 5, 10, 15, 20])
    ax.set_xlabel("People using generative AI, Q2 2026 (% of ages 15-64)", fontsize=9, color=TEXT2)
    ax.set_ylabel("Government AI readiness rank, 2025 (1 = best)", fontsize=9, color=TEXT2)
    ax.set_title("Use runs ahead of institutional readiness in some places, not others",
                 loc="left", fontsize=11, color=TEXT)
    style_axes(ax)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    fig.text(0.01, 0.01, "Sources: Microsoft AI Economy Institute (Q2 2026); Oxford Insights GAIRI 2025, corrected Jan 2026 edition. "
             "Ranks, not scores.", fontsize=7, color=TEXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT_FIG / "fig2_use_vs_readiness.png")
    fig.savefig(OUT_FIG / "fig2_use_vs_readiness.svg")
    plt.close(fig)


def fig_people_vs_firms(focal: pd.DataFrame) -> None:
    d = focal.dropna(subset=["eurostat_enterprise_ai_2025"]).sort_values("Q2 2026")
    fig, ax = plt.subplots(figsize=(7.2, 3.9), dpi=200)
    y = range(len(d))
    for i, (_, r) in enumerate(d.iterrows()):
        ax.plot([r["eurostat_enterprise_ai_2025"], r["Q2 2026"]], [i, i], color=GRAY, linewidth=2, zorder=1)
    ax.scatter(d["eurostat_enterprise_ai_2025"], y, s=70, color=ORANGE, edgecolor="white",
               linewidth=2, zorder=3, label="Firms (10+ staff) using any AI, 2025 (Eurostat; Ireland: CSO)")
    ax.scatter(d["Q2 2026"], y, s=70, color=BLUE, edgecolor="white", linewidth=2, zorder=3,
               label="People 15-64 using gen AI, Q2 2026 (Microsoft)")
    ax.set_yticks(list(y))
    ax.set_yticklabels(d["economy"], color=TEXT)
    ax.set_xlim(0, 60)
    ax.set_xlabel("%", fontsize=9, color=TEXT2)
    ax.set_title("People vs firms: two denominators, two different stories", loc="left", fontsize=11, color=TEXT)
    ax.legend(frameon=False, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1.08), ncol=1)
    style_axes(ax)
    fig.text(0.01, 0.01, "Different denominators (people vs firms). Ireland firm value from CSO Ireland; Norway flagged for re-verification.",
             fontsize=7, color=TEXT2)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(OUT_FIG / "fig3_people_vs_firms.png")
    fig.savefig(OUT_FIG / "fig3_people_vs_firms.svg")
    plt.close(fig)


def fig_trajectories(diff: pd.DataFrame) -> None:
    d = diff[diff["economy"].isin(FOCAL)].set_index("economy")
    fig, ax = plt.subplots(figsize=(7.6, 4.6), dpi=200)
    # spread end labels so they never collide (min 2.6 points apart)
    ends = sorted(((d.loc[e, "Q2 2026"], e) for e in FOCAL))
    label_y, last = {}, -99.0
    for v, e in ends:
        y = max(v, last + 2.6)
        label_y[e] = y
        last = y
    for e in FOCAL:
        row = d.loc[e, PERIODS]
        hl = e in ("United Arab Emirates", "United States", "China")
        c = ORANGE if e == "United Arab Emirates" else (BLUE if hl else GRAY)
        ax.plot(PERIODS, row.values, color=c, linewidth=2, marker="o", markersize=4, zorder=3 if hl else 2)
        ax.annotate(e, (3, row.values[-1]), xytext=(3.08, label_y[e]), textcoords="data",
                    fontsize=7.5, va="center", color=TEXT if hl else TEXT2)
    ax.set_ylim(0, 80)
    ax.set_xlim(-0.2, 4.0)
    ax.set_ylabel("% of ages 15-64 using generative AI", fontsize=9, color=TEXT2)
    ax.set_title("Diffusion trajectories, H1 2025 to Q2 2026", loc="left", fontsize=11, color=TEXT)
    style_axes(ax)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.grid(axis="x", visible=False)
    fig.text(0.01, 0.01, "Source: Microsoft AI Economy Institute. Microsoft says its next update will widen coverage, "
             "with larger revisions expected for China.", fontsize=7, color=TEXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT_FIG / "fig4_trajectories.png")
    fig.savefig(OUT_FIG / "fig4_trajectories.svg")
    plt.close(fig)


def build_site(focal: pd.DataFrame, cur: pd.DataFrame) -> None:
    """Fill docs/index.template.html with the focal table so the site never drifts from the data."""
    import json

    tpl = ROOT / "docs" / "index.template.html"
    if not tpl.exists():
        return
    verify_firms = set(
        cur[(cur["metric_id"] == "eurostat_enterprise_ai") & (cur["verification_status"] == "verify")]["country"]
    )

    def clean(v):
        return None if pd.isna(v) else float(v)

    rows = []
    for _, r in focal.iterrows():
        rows.append({
            "economy": r["economy"],
            "h1": clean(r["H1 2025"]),
            "q2": clean(r["Q2 2026"]),
            "growth": clean(r["growth_pp"]),
            "oxf": None if pd.isna(r["oxford_gair_rank_2025"]) else int(r["oxford_gair_rank_2025"]),
            "firms": clean(r["eurostat_enterprise_ai_2025"]),
            "firms_verify": r["economy"] in verify_firms,
            "people": clean(r["eurostat_individual_genai_2025"]),
        })
    html = tpl.read_text(encoding="utf-8").replace("/*DATA*/", json.dumps(rows, ensure_ascii=False))
    (ROOT / "docs" / "index.html").write_text(html, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true", help="re-download Microsoft CSV")
    args = ap.parse_args()

    fetch_raw(args.refresh)
    sha = hashlib.sha256(RAW.read_bytes()).hexdigest()
    diff = load_diffusion()
    cur = load_curated()
    focal = build_focal_table(diff, cur)

    OUT_FIG.mkdir(parents=True, exist_ok=True)
    write_tables(diff, focal, cur)
    # Microsoft reports the world figure (18.8% for Q2 2026) in the report text;
    # it is population-weighted and cannot be rebuilt from the country file.
    world_q2 = 18.8
    fig_diffusion_bars(focal, world_q2)
    fig_use_vs_readiness(focal)
    fig_people_vs_firms(focal)
    fig_trajectories(diff)
    build_site(focal, cur)

    print(f"Microsoft raw file sha256: {sha}")
    print(f"Economies in file: {len(diff)}")
    print(focal.to_string(index=False))
    n_flag = (cur["verification_status"] != "verified_primary").sum()
    print(f"\n{n_flag} curated values are not from the publisher's own page; see outputs/tables/values_to_verify.csv for why.")


if __name__ == "__main__":
    main()
