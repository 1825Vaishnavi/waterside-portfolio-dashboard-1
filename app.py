import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

st.set_page_config(page_title="Waterside Group — Portfolio Dashboard", page_icon="🌊", layout="wide")

st.markdown("""
<style>
    .main { background-color: #f0f4f8; }
    .metric-card { background:white; padding:20px; border-radius:12px; text-align:center; box-shadow:0 2px 8px rgba(0,0,0,0.08); }
    .insight-card { background:#eff6ff; padding:12px; border-radius:8px; border-left:4px solid #3b82f6; margin:6px 0; }
</style>
""", unsafe_allow_html=True)

# ── Data ────────────────────────────────────────────────
businesses = pd.DataFrame([
    ["Longfellow Design Build",  "Real Estate",   "Boston MA",     8500000, 8, 18, "Year-Round", 35],
    ["South Peak Resort",        "Resort",        "Lincoln NH",    5200000, 7, 22, "Winter",     80],
    ["Lighthouse Station",       "Real Estate",   "Woods Hole MA", 3200000, 6, 28, "Year-Round", 12],
    ["Flying Bridge Restaurant", "Restaurant",    "Falmouth MA",   2800000, 6, 12, "Summer",     45],
    ["Flying Bridge Marina",     "Marina",        "Falmouth MA",   1900000, 5, 8,  "Summer",     20],
    ["Whale's Tale Waterpark",   "Entertainment", "Lincoln NH",    1800000, 5, 15, "Summer",     60],
    ["Falmouth Tides Hotel",     "Hotel",         "Falmouth MA",   1600000, 6, 15, "Summer",     30],
    ["The Mills Marketplace",    "Retail",        "Lincoln NH",    1200000, 5, 10, "Winter",     25],
    ["Alpine Adventures",        "Entertainment", "Lincoln NH",    1100000, 5, 20, "Year-Round", 25],
    ["Basecamp Brewing",         "Restaurant",    "Lincoln NH",    950000,  5, 25, "Winter",     22],
    ["Timber Axe Bar & Bowl",    "Entertainment", "Falmouth MA",   880000,  5, 30, "Summer",     18],
    ["Snowfish Sushi",           "Restaurant",    "Lincoln NH",    720000,  4, 20, "Winter",     15],
    ["Timber Wood Fired",        "Restaurant",    "Lincoln NH",    650000,  4, 18, "Winter",     14],
    ["Flying Bridge Service",    "Marina",        "Fairhaven MA",  560000,  4, 12, "Year-Round", 12],
    ["Three Suns Captiva",       "Hospitality",   "Captiva FL",    480000,  4, 35, "Winter",     8 ],
    ["Bluebird Martini Bar",     "Restaurant",    "Lincoln NH",    420000,  3, 22, "Winter",     10],
    ["Mountain Furniture Co.",   "Retail",        "Lincoln NH",    380000,  3, 15, "Year-Round", 8 ],
    ["Little Blue Coffee",       "Restaurant",    "Falmouth MA",   280000,  3, 20, "Summer",     6 ],
    ["The Shop at South Peak",   "Retail",        "Lincoln NH",    220000,  3, 18, "Winter",     6 ],
    ["South Peak Coffee Cart",   "Restaurant",    "Lincoln NH",    180000,  2, 25, "Winter",     4 ],
], columns=["Business","Category","Location","Revenue","Tech","Growth","Season","Employees"])

CAT_COLORS = {
    "Restaurant":"#e74c3c","Marina":"#2980b9","Resort":"#8e44ad",
    "Hotel":"#16a085","Real Estate":"#d35400","Entertainment":"#f39c12",
    "Retail":"#27ae60","Hospitality":"#2c3e50"
}

PROJECTS = [
    {"title":"🤖 AI Lead Generation Portal","biz":"Flying Bridge Marina + Longfellow Design Build","month":"Month 1-2","stack":"Python • React • Claude API","impact":"$150K-300K revenue uplift","color":"#e74c3c"},
    {"title":"📱 Marina Slip Booking System","biz":"Flying Bridge Marina","month":"Month 1-2","stack":"React • Next.js • Node.js • PostgreSQL","impact":"$80K+ from reduced no-shows","color":"#2980b9"},
    {"title":"🏨 Hotel Booking Dashboard","biz":"Falmouth Tides Hotel","month":"Month 2-3","stack":"Next.js • Tailwind • REST API","impact":"$60K+ from direct bookings","color":"#16a085"},
    {"title":"📊 Portfolio Analytics","biz":"All Waterside Businesses","month":"Month 1","stack":"Next.js • Recharts • Tailwind","impact":"10-15% portfolio efficiency gain","color":"#8e44ad"},
    {"title":"🛒 E-commerce Store","biz":"The Shop at South Peak","month":"Month 3-4","stack":"Next.js • Stripe • WooCommerce","impact":"$40K+ from online sales","color":"#27ae60"},
    {"title":"📅 Event Booking Platform","biz":"Timber Axe Bar & Bowl","month":"Month 4-5","stack":"React • Node.js • MongoDB","impact":"$35K+ from optimized bookings","color":"#f39c12"},
]

# ── Header ───────────────────────────────────────────────
st.markdown("""
<div style='background:linear-gradient(135deg,#1e3a5f,#1a6bbd);padding:32px;border-radius:16px;
            color:white;text-align:center;margin-bottom:24px;'>
    <h1 style='margin:0;font-size:2.5rem;'>🌊 Waterside Group</h1>
    <h3 style='margin:6px 0;opacity:0.85;'>Portfolio Analytics Dashboard</h3>
    <p style='margin:0;opacity:0.6;font-size:13px;'>
        20+ businesses across New England & Florida — Built by Vaishnavi Gajarla
    </p>
</div>
""", unsafe_allow_html=True)

# ── KPIs ────────────────────────────────────────────────
c1,c2,c3,c4,c5 = st.columns(5)
total_rev  = businesses["Revenue"].sum()
total_emp  = businesses["Employees"].sum()
avg_growth = businesses["Growth"].mean()
avg_tech   = businesses["Tech"].mean()

for col, val, label, color in [
    (c1, f"${total_rev/1e6:.1f}M", "Total Revenue",     "#1a5276"),
    (c2, len(businesses),           "Active Businesses", "#1a5276"),
    (c3, f"{avg_growth:.1f}%",      "Avg YoY Growth",    "#27ae60"),
    (c4, total_emp,                 "Total Employees",   "#1a5276"),
    (c5, f"{avg_tech:.1f}/10",      "Avg Tech Maturity", "#e74c3c"),
]:
    col.markdown(f"""
    <div class='metric-card' style='border-top:4px solid {color};'>
        <div style='font-size:2rem;font-weight:900;color:{color};'>{val}</div>
        <div style='color:#666;font-size:13px;margin-top:4px;'>{label}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")

# ── Tabs ────────────────────────────────────────────────
tab1,tab2,tab3,tab4,tab5,tab6 = st.tabs([
    "📊 Overview","💰 Revenue","🤖 Tech Ops","📅 Seasonal","🗺️ Directory","🎯 Co-op Plan"
])

# ── TAB 1: OVERVIEW ─────────────────────────────────────
with tab1:
    st.subheader("Portfolio Overview")
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(7,5))
        cat_rev = businesses.groupby("Category")["Revenue"].sum().sort_values()
        colors  = [CAT_COLORS.get(c,"#999") for c in cat_rev.index]
        bars = ax.barh(cat_rev.index, cat_rev.values/1e6, color=colors)
        ax.set_xlabel("Revenue ($M)"); ax.set_title("Revenue by Category", fontweight="bold")
        for bar, val in zip(bars, cat_rev.values):
            ax.text(bar.get_width()+0.05, bar.get_y()+bar.get_height()/2, f"${val/1e6:.1f}M", va="center", fontsize=9)
        ax.spines[["top","right"]].set_visible(False)
        plt.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(7,5))
        cat_cnt = businesses["Category"].value_counts()
        colors  = [CAT_COLORS.get(c,"#999") for c in cat_cnt.index]
        ax.pie(cat_cnt.values, labels=cat_cnt.index, colors=colors, autopct="%1.0f%%", startangle=90)
        ax.set_title("Business Mix by Category", fontweight="bold")
        plt.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("### 📍 Geographic Distribution")
    r1,r2,r3,r4 = st.columns(4)
    regions = [
        ("Cape Cod / Falmouth MA", ["Falmouth MA","Woods Hole MA"], "#2196F3"),
        ("Lincoln NH / White Mtns", ["Lincoln NH"],                 "#8e44ad"),
        ("Boston MA",               ["Boston MA"],                  "#e74c3c"),
        ("Florida",                 ["Captiva FL"],                 "#f39c12"),
    ]
    for col, (region, locs, color) in zip([r1,r2,r3,r4], regions):
        biz = businesses[businesses["Location"].isin(locs)]
        rev = biz["Revenue"].sum()
        col.markdown(f"""
        <div style='background:white;padding:14px;border-radius:10px;border-top:4px solid {color};
                    text-align:center;box-shadow:0 2px 6px rgba(0,0,0,0.06);'>
            <div style='font-size:2rem;font-weight:900;color:{color};'>{len(biz)}</div>
            <div style='font-weight:bold;font-size:12px;margin:4px 0;'>{region}</div>
            <div style='color:#666;font-size:12px;'>${rev/1e6:.1f}M revenue</div>
        </div>""", unsafe_allow_html=True)

# ── TAB 2: REVENUE ───────────────────────────────────────
with tab2:
    st.subheader("Revenue Analysis")
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(7,6))
        top10 = businesses.nlargest(10,"Revenue")
        colors = [CAT_COLORS.get(c,"#999") for c in top10["Category"]]
        bars = ax.barh(top10["Business"], top10["Revenue"]/1e6, color=colors)
        ax.set_xlabel("Revenue ($M)"); ax.set_title("Top 10 by Revenue", fontweight="bold")
        for bar, val in zip(bars, top10["Revenue"].values):
            ax.text(bar.get_width()+0.05, bar.get_y()+bar.get_height()/2, f"${val/1e6:.1f}M", va="center", fontsize=8)
        ax.spines[["top","right"]].set_visible(False)
        plt.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(7,6))
        top_growth = businesses.nlargest(10,"Growth")
        colors = [CAT_COLORS.get(c,"#999") for c in top_growth["Category"]]
        bars = ax.barh(top_growth["Business"], top_growth["Growth"], color=colors)
        ax.set_xlabel("YoY Growth (%)"); ax.set_title("Fastest Growing", fontweight="bold")
        for bar, val in zip(bars, top_growth["Growth"].values):
            ax.text(bar.get_width()+0.3, bar.get_y()+bar.get_height()/2, f"{val}%", va="center", fontsize=8)
        ax.spines[["top","right"]].set_visible(False)
        plt.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("### 📋 Full Revenue Breakdown")
    display = businesses[["Business","Category","Location","Revenue","Growth"]].copy()
    display["Revenue"] = display["Revenue"].apply(lambda x: f"${x:,.0f}")
    display["Growth"]  = display["Growth"].apply(lambda x: f"{x}% ↑")
    st.dataframe(display, use_container_width=True, height=350)

# ── TAB 3: TECH OPS ──────────────────────────────────────
with tab3:
    st.subheader("🤖 Technology Opportunity Analysis")
    st.caption("Low tech score + high revenue = biggest opportunity for impact")

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots(figsize=(7,5))
        for _, row in businesses.iterrows():
            color = CAT_COLORS.get(row["Category"],"#999")
            ax.scatter(row["Tech"], row["Revenue"]/1e6, s=row["Employees"]*8, color=color, alpha=0.7, edgecolors="white")
            ax.annotate(row["Business"].split()[0], (row["Tech"], row["Revenue"]/1e6), textcoords="offset points", xytext=(5,5), fontsize=7)
        ax.axvline(x=5, color="red", linestyle="--", alpha=0.5, label="Threshold")
        ax.set_xlabel("Tech Maturity Score"); ax.set_ylabel("Revenue ($M)")
        ax.set_title("Tech Score vs Revenue", fontweight="bold")
        patches = [mpatches.Patch(color=c, label=k) for k,c in CAT_COLORS.items() if k in businesses["Category"].values]
        ax.legend(handles=patches, fontsize=7)
        ax.spines[["top","right"]].set_visible(False)
        plt.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        st.markdown("### 🎯 Highest Impact Opportunities")
        opps = businesses[businesses["Tech"]<=5].sort_values("Revenue", ascending=False).head(8)
        for _, row in opps.iterrows():
            color = CAT_COLORS.get(row["Category"],"#999")
            st.markdown(f"""
            <div style='background:white;padding:12px;border-radius:10px;margin:6px 0;
                        border-left:5px solid {color};box-shadow:0 2px 4px rgba(0,0,0,0.06);'>
                <div style='font-weight:700;'>{row["Business"]}</div>
                <div style='font-size:12px;color:#666;'>{row["Category"]} • {row["Location"]}</div>
                <div style='font-size:12px;margin-top:4px;'>
                    💰 ${row["Revenue"]/1e6:.1f}M &nbsp;|&nbsp;
                    🤖 Tech: {row["Tech"]}/10 &nbsp;|&nbsp;
                    <span style='color:#e74c3c;font-weight:700;'>Gap: {10-row["Tech"]}/10</span>
                </div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 💡 AI Recommendations")
    recs = [
        ("Flying Bridge Restaurant","AI chatbot for reservations — reduce staff workload 40%"),
        ("Flying Bridge Marina",    "Online slip booking — real-time availability + auto confirmations"),
        ("Basecamp Brewing",        "POS analytics — track best sellers + peak hours"),
        ("Snowfish Sushi",          "Online ordering — estimated 25% revenue increase"),
        ("Timber Axe Bar & Bowl",   "Event booking — automate lane reservations"),
        ("Three Suns Captiva",      "Vacation rental management — dynamic pricing"),
        ("The Shop at South Peak",  "E-commerce store — sell merchandise online year-round"),
        ("Bluebird Martini Bar",    "Digital loyalty program — reward repeat customers"),
    ]
    r1, r2 = st.columns(2)
    for i, (biz, rec) in enumerate(recs):
        col = r1 if i%2==0 else r2
        col.markdown(f"""
        <div class='insight-card'>
            <div style='font-weight:700;font-size:13px;color:#1e40af;'>{biz}</div>
            <div style='font-size:12px;color:#374151;margin-top:4px;'>{rec}</div>
        </div>""", unsafe_allow_html=True)

# ── TAB 4: SEASONAL ──────────────────────────────────────
with tab4:
    st.subheader("📅 Seasonal Business Analysis")
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(7,5))
        season_rev = businesses.groupby("Season")["Revenue"].sum()
        colors = ["#f39c12","#27ae60","#2196F3","#8e44ad"]
        bars = ax.bar(season_rev.index, season_rev.values/1e6, color=colors[:len(season_rev)])
        ax.set_ylabel("Revenue ($M)"); ax.set_title("Revenue by Peak Season", fontweight="bold")
        for bar, val in zip(bars, season_rev.values):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.1, f"${val/1e6:.1f}M", ha="center", fontsize=10, fontweight="bold")
        ax.spines[["top","right"]].set_visible(False)
        plt.tight_layout(); st.pyplot(fig); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(7,5))
        months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
        si = np.array([0.3,0.3,0.4,0.6,0.9,1.2,1.5,1.5,1.0,0.6,0.3,0.3])
        wi = np.array([1.2,1.1,0.8,0.5,0.4,0.3,0.3,0.3,0.5,0.8,1.1,1.3])
        sr = businesses[businesses["Season"]=="Summer"]["Revenue"].sum()
        wr = businesses[businesses["Season"]=="Winter"]["Revenue"].sum()
        yr = businesses[businesses["Season"]=="Year-Round"]["Revenue"].sum()
        ax.plot(months, si*sr/1e7, color="#f39c12", linewidth=2.5, marker="o", markersize=5, label="Summer")
        ax.plot(months, wi*wr/1e7, color="#2196F3", linewidth=2.5, marker="s", markersize=5, label="Winter")
        ax.plot(months, np.ones(12)*yr/1e7, color="#27ae60", linewidth=2.5, marker="^", markersize=5, label="Year-Round")
        ax.set_ylabel("Revenue Index"); ax.set_title("Seasonal Revenue Patterns", fontweight="bold")
        ax.legend(); ax.spines[["top","right"]].set_visible(False)
        plt.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("### 📋 Businesses by Season")
    s1,s2,s3 = st.columns(3)
    for col, season, color in zip([s1,s2,s3], ["Summer","Winter","Year-Round"], ["#f39c12","#2196F3","#27ae60"]):
        col.markdown(f"**{season} Businesses**")
        for _, row in businesses[businesses["Season"]==season].iterrows():
            col.markdown(f"""
            <div style='background:white;padding:8px 12px;border-radius:8px;margin:4px 0;
                        border-left:4px solid {color};font-size:12px;'>
                <b>{row["Business"]}</b><br>
                <span style='color:#666;'>${row["Revenue"]/1e6:.1f}M • {row["Location"]}</span>
            </div>""", unsafe_allow_html=True)

# ── TAB 5: DIRECTORY ─────────────────────────────────────
with tab5:
    st.subheader("🗺️ Business Directory")
    f1,f2,f3 = st.columns(3)
    with f1:
        cat_filter = st.multiselect("Filter by Category", options=businesses["Category"].unique(), default=businesses["Category"].unique())
    with f2:
        loc_filter = st.multiselect("Filter by Location", options=businesses["Location"].unique(), default=businesses["Location"].unique())
    with f3:
        sort_by = st.selectbox("Sort by", ["Revenue","Growth","Tech","Employees"])

    filtered = businesses[
        (businesses["Category"].isin(cat_filter)) &
        (businesses["Location"].isin(loc_filter))
    ].sort_values(sort_by, ascending=False)

    st.markdown(f"**Showing {len(filtered)} businesses**")
    for _, row in filtered.iterrows():
        color = CAT_COLORS.get(row["Category"],"#999")
        tech_bar = "🟢"*row["Tech"] + "⚪"*(10-row["Tech"])
        st.markdown(f"""
        <div style='background:white;padding:16px;border-radius:12px;margin:8px 0;
                    border-left:6px solid {color};box-shadow:0 2px 6px rgba(0,0,0,0.06);'>
            <div style='display:flex;justify-content:space-between;'>
                <div>
                    <div style='font-weight:800;font-size:16px;'>{row["Business"]}</div>
                    <div style='color:#666;font-size:13px;'>{row["Category"]} • {row["Location"]} • {row["Employees"]} employees</div>
                </div>
                <div style='text-align:right;'>
                    <div style='font-weight:700;color:{color};font-size:15px;'>${row["Revenue"]/1e6:.1f}M</div>
                    <div style='font-size:12px;color:#27ae60;'>↑ {row["Growth"]}%</div>
                </div>
            </div>
            <div style='margin-top:10px;font-size:12px;color:#666;'>
                📅 {row["Season"]} &nbsp;|&nbsp; 🤖 {tech_bar} {row["Tech"]}/10
            </div>
        </div>""", unsafe_allow_html=True)

# ── TAB 6: CO-OP PLAN ────────────────────────────────────
with tab6:
    st.subheader("🎯 What I'd Build During the Co-op")
    st.caption("6 projects mapped to Waterside's biggest opportunities")

    c1, c2 = st.columns(2)
    for i, p in enumerate(PROJECTS):
        col = c1 if i%2==0 else c2
        col.markdown(f"""
        <div style='background:white;padding:20px;border-radius:14px;margin:10px 0;
                    border-left:6px solid {p["color"]};box-shadow:0 3px 8px rgba(0,0,0,0.08);'>
            <div style='font-weight:800;font-size:16px;'>{p["title"]}</div>
            <div style='color:#666;font-size:13px;margin-top:4px;'>📍 {p["biz"]}</div>
            <div style='margin-top:10px;font-size:12px;'>
                <span style='background:#f0f0f0;padding:4px 8px;border-radius:6px;margin-right:6px;'>⏱️ {p["month"]}</span>
                <span style='background:#f0f0f0;padding:4px 8px;border-radius:6px;'>💻 {p["stack"]}</span>
            </div>
            <div style='margin-top:10px;background:#f0fdf4;color:#166534;padding:8px 12px;
                        border-radius:8px;font-size:12px;font-weight:700;'>
                💰 {p["impact"]}
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📅 6-Month Co-op Timeline")
    timeline = [
        ("Month 1", ["Portfolio Dashboard","AI Lead Portal","Onboarding"],       "#e74c3c"),
        ("Month 2", ["Marina Booking","Lead Portal launch","First deploy"],       "#e67e22"),
        ("Month 3", ["Tides Hotel Booking","Dashboard v2","Analytics"],           "#f1c40f"),
        ("Month 4", ["E-commerce store","Performance optimization","Testing"],    "#2ecc71"),
        ("Month 5", ["Event Booking","Mobile optimization","SEO"],                "#3498db"),
        ("Month 6", ["Polish + bugfixes","Documentation","New features"],         "#9b59b6"),
    ]
    cols = st.columns(6)
    for col, (month, tasks, color) in zip(cols, timeline):
        col.markdown(f"""
        <div style='background:white;border-radius:10px;padding:12px;border-top:4px solid {color};'>
            <div style='font-weight:700;color:{color};margin-bottom:8px;'>{month}</div>
            {''.join([f"<div style='font-size:11px;color:#374151;margin:4px 0;'>• {t}</div>" for t in tasks])}
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style='background:#1e3a5f;color:white;padding:24px;border-radius:14px;'>
        <h3 style='margin:0 0 8px;'>👩‍💻 Vaishnavi Gajarla</h3>
        <p style='color:#93c5fd;margin:0 0 12px;font-size:14px;'>
            MS Data Analytics Engineering @ Northeastern University | GPA 3.7
        </p>
        <p style='font-size:14px;margin:0 0 16px;opacity:0.9;'>
            I built this dashboard specifically for Waterside Group to show how I think about
            technology across your portfolio. I'm excited to contribute to your engineering team
            in Fall 2026 — shipping real products that drive real business impact.
        </p>
        <div style='font-size:13px;'>
            📧 gajarla.v@northeastern.edu &nbsp;|&nbsp;
            🔗 github.com/1825Vaishnavi
        </div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<div style='text-align:center;color:#666;font-size:12px;padding:10px;'>
    Built by <b>Vaishnavi Gajarla</b> — MS Data Analytics Engineering, Northeastern University •
    Waterside Group Portfolio Analytics Dashboard • March 2026
</div>""", unsafe_allow_html=True)