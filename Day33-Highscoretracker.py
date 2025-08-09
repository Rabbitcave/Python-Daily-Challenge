import streamlit as st
import os
import json
from datetime import datetime

# --- High Score File ---
SCORE_FILE = "high_scores.json"

# --- Functions ---
def load_scores():
    """Load scores from file."""
    if not os.path.exists(SCORE_FILE):
        return []
    with open(SCORE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_score(player_name, score):
    """Save new score to file."""
    scores = load_scores()
    scores.append({
        "name": player_name,
        "score": score,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    # Sort scores (highest first)
    scores.sort(key=lambda x: x["score"], reverse=True)
    with open(SCORE_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=4)

# --- Streamlit Page Setup ---
st.set_page_config(page_title="🎮 Game High Scores", page_icon="🏆", layout="centered")
st.title("🏆 Game High Score Leaderboard")
st.markdown("Track your best scores and compete with friends!")

# --- Input for New Score ---
with st.expander("➕ Add Your Score", expanded=True):
    player_name = st.text_input("👤 Player Name", placeholder="Enter your name...")
    score = st.number_input("🎯 Score", min_value=0, step=1)

    if st.button("💾 Save Score"):
        if player_name.strip():
            save_score(player_name.strip(), score)
            st.success(f"✅ Score saved for {player_name}!")
        else:
            st.error("❌ Please enter a player name.")

# --- Display Leaderboard ---
st.subheader("📜 Leaderboard")
scores = load_scores()

if scores:
    for idx, entry in enumerate(scores[:10], start=1):
        st.markdown(
            f"""
            <div style="padding:10px; border-radius:10px; margin:5px;
                        background-color:{'#FFD700' if idx==1 else '#C0C0C0' if idx==2 else '#CD7F32' if idx==3 else '#F5F5F5'}">
                <b>#{idx}</b> 🎮 <b>{entry['name']}</b> — {entry['score']} points  
                <small style="color:gray;">🕒 {entry['date']}</small>
            </div>
            """,
            unsafe_allow_html=True
        )
else:
    st.warning("⚠ No scores yet. Be the first to add one!")
