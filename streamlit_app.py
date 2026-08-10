import streamlit as st
import sys, os, json
from pathlib import Path
from collections import Counter

root = Path(__file__).parent.resolve()
if str(root) not in sys.path:
    sys.path.insert(0, str(root))

from app.task1 import run_task1
from app.task2 import run_task2

st.set_page_config(page_title="TriageDesk", page_icon="🎯", layout="wide")

# ---- styling ----
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }

    [data-testid="stSidebar"] { background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%); }
    [data-testid="stSidebar"] * { color: rgba(255,255,255,0.85) !important; }
    [data-testid="stSidebar"] .stRadio label:hover { color: #fff !important; }

    div.stButton > button {
        background: linear-gradient(135deg, #e94560 0%, #c81d4e 100%);
        color: white; border: none; border-radius: 6px;
        font-weight: 500; padding: 0.5rem 1.2rem;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(233,69,96,0.35);
        color: white;
    }

    .card {
        background: rgba(255,255,255,0.06); padding: 1.25rem 1.5rem; border-radius: 10px;
        border: 1px solid rgba(255,255,255,0.1); margin-bottom: 0.75rem;
        color: #e0e0e0;
    }
    .metric-num { font-size: 2.2rem; font-weight: 700; color: #e94560; line-height: 1.1; }
    .metric-lbl { font-size: 0.78rem; color: rgba(255,255,255,0.5); text-transform: uppercase; letter-spacing: 0.6px; margin-bottom: 0.3rem; }

    .pill {
        display: inline-block; padding: 3px 10px; border-radius: 12px;
        font-size: 0.75rem; font-weight: 600; margin-right: 4px;
    }
    .pill-p1 { background: rgba(211,47,47,0.15); color: #ff6b6b; }
    .pill-p2 { background: rgba(230,81,0,0.15); color: #ffa726; }
    .pill-p3 { background: rgba(46,125,50,0.15); color: #66bb6a; }
    .pill-p4 { background: rgba(21,101,192,0.15); color: #42a5f5; }
    .pill-health { background: rgba(46,125,50,0.15); color: #66bb6a; }
    .pill-risk { background: rgba(211,47,47,0.15); color: #ff6b6b; }
    .pill-churning { background: rgba(136,14,79,0.15); color: #f48fb1; }

    .section-hdr { font-size: 1.1rem; font-weight: 600; color: #e94560; margin: 1.5rem 0 0.75rem 0; }

    footer { visibility: hidden; }
    .app-footer { text-align: center; padding: 2.5rem 0 1rem 0; color: rgba(255,255,255,0.35); font-size: 0.75rem; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    data_dir = root / "data"
    with open(data_dir / "accounts.json", "r", encoding="utf-8") as f:
        accts = json.load(f)
    with open(data_dir / "tickets.json", "r", encoding="utf-8") as f:
        tkts = json.load(f)
    return accts, tkts

try:
    accounts, tickets = load_data()
except Exception as e:
    st.error(f"Couldn't load data files: {e}")
    accounts, tickets = [], []


# sidebar
st.sidebar.markdown("### 🎯 TriageDesk")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Ticket Intelligence", "Account Health"],
    label_visibility="collapsed"
)
st.sidebar.markdown("---")
st.sidebar.caption(f"{len(accounts)} accounts · {len(tickets)} tickets loaded")

# session state
for k in ["t1_result", "t2_result", "t2_acct_id"]:
    if k not in st.session_state:
        st.session_state[k] = None


# ======================= DASHBOARD =======================
if page == "Dashboard":
    st.markdown("## Support Overview")
    st.caption("Real-time snapshot of your support operations")
    
    # top metrics row
    total_tkts = len(tickets)
    status_counts = Counter(t.get("status", "Unknown") for t in tickets)
    open_ct = status_counts.get("Open", 0)
    pending_ct = status_counts.get("Pending Customer", 0)
    resolved_ct = status_counts.get("Resolved", 0)
    
    csat_vals = [t["satisfaction_score"] for t in tickets if t.get("satisfaction_score") is not None]
    avg_csat = sum(csat_vals) / len(csat_vals) if csat_vals else 0

    c1, c2, c3, c4, c5 = st.columns(5)
    for col, label, val in [
        (c1, "Accounts", len(accounts)),
        (c2, "Total Tickets", total_tkts),
        (c3, "Open", open_ct),
        (c4, "Pending", pending_ct),
        (c5, "Avg CSAT", f"{avg_csat:.1f}"),
    ]:
        with col:
            st.markdown(f'<div class="card"><div class="metric-lbl">{label}</div><div class="metric-num">{val}</div></div>', unsafe_allow_html=True)

    st.markdown("")

    # breakdowns
    left, right = st.columns(2)
    
    with left:
        st.markdown('<div class="section-hdr">Priority Breakdown</div>', unsafe_allow_html=True)
        prio_counts = Counter(t.get("urgency", "Unknown") for t in tickets)
        for p in ["P1", "P2", "P3", "P4"]:
            ct = prio_counts.get(p, 0)
            pct = (ct / total_tkts * 100) if total_tkts else 0
            css = f"pill-{p.lower()}"
            bar_color = {"P1": "#d32f2f", "P2": "#e65100", "P3": "#2e7d32", "P4": "#1565c0"}.get(p, "#666")
            st.markdown(
                f'<div style="display:flex;align-items:center;margin-bottom:8px;">'
                f'<span class="pill {css}">{p}</span>'
                f'<div style="flex:1;background:rgba(255,255,255,0.1);border-radius:4px;height:8px;margin:0 10px;">'
                f'<div style="width:{pct}%;background:{bar_color};height:100%;border-radius:4px;"></div></div>'
                f'<span style="font-size:0.85rem;color:rgba(255,255,255,0.6);min-width:60px;">{ct} ({pct:.0f}%)</span></div>',
                unsafe_allow_html=True
            )
    
    with right:
        st.markdown('<div class="section-hdr">Account Health</div>', unsafe_allow_html=True)
        health_counts = Counter(a.get("health_status", "Unknown") for a in accounts)
        for status, css_class in [("Healthy", "pill-health"), ("At Risk", "pill-risk"), ("Churning", "pill-churning")]:
            ct = health_counts.get(status, 0)
            if ct > 0:
                st.markdown(
                    f'<div style="margin-bottom:6px;">'
                    f'<span class="pill {css_class}">{status}</span> '
                    f'<span style="font-size:0.9rem;color:rgba(255,255,255,0.7);">{ct} account{"s" if ct != 1 else ""}</span></div>',
                    unsafe_allow_html=True
                )
    
    st.markdown("")
    
    # top products
    st.markdown('<div class="section-hdr">Top Products by Ticket Volume</div>', unsafe_allow_html=True)
    prod_counts = Counter(t.get("product", "Unknown") for t in tickets)
    top_prods = prod_counts.most_common(5)
    if top_prods:
        max_ct = top_prods[0][1]
        for prod, ct in top_prods:
            pct = (ct / max_ct * 100)
            st.markdown(
                f'<div style="display:flex;align-items:center;margin-bottom:6px;">'
                f'<span style="min-width:180px;font-size:0.88rem;color:rgba(255,255,255,0.8);">{prod}</span>'
                f'<div style="flex:1;background:rgba(255,255,255,0.1);border-radius:4px;height:6px;margin:0 10px;">'
                f'<div style="width:{pct}%;background:#e94560;height:100%;border-radius:4px;"></div></div>'
                f'<span style="font-size:0.82rem;color:rgba(255,255,255,0.5);">{ct}</span></div>',
                unsafe_allow_html=True
            )


# ======================= TASK 1 =======================
elif page == "Ticket Intelligence":
    st.markdown("## Ticket Intelligence")
    st.caption("Paste a support ticket below — the system will classify it, find relevant KB articles, and draft a response.")

    with st.form("tkt_form", clear_on_submit=False):
        subject = st.text_input("Ticket Subject", placeholder="e.g. Dashboard crashes after CSV upload")
        body = st.text_area("Ticket Body", height=160, placeholder="Describe the issue in detail...")
        go = st.form_submit_button("Analyze")

    if go:
        if not subject.strip() or not body.strip():
            st.warning("Fill in both fields to continue.")
        else:
            with st.spinner("Running RAG pipeline..."):
                try:
                    result = run_task1(subject.strip(), body.strip())
                    st.session_state.t1_result = result
                except Exception as e:
                    st.error(f"Something went wrong: {e}")
                    st.session_state.t1_result = None

    if st.session_state.t1_result:
        # extract the actual text — gemini can return content as list of parts
        res = st.session_state.t1_result
        if isinstance(res, list):
            # each part is a dict like {'type': 'text', 'text': '...'}
            text_parts = []
            for part in res:
                if isinstance(part, dict) and "text" in part:
                    text_parts.append(part["text"])
                elif isinstance(part, str):
                    text_parts.append(part)
            res = "".join(text_parts) if text_parts else str(res)
        raw = str(res).strip()
        # gemini sometimes wraps in markdown fences
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[-1]  # drop first line
        if raw.endswith("```"):
            raw = raw.rsplit("```", 1)[0]
        raw = raw.strip()

        try:
            parsed = json.loads(raw)

            st.markdown('<div class="section-hdr">Classification</div>', unsafe_allow_html=True)

            r1, r2 = st.columns(2)
            with r1:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown(f"**Product:** {parsed.get('product', '—')}")
                st.markdown(f"**Category:** {parsed.get('category', '—')}")
                prio = parsed.get('priority', '—')
                prio_css = f"pill-{prio.lower()}" if prio.startswith("P") else ""
                st.markdown(f'**Priority:** <span class="pill {prio_css}">{prio}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

            with r2:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown(f"**Assigned Team:** {parsed.get('support_team', '—')}")
                st.markdown(f"**KB Match:** {parsed.get('kb_article', '—')}")
                st.markdown(f"**Reasoning:** {parsed.get('reason', '—')}")
                st.markdown('</div>', unsafe_allow_html=True)

            draft = parsed.get("draft_response", "")
            if draft:
                st.markdown('<div class="section-hdr">Draft Customer Response</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="card">{draft}</div>', unsafe_allow_html=True)

        except json.JSONDecodeError:
            st.warning("Couldn't parse structured output — showing raw response instead.")
            with st.expander("Raw AI Output", expanded=True):
                st.code(st.session_state.t1_result, language="json")


# ======================= TASK 2 =======================
elif page == "Account Health":
    st.markdown("## Account Health Analysis")
    st.caption("Select a customer account to generate an AI-powered health brief.")

    acct_map = {f"{a['company']}  ·  {a['account_id']}": a for a in accounts}
    chosen = st.selectbox("Select Account", list(acct_map.keys()), index=None, placeholder="Start typing to search...")

    if chosen:
        acct = acct_map[chosen]

        # account info card
        st.markdown('<div class="card">', unsafe_allow_html=True)
        a1, a2, a3, a4 = st.columns(4)
        with a1:
            st.markdown(f"**{acct['company']}**")
            st.markdown(f"Plan: {acct.get('plan_tier', '—')}")
            st.markdown(f"Region: {acct.get('region', '—')}")
        with a2:
            arr = acct.get('arr_usd', 0)
            st.markdown(f"ARR: **${arr:,}**")
            st.markdown(f"Seats: {acct.get('seats_active', 0)} / {acct.get('seats_licensed', 0)}")
            st.markdown(f"Industry: {acct.get('industry', '—')}")
        with a3:
            hs = acct.get('health_status', '—')
            hs_css = {"Healthy": "pill-health", "At Risk": "pill-risk", "Churning": "pill-churning"}.get(hs, "")
            st.markdown(f'Health: <span class="pill {hs_css}">{hs}</span>', unsafe_allow_html=True)
            st.markdown(f"Usage: {acct.get('usage_trend', '—')}")
            st.markdown(f"TAM: {acct.get('tam', '—')}")
        with a4:
            st.markdown(f"Open Tickets: **{acct.get('open_tickets', 0)}**")
            st.markdown(f"P1 (30d): {acct.get('p1_tickets_last_30d', 0)}")
            nps = acct.get('nps_score')
            st.markdown(f"NPS: {nps if nps is not None else '—'}")
        st.markdown('</div>', unsafe_allow_html=True)

        # escalation notes if any
        esc_notes = acct.get("escalation_notes", [])
        if esc_notes:
            st.markdown('<div class="section-hdr">⚠️ Escalation Notes</div>', unsafe_allow_html=True)
            for note in esc_notes:
                st.markdown(f"- {note}")

        if st.button("Generate Health Brief", key="gen_health"):
            with st.spinner(f"Analyzing {acct['company']}..."):
                try:
                    brief = run_task2(acct["account_id"])
                    st.session_state.t2_result = brief
                    st.session_state.t2_acct_id = acct["account_id"]
                except Exception as e:
                    st.error(f"Failed to generate brief: {e}")

        # only show result if it matches the currently selected account
        if st.session_state.t2_result and st.session_state.t2_acct_id == acct["account_id"]:
            # extract text from gemini content parts
            brief = st.session_state.t2_result
            if isinstance(brief, list):
                parts = []
                for part in brief:
                    if isinstance(part, dict) and "text" in part:
                        parts.append(part["text"])
                    elif isinstance(part, str):
                        parts.append(part)
                brief = "".join(parts) if parts else str(brief)
            brief = str(brief).strip()

            st.markdown("---")
            st.markdown('<div class="section-hdr">AI Health Brief</div>', unsafe_allow_html=True)

            # split into sections and display in cards
            sections = {}
            current_key = None
            current_lines = []
            for line in brief.split("\n"):
                stripped = line.strip()
                # detect section headers like "EXECUTIVE SUMMARY" or "RISKS"
                if stripped.replace(" ", "").replace("&", "").isalpha() and stripped == stripped.upper() and len(stripped) > 3 and stripped not in ("TAM", "ARR", "NPS"):
                    if current_key:
                        sections[current_key] = "\n".join(current_lines).strip()
                    current_key = stripped.title()
                    current_lines = []
                elif stripped.startswith("---") or stripped.startswith("==="):
                    continue  # skip divider lines
                else:
                    current_lines.append(line)
            if current_key:
                sections[current_key] = "\n".join(current_lines).strip()

            # if we couldn't parse sections, just show the whole thing
            if not sections:
                st.markdown(f'<div class="card">{brief}</div>', unsafe_allow_html=True)
            else:
                section_icons = {
                    "Executive Summary": "📋",
                    "Risks": "⚠️",
                    "Talking Points": "💬",
                    "Churn And Escalation Signals": "🚨",
                }
                for title, content in sections.items():
                    if not content:
                        continue
                    icon = section_icons.get(title, "📌")
                    st.markdown(f'<div class="section-hdr">{icon} {title}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="card">', unsafe_allow_html=True)
                    st.markdown(content)
                    st.markdown('</div>', unsafe_allow_html=True)


# footer
st.markdown('<div class="app-footer">TriageDesk · Internal Tool · 2026</div>', unsafe_allow_html=True)
