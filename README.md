# GTA Sindh – Kafeel Ahmed Shah Edition (Streamlit Prototype)

## Files
- `app.py` — Streamlit 2D open-world concept/demo
- `requirements.txt` — Python dependencies
- `README.md` — setup and usage guide

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Prototype controls
- Use the on-screen North / South / East / West buttons to move.
- Select a destination and start a mission.
- Use Enter / Exit vehicle to switch between walking and faster vehicle movement.
- Reach the selected landmark to complete the simple destination mission.

## Current scope and limitations
This is a **small 2D Streamlit prototype**, not a full GTA Vice City-style 3D game. It uses a fictionalized, simplified Hyderabad-inspired layout and placeholder markers. It does not include a geographically accurate Hyderabad/Sindh map, 3D character models, real driving physics, NPC AI, interiors, voice/audio, or Android APK export.

A full 3D open-world game should be developed in a game engine such as Godot or Unity. Streamlit is suitable for a browser-based prototype, dashboard, or management interface, not a real-time 3D game engine.

## Planned next stages
1. Replace the placeholder map with permitted, accurate geographic road/building data.
2. Create 3D models for Pakka Qila, Latifabad, Qasimabad, Rani Bagh, Shahi Bazaar, and Mehran University in Jamshoro.
3. Add 3D character, vehicles, enter/exit interactions, camera and collision.
4. Add pedestrian and traffic systems, missions, save/load, and audio.
5. Build and test Android/PC exports in Godot or Unity.

## Project identity
**Game title:** GTA Sindh – Kafeel Ahmed Shah Edition  
**Main character:** Kafeel Ahmed Shah  
**Jacket text:** KAFEEL AHMED SHAH
