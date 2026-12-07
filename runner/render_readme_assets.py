#!/usr/bin/env python3
"""Render crisp 2x Retina editorial PNG visuals for README.md & README.zh-CN.md."""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

COMMON_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1280px;
    height: 670px;
    overflow: hidden;
    background-color: #FAF9F6;
    background-image: radial-gradient(#D8D5CE 1px, transparent 1px);
    background-size: 22px 22px;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", "Hiragino Sans GB", sans-serif;
    color: #111111;
    padding: 28px 48px 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .eyebrow {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #2D6A4F;
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .eyebrow .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #2D6A4F;
  }
  .title {
    font-size: 36px;
    font-weight: 750;
    letter-spacing: -0.025em;
    margin-top: 8px;
    line-height: 1.18;
    color: #111111;
  }
  .subtitle {
    font-size: 16px;
    color: #555956;
    margin-top: 6px;
  }
  .footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1px solid #DFDDD6;
    padding-top: 14px;
    font-size: 13px;
    color: #6B706C;
    font-family: "SF Mono", Menlo, monospace;
  }
"""

HERO_HTML = f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><style>{COMMON_CSS}
  .main {{
    display: grid;
    grid-template-columns: 1.15fr 76px 1fr;
    align-items: center;
    margin: 18px 0;
    flex: 1;
  }}
  .stack {{
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}
  .layer {{
    background: #FFFFFF;
    border: 1.5px solid #1C1F1D;
    border-radius: 10px;
    padding: 16px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 3px 3px 0 rgba(17,17,17,0.06);
  }}
  .layer.accent-green {{ border-color: #2D6A4F; background: #F4F9F6; }}
  .layer.accent-amber {{ border-color: #C87941; background: #FDF7F2; }}
  .layer-left {{ display: flex; flex-direction: column; gap: 3px; }}
  .layer-tag {{
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #6B706C;
  }}
  .layer.accent-green .layer-tag {{ color: #2D6A4F; }}
  .layer.accent-amber .layer-tag {{ color: #B45D22; }}
  .layer-name {{ font-size: 18px; font-weight: 700; color: #111111; }}
  .layer-desc {{ font-size: 13px; color: #525754; }}
  .layer-pill {{
    font-size: 12px;
    font-family: "SF Mono", Menlo, monospace;
    padding: 5px 10px;
    border-radius: 6px;
    border: 1px solid #D5D2CA;
    background: #FAF9F6;
    color: #2C302E;
    white-space: nowrap;
  }}
  .connector {{
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100%;
  }}
  .tracks {{
    display: flex;
    flex-direction: column;
    gap: 22px;
  }}
  .track-card {{
    background: #FFFFFF;
    border: 1.5px solid #1C1F1D;
    border-radius: 12px;
    padding: 24px 26px;
    position: relative;
    box-shadow: 4px 4px 0 rgba(17,17,17,0.06);
  }}
  .track-card.track-a {{ border-left: 6px solid #2D6A4F; }}
  .track-card.track-b {{ border-left: 6px solid #C87941; }}
  .track-badge {{
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 4px 9px;
    border-radius: 4px;
    margin-bottom: 10px;
  }}
  .track-a .track-badge {{ background: #E7F3EC; color: #1F513B; }}
  .track-b .track-badge {{ background: #FBECE0; color: #9E4B15; }}
  .track-title {{ font-size: 22px; font-weight: 750; color: #111111; margin-bottom: 8px; }}
  .track-body {{ font-size: 14px; line-height: 1.55; color: #4A4F4C; margin-bottom: 14px; }}
  .track-stats {{
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
  }}
  .chip {{
    font-size: 12px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    background: #F3F1EC;
    color: #252927;
  }}
</style></head>
<body>
  <div>
    <div class="eyebrow"><span class="dot"></span>FOLIO RESUME BENCH · OPEN-SOURCE AGENT-NATIVE EVALUATION</div>
    <div class="title">Separating Product Context, Vertical Skills &amp; Models</div>
    <div class="subtitle">Zero-built-in-AI workbench (resume.puppytodo.ai) evaluated across controlled lab ablation and real human-agent dyads</div>
  </div>

  <div class="main">
    <div class="stack">
      <div class="layer">
        <div class="layer-left">
          <span class="layer-tag">Layer 1 · Intelligence</span>
          <span class="layer-name">Foundation Model / Host CLI</span>
          <span class="layer-desc">External user-owned Agent runtime</span>
        </div>
        <span class="layer-pill">Codex · Gemini · DeepSeek</span>
      </div>
      <div class="layer accent-green">
        <div class="layer-left">
          <span class="layer-tag">Layer 2 · Domain Method</span>
          <span class="layer-name">Vertical Skill (SOP)</span>
          <span class="layer-desc">Progressive reads, redlines, preview loop</span>
        </div>
        <span class="layer-pill">folio-resume-skill</span>
      </div>
      <div class="layer">
        <div class="layer-left">
          <span class="layer-tag">Layer 3 · Live Working Context (现场)</span>
          <span class="layer-name">Agent-Native Product (Folio)</span>
          <span class="layer-desc">baseVersion lock · Proposal Diff · A4 PDF engine</span>
        </div>
        <span class="layer-pill">Zero Built-in AI</span>
      </div>
      <div class="layer accent-amber">
        <div class="layer-left">
          <span class="layer-tag">Layer 4 · Co-Creation</span>
          <span class="layer-name">Human-in-the-Loop</span>
          <span class="layer-desc">Manual Web UI edits · Whole-batch approval</span>
        </div>
        <span class="layer-pill">v3 → v4 Handoff</span>
      </div>
    </div>

    <div class="connector">
      <svg width="76" height="280" viewBox="0 0 76 280" fill="none">
        <path d="M 4 140 L 34 140" stroke="#111111" stroke-width="2"/>
        <path d="M 34 140 C 50 140, 44 66, 70 66" stroke="#2D6A4F" stroke-width="2.2"/>
        <polygon points="72,66 64,61 64,71" fill="#2D6A4F"/>
        <path d="M 34 140 C 50 140, 44 214, 70 214" stroke="#C87941" stroke-width="2.2"/>
        <polygon points="72,214 64,209 64,219" fill="#C87941"/>
      </svg>
    </div>

    <div class="tracks">
      <div class="track-card track-a">
        <span class="track-badge">Track A · Controlled Ablation</span>
        <div class="track-title">G0 → G1 → G2 → G3 Matrix</div>
        <div class="track-body">4-layer anti-contamination isolation across 5 synthetic tasks (T1–T5) to isolate Product Lift, Skill Lift &amp; Model Leverage.</div>
        <div class="track-stats">
          <span class="chip">54 Isolated Runs</span>
          <span class="chip">35 PNG Previews</span>
          <span class="chip">v1.1.1 Grader</span>
        </div>
      </div>

      <div class="track-card track-b">
        <span class="track-badge">Track B · Open Community PRs</span>
        <div class="track-title">You × Your Agent (Second Dimension)</div>
        <div class="track-body">Test with your own speaking style, manual edits &amp; host harness using our Track B Skill, then submit an anonymized PR to community-runs/.</div>
        <div class="track-stats">
          <span class="chip">Human Variance</span>
          <span class="chip">Track B Skill Ready</span>
          <span class="chip">PRs Welcome</span>
        </div>
      </div>
    </div>
  </div>

  <div class="footer">
    <span>Product: https://resume.puppytodo.ai/</span>
    <span>Repo: folio-resume-bench · 100% Synthetic Fixtures · Apache/MIT Hygiene Audited</span>
  </div>
</body>
</html>
"""

CHART_HTML = f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><style>{COMMON_CSS}
  .grid {{
    display: grid;
    grid-template-columns: 1.15fr 0.95fr 1.05fr;
    gap: 20px;
    margin: 14px 0 10px;
    flex: 1;
    min-height: 0;
  }}
  .panel {{
    background: #FFFFFF;
    border: 1.5px solid #1C1F1D;
    border-radius: 12px;
    padding: 18px 20px 14px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 3px 3px 0 rgba(17,17,17,0.05);
  }}
  .panel-kicker {{
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #2D6A4F;
    margin-bottom: 4px;
  }}
  .panel-title {{
    font-size: 18px;
    font-weight: 750;
    color: #111111;
    margin-bottom: 10px;
  }}
  .bars {{
    display: flex;
    flex-direction: column;
    gap: 12px;
    flex: 1;
    justify-content: center;
  }}
  .bar-group {{ display: flex; flex-direction: column; gap: 6px; }}
  .bar-head {{
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 650;
    color: #1F2421;
  }}
  .bar-head .delta {{ color: #2D6A4F; font-family: "SF Mono", Menlo, monospace; }}
  .bar-row {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 12px;
    color: #5C615E;
  }}
  .bar-label {{ width: 28px; font-weight: 600; font-family: "SF Mono", Menlo, monospace; }}
  .track {{
    flex: 1;
    height: 14px;
    background: #F0EEE8;
    border-radius: 4px;
    overflow: hidden;
  }}
  .fill-g1 {{ height: 100%; background: #9CA3AF; border-radius: 4px; }}
  .fill-g2 {{ height: 100%; background: #2D6A4F; border-radius: 4px; }}
  .bar-val {{ width: 38px; text-align: right; font-family: "SF Mono", Menlo, monospace; font-weight: 600; color: #111111; }}

  .kpi-stack {{
    display: flex;
    flex-direction: column;
    gap: 16px;
    flex: 1;
    justify-content: center;
  }}
  .kpi-box {{
    background: #F4F9F6;
    border: 1.5px solid #2D6A4F;
    border-radius: 10px;
    padding: 18px 20px;
  }}
  .kpi-box.amber {{
    background: #FDF7F2;
    border-color: #C87941;
  }}
  .kpi-num {{
    font-size: 34px;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: #1B4D36;
    line-height: 1.1;
  }}
  .kpi-box.amber .kpi-num {{ color: #9E4B15; }}
  .kpi-label {{
    font-size: 14px;
    font-weight: 700;
    color: #111111;
    margin-top: 6px;
  }}
  .kpi-sub {{
    font-size: 12px;
    color: #555956;
    margin-top: 4px;
    line-height: 1.4;
  }}

  .ladder {{
    display: flex;
    flex-direction: column;
    gap: 11px;
    flex: 1;
    justify-content: center;
  }}
  .step {{
    border: 1.2px solid #D8D5CE;
    border-radius: 8px;
    padding: 11px 14px;
    background: #FAF9F6;
  }}
  .step.s1 {{ border-left: 4px solid #9CA3AF; }}
  .step.s2 {{ border-left: 4px solid #3B82F6; }}
  .step.s3 {{ border-left: 4px solid #2D6A4F; background: #F4F9F6; }}
  .step.s4 {{ border-left: 4px solid #C87941; background: #FDF7F2; }}
  .step-top {{
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 750;
    color: #111111;
    margin-bottom: 3px;
  }}
  .step-desc {{ font-size: 12px; color: #525754; line-height: 1.38; }}
  .panel-note {{
    font-size: 11.5px;
    color: #6B706C;
    margin-top: 12px;
    border-top: 1px dashed #E0DDD5;
    padding-top: 10px;
  }}
</style></head>
<body>
  <div>
    <div class="eyebrow"><span class="dot"></span>CONTROLLED SCENARIO EVAL · 96 ARCHIVED RUNS · T1–T5 + T4S</div>
    <div class="title">How Product Context + CLI + Skill Stabilize Real Resume Delivery</div>
    <div class="subtitle">Cross-model scenario eval across Codex, Gemini, and DeepSeek — validating architecture reliability, not ranking base models</div>
  </div>

  <div class="grid">
    <div class="panel">
      <div>
        <div class="panel-kicker">Cross-Model Delivery Floor</div>
        <div class="panel-title">Deterministic 1-Page Convergence</div>
      </div>
      <div class="kpi-stack">
        <div class="kpi-box">
          <div class="kpi-num">63 / 63 PDFs</div>
          <div class="kpi-label">Strict 1-Page A4 via Folio Renderer</div>
          <div class="kpi-sub">Every rendered Folio proposal across Codex, Gemini &amp; DeepSeek fits 1-page A4 (595×842pt) with zero master overwrites.</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-num">8 / 8 vs R4 Fail</div>
          <div class="kpi-label">T4S Silent Human Edit Preservation</div>
          <div class="kpi-sub">Raw-file G0 (Codex r2) silently reverted "参与→主导" &amp; resurrected a deleted project; Folio G1/G2 preserved 8/8 on v4.</div>
        </div>
      </div>
      <div class="panel-note">Verified across 96 archived isolated runs (+ 1 documented DeepSeek T1 G1 360s timeout).</div>
    </div>

    <div class="panel">
      <div>
        <div class="panel-kicker">Skill Workflow Discipline (G2)</div>
        <div class="panel-title">Concrete Engineering Evidence</div>
      </div>
      <div class="kpi-stack">
        <div class="kpi-box">
          <div class="kpi-num">2p → 1p Auto</div>
          <div class="kpi-label">Self-Correction via supersedesProposalId</div>
          <div class="kpi-sub">Gemini T5 G2 caught a 2-page overflow in preview and autonomously superseded its own proposal down to 1 page.</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-num">&gt;360s → 234.6s</div>
          <div class="kpi-label">DeepSeek T1 Timeout Recovery</div>
          <div class="kpi-sub">Without Skill (G1), DeepSeek T1 timed out exploring; with Skill (G2), it converged cleanly in 234.6s.</div>
        </div>
      </div>
      <div class="panel-note">Codex G2 also reported layout previews &amp; rationale consistently across 18/18 runs; DeepSeek T5 G2 still needed human review to separate projects.</div>
    </div>

    <div class="panel">
      <div>
        <div class="panel-kicker">4-Group Scenario Matrix</div>
        <div class="panel-title">Role of Each Architecture Layer</div>
      </div>
      <div class="ladder">
        <div class="step s1">
          <div class="step-top"><span>G0 · Raw Local File</span><span>No Gate / Lock</span></div>
          <div class="step-desc">Direct file edits; T4S r2 silently clobbered both unannounced human edits.</div>
        </div>
        <div class="step s2">
          <div class="step-top"><span>G1 · Folio + CLI Only</span><span>8/8 T4S Safe</span></div>
          <div class="step-desc">Enforces review gate, v4 state reconciliation &amp; 1-page renderer; skips previews.</div>
        </div>
        <div class="step s3">
          <div class="step-top"><span>G2 · Folio + CLI + Skill</span><span>Full SOP</span></div>
          <div class="step-desc">Adds preview discipline, overflow self-correction &amp; structured handover notes.</div>
        </div>
        <div class="step s4">
          <div class="step-top"><span>G3 · Light Model + Skill</span><span>Safe Floor</span></div>
          <div class="step-desc">Gemini Flash 5/5 rendered; GPT-6-Luna stops with zero damage when capped.</div>
        </div>
      </div>
      <div class="panel-note">Next up: Track B Pair Eval ("You × Your Agent") open for community PRs in community-runs/.</div>
    </div>
  </div>

  <div class="footer">
    <span>Repo: folio-resume-bench (Scenario Eval Suite) · Grader: v1.2.0 · Isolated HOME v1.2.1</span>
    <span>96 Archived Runs · 63 PNGs · Zero Real PII</span>
  </div>
</body>
</html>
"""


def render_html(html: str, out_png: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
        html_path = Path(f.name)
    try:
        subprocess.run(
            [
                CHROME_BIN,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                "--window-size=1280,760",
                f"--screenshot={out_png}",
                f"file://{html_path}",
            ],
            check=True,
            capture_output=True,
        )
    finally:
        html_path.unlink(missing_ok=True)


def main() -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    render_html(HERO_HTML, ASSETS_DIR / "hero-dual-track.png")
    render_html(CHART_HTML, ASSETS_DIR / "ablation-matrix.png")
    print("[OK] Rendered assets/hero-dual-track.png and assets/ablation-matrix.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
