
"""Portfolio numbers: recurring value, goal attainment, concentration, pipeline."""
from __future__ import annotations


def _month_index(ym: str) -> int:
    y, m = ym.split("-")
    return int(y) * 12 + int(m)


def panel(data: dict) -> dict:
    contracts = data.get("contracts", []) or []
    goal = float(data.get("goal_monthly", 0) or 0)
    ref = data.get("reference_month", "2026-12")
    active = [c for c in contracts if c.get("status") == "active"]
    monthly = sum(float(c.get("monthly_value", 0)) for c in active)
    by_status: dict[str, float] = {}
    for c in contracts:
        by_status[c.get("status", "?")] = by_status.get(c.get("status", "?"), 0.0) + float(c.get("monthly_value", 0))
    top = max(active, key=lambda c: float(c.get("monthly_value", 0)), default=None)
    top_share = (float(top["monthly_value"]) / monthly * 100) if top and monthly else 0.0
    ref_i = _month_index(ref)
    pipeline = sum(
        float(c.get("monthly_value", 0))
        for c in active
        if 0 <= _month_index(c.get("renewal", ref)) - ref_i <= 3
    )
    items = [
        {"name": c.get("client", "?"), "value": float(c.get("monthly_value", 0)),
         "detail": float(c.get("monthly_value", 0)), "bucket": c.get("status", "active")}
        for c in sorted(contracts, key=lambda c: -float(c.get("monthly_value", 0)))
    ]
    return {
        "headline": round(monthly, 2),
        "summary": {
            "monthly": round(monthly, 2),
            "annualised": round(monthly * 12, 2),
            "attainment_pct": round(monthly / goal * 100, 2) if goal else 0.0,
            "top_share_pct": round(top_share, 2),
            "pipeline_next_quarter": round(pipeline, 2),
            "active_contracts": len(active),
        },
        "items": items,
        "by_status": {k: round(v, 2) for k, v in sorted(by_status.items())},
        "top_client": top.get("client") if top else None,
        "goal_monthly": goal,
    }


DEMO = {'goal_monthly': 50000, 'reference_month': '2026-12', 'contracts': [{'client': 'Construtora Alicerce', 'monthly_value': 17500, 'status': 'active', 'renewal': '2027-06'}, {'client': 'Clínica Vitta', 'monthly_value': 10500, 'status': 'active', 'renewal': '2027-02'}, {'client': 'Farma Boa Praça', 'monthly_value': 8100, 'status': 'active', 'renewal': '2027-01'}, {'client': 'TransLog Sul', 'monthly_value': 7400, 'status': 'active', 'renewal': '2026-12'}, {'client': 'Hotel Serra', 'monthly_value': 5300, 'status': 'pending', 'renewal': '2027-05'}, {'client': 'Padaria Central', 'monthly_value': 4000, 'status': 'active', 'renewal': '2027-01'}, {'client': 'Escola Horizonte', 'monthly_value': 3100, 'status': 'churned', 'renewal': '2026-08'}, {'client': 'Café Aroma', 'monthly_value': 1900, 'status': 'draft', 'renewal': '2027-10'}]}


def demo_text() -> str:
    r = panel(DEMO)
    s = r["summary"]
    lines = ["ARA 1262 — Commercial Contract Dashboard (demo, 2026-12-17)"]
    for it in r["items"]:
        lines.append(f"- {it['name']:<26} {it['value']:>9.2f}/month  {it['bucket']}")
    lines.append(
        f"monthly {s['monthly']:.2f} · annualised {s['annualised']:.2f} · goal {s['attainment_pct']:.1f}% "
        f"· top {r['top_client']} {s['top_share_pct']:.1f}% · pipeline next quarter {s['pipeline_next_quarter']:.2f}"
    )
    return "\n".join(lines) + "\n"


def grafico_svg() -> str:
    r = panel(DEMO)
    items = r["items"]
    mx = max([it["value"] for it in items] + [1.0])
    colors = {"active": "#19d3c5", "pending": "#ffb02e", "churned": "#ff4d5e", "draft": "#7c8aa0"}
    bars = []
    for i, it in enumerate(items):
        h = max(4.0, it["value"] / mx * 260)
        x = 70 + i * 108
        bars.append(
            f'<rect x="{x}" y="{360 - h:.1f}" width="64" height="{h:.1f}" rx="8" fill="{colors.get(it["bucket"], "#19d3c5")}"/>'
            f'<text x="{x + 32}" y="392" text-anchor="middle" font-size="14" fill="#aab6c6">{it["value"]:.0f}</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 430">'
        '<rect width="980" height="430" rx="24" fill="#0b0e14"/>'
        '<text x="48" y="56" font-family="sans-serif" font-size="30" font-weight="700" fill="#eef2f7">'
        "ARA 1262 — monthly value by client</text>"
        '<line x1="48" y1="360" x2="932" y2="360" stroke="#ffffff33"/>'
        + "".join(bars) + "</svg>\n"
    )
