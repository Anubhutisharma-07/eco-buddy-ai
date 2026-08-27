"""
Community Sustainability Challenges
====================================
Gamified sustainability challenges with leaderboards, team competitions,
group goals, streak tracking, and community impact metrics.
"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# ─── User/Participant Data ────────────────────────────────────────────────
PARTICIPANTS = [
    {"name": "Sarah Chen", "avatar": "🌿", "team": "Green Warriors", "points": 4850,
     "level": 12, "badges": ["Zero Waste Hero", "30-Day Streak", "Tree Planter"],
     "co2_saved_kg": 342, "challenges_completed": 18, "streak_days": 34,
     "joined": "2025-06-15", "city": "Portland"},
    {"name": "Marcus Johnson", "avatar": "🌱", "team": "Eco Innovators", "points": 4320,
     "level": 11, "badges": ["Solar Champion", "Bike Commuter", "Meatless Monday"],
     "co2_saved_kg": 298, "challenges_completed": 15, "streak_days": 28,
     "joined": "2025-07-01", "city": "Austin"},
    {"name": "Priya Sharma", "avatar": "🌻", "team": "Green Warriors", "points": 4100,
     "level": 10, "badges": ["Water Saver", "Compost King", "30-Day Streak"],
     "co2_saved_kg": 275, "challenges_completed": 14, "streak_days": 31,
     "joined": "2025-06-20", "city": "Seattle"},
    {"name": "Jake Williams", "avatar": "🌲", "team": "Planet Protectors", "points": 3900,
     "level": 10, "badges": ["Recycling Pro", "Energy Saver", "Ocean Guardian"],
     "co2_saved_kg": 260, "challenges_completed": 13, "streak_days": 22,
     "joined": "2025-07-10", "city": "Denver"},
    {"name": "Aisha Patel", "avatar": "🌸", "team": "Eco Innovators", "points": 3650,
     "level": 9, "badges": ["Fashion Reformer", "Food Waste Fighter"],
     "co2_saved_kg": 245, "challenges_completed": 12, "streak_days": 19,
     "joined": "2025-07-15", "city": "Chicago"},
    {"name": "Tom Müller", "avatar": "🍀", "team": "Planet Protectors", "points": 3400,
     "level": 9, "badges": ["Transit Champion", "DIY Repairer"],
     "co2_saved_kg": 220, "challenges_completed": 11, "streak_days": 16,
     "joined": "2025-08-01", "city": "San Francisco"},
    {"name": "Lin Wei", "avatar": "🎋", "team": "Ocean Guardians", "points": 3100,
     "level": 8, "badges": ["Beach Cleanup", "Plastic Free Week"],
     "co2_saved_kg": 195, "challenges_completed": 10, "streak_days": 14,
     "joined": "2025-08-05", "city": "San Diego"},
    {"name": "Emma Davis", "avatar": "🦋", "team": "Ocean Guardians", "points": 2800,
     "level": 8, "badges": ["Bird Friendly", "Garden Grower"],
     "co2_saved_kg": 178, "challenges_completed": 9, "streak_days": 12,
     "joined": "2025-08-10", "city": "Miami"},
    {"name": "Ravi Kumar", "avatar": "🌾", "team": "Green Warriors", "points": 2500,
     "level": 7, "badges": ["Local Food Advocate"],
     "co2_saved_kg": 155, "challenges_completed": 8, "streak_days": 10,
     "joined": "2025-08-15", "city": "Boston"},
    {"name": "Olivia Brown", "avatar": "🌺", "team": "Eco Innovators", "points": 2200,
     "level": 7, "badges": ["Second Hand Shopper"],
     "co2_saved_kg": 130, "challenges_completed": 7, "streak_days": 8,
     "joined": "2025-08-20", "city": "Nashville"},
    {"name": "David Kim", "avatar": "🌙", "team": "Planet Protectors", "points": 1900,
     "level": 6, "badges": ["Energy Monitor"],
     "co2_saved_kg": 112, "challenges_completed": 6, "streak_days": 6,
     "joined": "2025-09-01", "city": "LA"},
    {"name": "Sophie Martin", "avatar": "🌈", "team": "Ocean Guardians", "points": 1600,
     "level": 5, "badges": ["Rain Harvest Rookie"],
     "co2_saved_kg": 90, "challenges_completed": 5, "streak_days": 5,
     "joined": "2025-09-10", "city": "Portland"},
]

# ─── Team Data ────────────────────────────────────────────────────────────
TEAMS = [
    {"name": "Green Warriors", "icon": "🌿", "color": "#22c55e", "members": 4,
     "total_points": 11450, "total_co2_kg": 967, "challenges_won": 8,
     "created": "2025-06-10", "motto": "Warriors for the planet, one action at a time"},
    {"name": "Eco Innovators", "icon": "💡", "color": "#3b82f6", "members": 3,
     "total_points": 10170, "total_co2_kg": 673, "challenges_won": 6,
     "created": "2025-06-15", "motto": "Innovating sustainable solutions together"},
    {"name": "Planet Protectors", "icon": "🛡️", "color": "#8b5cf6", "members": 3,
     "total_points": 9200, "total_co2_kg": 592, "challenges_won": 5,
     "created": "2025-06-20", "motto": "Protecting our only home"},
    {"name": "Ocean Guardians", "icon": "🌊", "color": "#06b6d4", "members": 3,
     "total_points": 7500, "total_co2_kg": 463, "challenges_won": 3,
     "created": "2025-07-01", "motto": "Guardians of the deep blue"},
]

# ─── Active Challenges ────────────────────────────────────────────────────
ACTIVE_CHALLENGES = [
    {"name": "🚫 Zero Waste Week", "duration": "7 days", "difficulty": "Hard",
     "points": 500, "participants": 42, "completions": 12, "deadline": "2026-09-03",
     "description": "Generate zero landfill waste for 7 consecutive days",
     "rules": ["No single-use plastics", "All food scraps composted", "Repair instead of replace", "Daily waste photo log"],
     "impact": "If everyone completes: 2,100 kg CO₂ saved"},
    {"name": "🚲 Bike Commute Challenge", "duration": "30 days", "difficulty": "Medium",
     "points": 800, "participants": 68, "completions": 25, "deadline": "2026-09-27",
     "description": "Bike to work/school at least 20 out of 30 days",
     "rules": ["Minimum 2 miles each trip", "GPS/photo verification", "Log commute distance", "Share your route"],
     "impact": "Average: 120 kg CO₂ saved per participant"},
    {"name": "🥗 Plant-Based Meals", "duration": "21 days", "difficulty": "Easy",
     "points": 300, "participants": 95, "completions": 45, "deadline": "2026-09-17",
     "description": "Eat at least 2 plant-based meals per day for 21 days",
     "rules": ["Photo proof of meals", "No meat/fish/dairy in challenge meals", "Share recipes", "Log daily"],
     "impact": "Average: 63 kg CO₂ saved per participant"},
    {"name": "💡 Energy Diet", "duration": "14 days", "difficulty": "Medium",
     "points": 400, "participants": 55, "completions": 18, "deadline": "2026-09-10",
     "description": "Reduce home energy usage by 25% for 2 weeks",
     "rules": ["Share utility bill baseline", "Daily energy reading log", "No AC/heating beyond 68-72°F", "Unplug phantom loads"],
     "impact": "Average: 45 kg CO₂ saved per participant"},
    {"name": "🌳 Plant 10 Trees", "duration": "60 days", "difficulty": "Hard",
     "points": 600, "participants": 30, "completions": 5, "deadline": "2026-10-26",
     "description": "Plant and care for 10 trees in your community",
     "rules": ["Native species only", "Photo documentation", "6-month care commitment", "GPS location logging"],
     "impact": "Each tree absorbs 22 kg CO₂/year over 40 years"},
    {"name": "🧹 Beach/River Cleanup", "duration": "1 day", "difficulty": "Easy",
     "points": 200, "participants": 120, "completions": 78, "deadline": "2026-09-07",
     "description": "Organize or join a local waterway cleanup event",
     "rules": ["Minimum 2 hours", "Weigh collected trash", "Sort recyclables", "Group photo"],
     "impact": "Average: 15 kg of trash removed per participant"},
]

# ─── Completed Challenges ─────────────────────────────────────────────────
COMPLETED_CHALLENGES = [
    {"name": "💧 Water Conservation", "date": "2026-08-01", "participants": 85,
     "completions": 62, "total_water_saved_liters": 42500, "total_co2_kg": 850,
     "winner": "Green Warriors"},
    {"name": "♻️ Recycling Mastery", "date": "2026-07-15", "participants": 70,
     "completions": 48, "total_waste_diverted_kg": 1200, "total_co2_kg": 680,
     "winner": "Eco Innovators"},
    {"name": "☀️ Solar Awareness", "date": "2026-07-01", "participants": 50,
     "completions": 35, "total_kwh_saved": 8500, "total_co2_kg": 5100,
     "winner": "Planet Protectors"},
    {"name": "🛍️ Buy Nothing New", "date": "2026-06-15", "participants": 60,
     "completions": 40, "total_money_saved": 15000, "total_co2_kg": 920,
     "winner": "Green Warriors"},
]

# ─── Badge Definitions ────────────────────────────────────────────────────
BADGES = [
    {"name": "Zero Waste Hero", "icon": "♻️", "description": "Completed 7-day zero waste challenge", "rarity": "Rare", "holders": 8},
    {"name": "30-Day Streak", "icon": "🔥", "description": "Logged sustainable action for 30 consecutive days", "rarity": "Epic", "holders": 5},
    {"name": "Tree Planter", "icon": "🌳", "description": "Planted 10+ trees in the community", "rarity": "Rare", "holders": 12},
    {"name": "Solar Champion", "icon": "☀️", "description": "Advocated for 5+ solar installations", "rarity": "Epic", "holders": 3},
    {"name": "Bike Commuter", "icon": "🚲", "description": "Biked to work 20+ days in a month", "rarity": "Uncommon", "holders": 15},
    {"name": "Meatless Monday", "icon": "🥗", "description": "Maintained meatless Mondays for 3 months", "rarity": "Common", "holders": 28},
    {"name": "Water Saver", "icon": "💧", "description": "Reduced water usage by 30%", "rarity": "Uncommon", "holders": 14},
    {"name": "Compost King", "icon": "👑", "description": "Composted 100+ kg of food waste", "rarity": "Rare", "holders": 7},
    {"name": "Ocean Guardian", "icon": "🌊", "description": "Participated in 3+ beach cleanups", "rarity": "Rare", "holders": 6},
    {"name": "Energy Saver", "icon": "⚡", "description": "Reduced home energy by 25%", "rarity": "Uncommon", "holders": 11},
    {"name": "Fashion Reformer", "icon": "👗", "description": "Bought zero fast fashion for 6 months", "rarity": "Rare", "holders": 4},
    {"name": "Food Waste Fighter", "icon": "🍎", "description": "Zero food waste for 30 days", "rarity": "Rare", "holders": 9},
    {"name": "Recycling Pro", "icon": "🔄", "description": "Perfect recycling sorting for 60 days", "rarity": "Uncommon", "holders": 10},
    {"name": "DIY Repairer", "icon": "🔧", "description": "Repaired 10+ items instead of replacing", "rarity": "Uncommon", "holders": 8},
    {"name": "Beach Cleanup", "icon": "🏖️", "description": "Removed 50+ kg of trash from beaches", "rarity": "Rare", "holders": 5},
    {"name": "Plastic Free Week", "icon": "🚫", "description": "Zero single-use plastic for 7 days", "rarity": "Common", "holders": 22},
    {"name": "Bird Friendly", "icon": "🐦", "description": "Installed bird-safe window treatments", "rarity": "Common", "holders": 6},
    {"name": "Garden Grower", "icon": "🌱", "description": "Grew 5+ types of food at home", "rarity": "Common", "holders": 18},
]


# ═══════════════════════════════════════════════════════════════════════════
# TAB 1: LEADERBOARDS
# ═══════════════════════════════════════════════════════════════════════════
def render_leaderboards():
    st.markdown("### 🏆 Community Leaderboards")

    total_points = sum(p["points"] for p in PARTICIPANTS)
    total_co2 = sum(p["co2_saved_kg"] for p in PARTICIPANTS)
    total_challenges = sum(p["challenges_completed"] for p in PARTICIPANTS)
    avg_streak = np.mean([p["streak_days"] for p in PARTICIPANTS])

    cols = st.columns(4)
    for i, (label, value, color) in enumerate([
        ("Participants", len(PARTICIPANTS), "#8b5cf6"),
        ("Total Points", f"{total_points:,}", "#22c55e"),
        ("CO₂ Saved", f"{total_co2:,} kg", "#3b82f6"),
        ("Avg Streak", f"{avg_streak:.0f} days", "#f97316"),
    ]):
        with cols[i]:
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,rgba(255,255,255,0.05),rgba(255,255,255,0.02));
                        border:1px solid {color}30;border-radius:12px;padding:16px;text-align:center;">
                <div style="font-size:22px;font-weight:700;color:{color};">{value}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Points leaderboard
    st.markdown("#### 🥇 Points Leaderboard")
    sorted_p = sorted(PARTICIPANTS, key=lambda x: x["points"], reverse=True)
    for rank, p in enumerate(sorted_p, 1):
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"#{rank}"
        level_progress = (p["points"] % 500) / 500
        with st.expander(f"{medal} **{p['avatar']} {p['name']}** — {p['points']:,} pts | Level {p['level']} | {p['team']}", expanded=(rank <= 3)):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"**Level:** {p['level']}")
                st.progress(level_progress)
                st.markdown(f"**City:** {p['city']} | **Streak:** {p['streak_days']} days 🔥")
            with col2:
                st.markdown(f"**CO₂ Saved:** {p['co2_saved_kg']} kg")
                st.markdown(f"**Challenges Done:** {p['challenges_completed']}")
            with col3:
                st.markdown("**Badges:**")
                for badge in p["badges"]:
                    st.markdown(f"  {badge}")

    # CO₂ leaderboard
    st.markdown("#### 🌍 CO₂ Saved Leaderboard")
    co2_df = pd.DataFrame([{"Participant": f"{p['avatar']} {p['name']}", "CO₂ Saved (kg)": p["co2_saved_kg"]}
                           for p in sorted(PARTICIPANTS, key=lambda x: x["co2_saved_kg"], reverse=True)])
    fig = px.bar(co2_df, x="CO₂ Saved (kg)", y="Participant", orientation="h",
                 title="CO₂ Saved by Participant", color="CO₂ Saved (kg)",
                 color_continuous_scale="Greens")
    fig.update_layout(template="plotly_dark", height=450, plot_bgcolor="rgba(0,0,0,0)",
                      paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"), yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════════
# TAB 2: ACTIVE CHALLENGES
# ═══════════════════════════════════════════════════════════════════════════
def render_active_challenges():
    st.markdown("### 🔥 Active Challenges")

    total_participants = sum(c["participants"] for c in ACTIVE_CHALLENGES)
    total_completions = sum(c["completions"] for c in ACTIVE_CHALLENGES)
    total_points = sum(c["points"] for c in ACTIVE_CHALLENGES)
    completion_rate = total_completions / total_participants * 100 if total_participants else 0

    cols = st.columns(4)
    for i, (label, value, color) in enumerate([
        ("Active Challenges", len(ACTIVE_CHALLENGES), "#8b5cf6"),
        ("Total Participants", total_participants, "#22c55e"),
        ("Completion Rate", f"{completion_rate:.0f}%", "#3b82f6"),
        ("Points Available", f"{total_points:,}", "#f97316"),
    ]):
        with cols[i]:
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,rgba(255,255,255,0.05),rgba(255,255,255,0.02));
                        border:1px solid {color}30;border-radius:12px;padding:16px;text-align:center;">
                <div style="font-size:22px;font-weight:700;color:{color};">{value}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Challenge progress chart
    ch_df = pd.DataFrame([
        {"Challenge": c["name"].split("]")[1].strip() if "]" in c["name"] else c["name"],
         "Participants": c["participants"], "Completions": c["completions"],
         "Points": c["points"], "Difficulty": c["difficulty"]}
        for c in ACTIVE_CHALLENGES
    ])
    fig = px.bar(ch_df, x="Challenge", y=["Participants", "Completions"],
                 barmode="group", title="Challenge Participation vs Completions",
                 color_discrete_map={"Participants": "#3b82f6", "Completions": "#22c55e"})
    fig.update_layout(template="plotly_dark", height=400, plot_bgcolor="rgba(0,0,0,0)",
                      paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    st.plotly_chart(fig, use_container_width=True)

    # Challenge cards
    for challenge in ACTIVE_CHALLENGES:
        diff_color = {"Easy": "#22c55e", "Medium": "#eab308", "Hard": "#ef4444"}[challenge["difficulty"]]
        rate = challenge["completions"] / challenge["participants"] * 100 if challenge["participants"] else 0
        with st.expander(f"{'🟢' if challenge['difficulty'] == 'Easy' else '🟡' if challenge['difficulty'] == 'Medium' else '🔴'} {challenge['name']} — {challenge['points']} pts | {challenge['participants']} joined", expanded=False):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Duration:** {challenge['duration']}")
                st.markdown(f"**Difficulty:** :{diff_color}[{challenge['difficulty']}]")
                st.markdown(f"**Deadline:** {challenge['deadline']}")
                st.markdown(f"**Description:** {challenge['description']}")
                st.markdown(f"**Completion Rate:** {rate:.0f}%")
                st.progress(rate / 100)
            with col2:
                st.markdown("**📋 Rules:**")
                for rule in challenge["rules"]:
                    st.markdown(f"  • {rule}")
                st.info(f"🌍 **Impact:** {challenge['impact']}")
                if st.button(f"Join Challenge", key=f"join_{challenge['name'][:10]}"):
                    st.success(f"✅ Joined '{challenge['name']}'!")


# ═══════════════════════════════════════════════════════════════════════════
# TAB 3: TEAMS
# ═══════════════════════════════════════════════════════════════════════════
def render_teams():
    st.markdown("### 👥 Team Competitions")

    # Team comparison
    team_df = pd.DataFrame([
        {"Team": f"{t['icon']} {t['name']}", "Points": t["total_points"],
         "CO₂ Saved (kg)": t["total_co2_kg"], "Challenges Won": t["challenges_won"],
         "Members": t["members"]}
        for t in sorted(TEAMS, key=lambda x: x["total_points"], reverse=True)
    ])

    fig = px.bar(team_df, x="Team", y=["Points", "CO₂ Saved (kg)"], barmode="group",
                 title="Team Performance Comparison",
                 color_discrete_map={"Points": "#8b5cf6", "CO₂ Saved (kg)": "#22c55e"})
    fig.update_layout(template="plotly_dark", height=380, plot_bgcolor="rgba(0,0,0,0)",
                      paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    st.plotly_chart(fig, use_container_width=True)

    # Points per member scatter
    fig = px.scatter(team_df, x="Members", y="Points", size="CO₂ Saved (kg)",
                     text="Team", color="Team", title="Team Efficiency: Points per Member",
                     color_discrete_sequence=["#22c55e", "#3b82f6", "#8b5cf6", "#06b6d4"])
    fig.update_traces(textposition="top center", textfont_size=12)
    fig.update_layout(template="plotly_dark", height=380, plot_bgcolor="rgba(0,0,0,0)",
                      paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    st.plotly_chart(fig, use_container_width=True)

    # Team cards
    for team in sorted(TEAMS, key=lambda x: x["total_points"], reverse=True):
        team_members = [p for p in PARTICIPANTS if p["team"] == team["name"]]
        with st.expander(f"{team['icon']} **{team['name']}** — {team['total_points']:,} pts | {team['members']} members", expanded=False):
            st.markdown(f"*\"{team['motto']}\"*")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Total CO₂ Saved:** {team['total_co2_kg']:,} kg")
                st.markdown(f"**Challenges Won:** {team['challenges_won']}")
                st.markdown(f"**Created:** {team['created']}")
            with col2:
                st.markdown("**Members:**")
                for m in sorted(team_members, key=lambda x: x["points"], reverse=True):
                    st.markdown(f"  {m['avatar']} **{m['name']}** — {m['points']:,} pts (Level {m['level']})")


# ═══════════════════════════════════════════════════════════════════════════
# TAB 4: COMPLETED CHALLENGES
# ═══════════════════════════════════════════════════════════════════════════
def render_completed():
    st.markdown("### 🏁 Completed Challenges")

    total_participants = sum(c["participants"] for c in COMPLETED_CHALLENGES)
    total_completions = sum(c["completions"] for c in COMPLETED_CHALLENGES)
    total_co2 = sum(c["total_co2_kg"] for c in COMPLETED_CHALLENGES)

    cols = st.columns(3)
    for i, (label, value, color) in enumerate([
        ("Completed", len(COMPLETED_CHALLENGES), "#8b5cf6"),
        ("Total Participants", total_participants, "#22c55e"),
        ("Total CO₂ Impact", f"{total_co2:,} kg", "#3b82f6"),
    ]):
        with cols[i]:
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,rgba(255,255,255,0.05),rgba(255,255,255,0.02));
                        border:1px solid {color}30;border-radius:12px;padding:16px;text-align:center;">
                <div style="font-size:22px;font-weight:700;color:{color};">{value}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Completion rates
    comp_df = pd.DataFrame([
        {"Challenge": c["name"], "Participants": c["participants"],
         "Completions": c["completions"],
         "Rate": c["completions"]/c["participants"]*100}
        for c in COMPLETED_CHALLENGES
    ])
    fig = px.bar(comp_df, x="Challenge", y=["Participants", "Completions"],
                 barmode="group", title="Participation vs Completion",
                 color_discrete_map={"Participants": "#3b82f6", "Completions": "#22c55e"})
    fig.update_layout(template="plotly_dark", height=380, plot_bgcolor="rgba(0,0,0,0)",
                      paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    st.plotly_chart(fig, use_container_width=True)

    # Challenge results cards
    for c in COMPLETED_CHALLENGES:
        rate = c["completions"] / c["participants"] * 100
        with st.expander(f"✅ {c['name']} — Winner: {c['winner']} | {c['completions']}/{c['participants']} completed ({rate:.0f}%)", expanded=False):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Date:** {c['date']}")
                st.markdown(f"**Completion Rate:** {rate:.0f}%")
                st.progress(rate / 100)
                st.markdown(f"**Winner:** 🏆 {c['winner']}")
            with col2:
                for key, val in c.items():
                    if key.startswith("total_") and key != "total_co2_kg":
                        label = key.replace("total_", "").replace("_", " ").title()
                        st.markdown(f"**{label}:** {val:,}")
                st.markdown(f"**Total CO₂ Impact:** {c['total_co2_kg']:,} kg")


# ═══════════════════════════════════════════════════════════════════════════
# TAB 5: BADGES & ACHIEVEMENTS
# ═══════════════════════════════════════════════════════════════════════════
def render_badges():
    st.markdown("### 🎖️ Badges & Achievements")

    # Badge rarity distribution
    rarity_counts = {}
    for b in BADGES:
        rarity_counts[b["rarity"]] = rarity_counts.get(b["rarity"], 0) + 1

    cols = st.columns(4)
    for i, (label, value, color) in enumerate([
        ("Total Badges", len(BADGES), "#8b5cf6"),
        ("Epic", rarity_counts.get("Epic", 0), "#f97316"),
        ("Rare", rarity_counts.get("Rare", 0), "#3b82f6"),
        ("Common", rarity_counts.get("Common", 0) + rarity_counts.get("Uncommon", 0), "#22c55e"),
    ]):
        with cols[i]:
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,rgba(255,255,255,0.05),rgba(255,255,255,0.02));
                        border:1px solid {color}30;border-radius:12px;padding:16px;text-align:center;">
                <div style="font-size:22px;font-weight:700;color:{color};">{value}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Rarity pie chart
    fig = px.pie(values=list(rarity_counts.values()), names=list(rarity_counts.keys()),
                 title="Badge Rarity Distribution",
                 color_discrete_map={"Epic": "#f97316", "Rare": "#8b5cf6",
                                     "Uncommon": "#3b82f6", "Common": "#22c55e"})
    fig.update_layout(template="plotly_dark", height=320, plot_bgcolor="rgba(0,0,0,0)",
                      paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e2e8f0"))
    st.plotly_chart(fig, use_container_width=True)

    # Badge cards
    rarity_colors = {"Epic": "#f97316", "Rare": "#8b5cf6", "Uncommon": "#3b82f6", "Common": "#22c55e"}
    for badge in sorted(BADGES, key=lambda x: x["holders"], reverse=True):
        r_color = rarity_colors.get(badge["rarity"], "#6b7280")
        with st.expander(f"{badge['icon']} **{badge['name']}** — :{r_color}[{badge['rarity']}] | {badge['holders']} holders", expanded=False):
            st.markdown(f"**Description:** {badge['description']}")
            st.markdown(f"**Rarity:** :{r_color}[{badge['rarity']}] | **Holders:** {badge['holders']}")
            st.progress(badge["holders"] / 30)  # Out of 30 potential holders


# ═══════════════════════════════════════════════════════════════════════════
# MAIN APP
# ═══════════════════════════════════════════════════════════════════════════
def main():
    st.set_page_config(page_title="Community Sustainability Challenges", page_icon="🏆", layout="wide")

    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%); }
    .stTabs [data-baseweb="tab-list"] { gap: 8px; background: rgba(255,255,255,0.03); border-radius: 12px; padding: 6px; }
    .stTabs [data-baseweb="tab"] { border-radius: 10px; padding: 10px 20px; font-weight: 600; }
    .stTabs [aria-selected="true"] { background: linear-gradient(135deg, #22c55e, #eab308); color: white; }
    .stExpander { background: rgba(255,255,255,0.02); border: 1px solid rgba(34,197,94,0.2); border-radius: 10px; }
    h1 { background: linear-gradient(135deg, #22c55e, #eab308, #f97316); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    h2 { background: linear-gradient(135deg, #22c55e, #eab308); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    </style>""", unsafe_allow_html=True)

    st.markdown("# 🏆 Community Sustainability Challenges")
    st.markdown("Gamified eco-challenges with leaderboards, team competitions, and badge achievements.")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🏆 Leaderboards", "🔥 Active Challenges", "👥 Teams",
        "🏁 Completed", "🎖️ Badges"
    ])

    with tab1:
        render_leaderboards()
    with tab2:
        render_active_challenges()
    with tab3:
        render_teams()
    with tab4:
        render_completed()
    with tab5:
        render_badges()


if __name__ == "__main__":
    main()
