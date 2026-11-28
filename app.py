import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import random

st.set_page_config(page_title="GTA Sindh | Kafeel Edition", page_icon="🚗", layout="wide")

# A lightweight 2D playable concept. This is not a 3D GTA clone.
LOCATIONS = {
    "Pakka Qila": (-6, 5),
    "Shahi Bazaar": (-3, 2),
    "Rani Bagh": (2, 4),
    "Latifabad": (7, 1),
    "Qasimabad": (-7, -4),
    "Mehran University (Jamshoro)": (1, -7),
    "Hyderabad Railway Station": (5, -4),
}

if "player_x" not in st.session_state:
    st.session_state.player_x = 0
    st.session_state.player_y = 0
    st.session_state.in_car = False
    st.session_state.money = 500
    st.session_state.completed = []
    st.session_state.health = 100

st.title("🚗 GTA Sindh – Kafeel Ahmed Shah Edition")
st.caption("Offline-friendly 2D open-world prototype • Hyderabad-inspired starter map")

with st.sidebar:
    st.header("Player Profile")
    st.write("**Kafeel Ahmed Shah**")
    st.write("Jacket: `KAFEEL AHMED SHAH`")
    st.metric("Money", f"Rs. {st.session_state.money}")
    st.metric("Health", f"{st.session_state.health}%")
    st.metric("Vehicle", "Driving" if st.session_state.in_car else "On foot")
    st.divider()
    st.subheader("Mission")
    mission = st.selectbox("Choose destination", list(LOCATIONS.keys()))
    if st.button("Start mission", use_container_width=True):
        st.session_state.target = mission
        st.success(f"Mission started: Visit {mission}")
    if st.button("Reset game", use_container_width=True):
        for key in ["player_x", "player_y", "money", "health"]:
            st.session_state[key] = {"player_x": 0, "player_y": 0, "money": 500, "health": 100}[key]
        st.session_state.in_car = False
        st.session_state.completed = []
        st.session_state.pop("target", None)
        st.rerun()

st.subheader("Hyderabad City Map")
st.info("This first version uses a fictionalized, simplified layout. It is not a surveyed street map or a full 3D recreation of Hyderabad/Sindh.")

left, right = st.columns([1.5, 1])
with left:
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.set_facecolor("#d9d1b8")
    # Simple city blocks and road grid
    for x in [-8, -4, 0, 4, 8]:
        ax.plot([x, x], [-9, 9], color="#555555", linewidth=8, solid_capstyle="butt")
        ax.plot([x, x], [-9, 9], color="white", linewidth=0.8, linestyle="--")
    for y in [-8, -4, 0, 4, 8]:
        ax.plot([-10, 10], [y, y], color="#555555", linewidth=8, solid_capstyle="butt")
        ax.plot([-10, 10], [y, y], color="white", linewidth=0.8, linestyle="--")
    # Parks / landmark blocks
    ax.add_patch(Rectangle((1.0, 3.0), 2.0, 2.0, color="#69a86a", alpha=.9))
    ax.text(2, 4, "Rani Bagh", ha="center", va="center", fontsize=8)
    ax.add_patch(Rectangle((-7.2, 4.2), 2.3, 1.6, color="#c28b58", alpha=.9))
    ax.text(-6.05, 5, "Pakka Qila", ha="center", va="center", fontsize=8)
    for name, (x, y) in LOCATIONS.items():
        ax.scatter(x, y, s=45, marker="s", color="#243b63", zorder=4)
        ax.annotate(name, (x, y), xytext=(5, 5), textcoords="offset points", fontsize=7)
    # Player marker
    ax.scatter(st.session_state.player_x, st.session_state.player_y,
               s=180 if st.session_state.in_car else 100,
               marker="s" if st.session_state.in_car else "o",
               color="#e53935", edgecolor="white", linewidth=1.5, zorder=6)
    ax.annotate("KAFEEL", (st.session_state.player_x, st.session_state.player_y),
                xytext=(7, -12), textcoords="offset points", fontsize=8, weight="bold")
    ax.set_xlim(-10, 10); ax.set_ylim(-10, 10)
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("Hyderabad – Prototype City Map")
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with right:
    st.markdown("### Movement Controls")
    st.caption("Use the buttons to move around the prototype map.")
    c1, c2, c3 = st.columns(3)
    def move(dx, dy):
        speed = 2 if st.session_state.in_car else 1
        st.session_state.player_x = max(-9, min(9, st.session_state.player_x + dx * speed))
        st.session_state.player_y = max(-9, min(9, st.session_state.player_y + dy * speed))
    with c2:
        if st.button("⬆️ North", use_container_width=True): move(0, 1)
    with c1:
        if st.button("⬅️ West", use_container_width=True): move(-1, 0)
    with c2:
        if st.button("⬇️ South", use_container_width=True): move(0, -1)
    with c3:
        if st.button("➡️ East", use_container_width=True): move(1, 0)

    st.divider()
    if st.button("🚘 Enter / Exit vehicle", use_container_width=True):
        st.session_state.in_car = not st.session_state.in_car
        st.rerun()
    st.write("Vehicle speed: 2 map units per move" if st.session_state.in_car else "Walking speed: 1 map unit per move")

    if "target" in st.session_state:
        tx, ty = LOCATIONS[st.session_state.target]
        distance = ((tx-st.session_state.player_x)**2 + (ty-st.session_state.player_y)**2)**0.5
        st.markdown(f"**Active mission:** Reach {st.session_state.target}")
        st.progress(max(0.0, min(1.0, 1 - distance / 20)))
        st.caption(f"Approx. map distance: {distance:.1f}")
        if distance < 1.5 and st.session_state.target not in st.session_state.completed:
            st.session_state.completed.append(st.session_state.target)
            st.session_state.money += 250
            st.success("Mission completed! Reward: Rs. 250")
            st.rerun()

st.divider()
st.subheader("Planned full-game features")
st.write("3D world • detailed real Hyderabad roads and landmarks • vehicles • pedestrian/traffic AI • interiors • story missions • save/load • day/night • Android touch controls.")
st.caption("This Streamlit build is a small 2D prototype/demo. It does not yet contain 3D GTA Vice City gameplay, a complete Sindh map, real vehicle theft mechanics, or an APK.")
