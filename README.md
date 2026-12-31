# 🎴 Team Lotería 2026

A multiplayer, voice-first **Team Lotería** built with Streamlit for 10–12 concurrent players across **USA, Guatemala, Colombia, and Mexico** — featuring humorous Dev, RPA, AI Agent, Data/BI, Millennial/Gen-Z pop culture, and regional flavor cards.

## Features (v1.0)
- **Lightweight Login & Host Controls:** Shared Team Passcode + Nickname + custom Bean Marker (`🫘 ☕ 🤖 📊 🥑 🦜 🔥 🌮 💀 ⭐`) + separate Host/Caller PIN. Refreshing mid-game recovers your exact board and placed beans.
- **36 Short-Title Cards:** 1–2 word punchy titles (*The Developer, AI Agent, Botzy, Hacker, Bender, Digital Diva, 1 on 1, Axolotl, Elote, Torta, Pyramid, Mariachi, Piñata, Luchador, Tinto, Quetzal, El Jefe*, etc.) with humorous artwork and optional 1-line Host *dichos*.
- **Fast Manual Dealing + Chaos Auto-Timer:** Rapid-click **"Deal Next Card"** for audible MS Teams chaos, or turn on server-synced Auto-Deal (**Chill 8s / Fast 5s / Chaos 2.5s / Unhinged 1.5s**).
- **Casual vs. Hardcore Mode:**
  - **Casual:** Shows a sleek sliver of the **previous 2 cards** peeking behind the full top card.
  - **Hardcore:** Top card only — blink and you miss it!
- **Instant Manual Bean Placement:** Zero-CDN custom HTML/CSS/JS 4×4 *tabla* with 0ms click-to-place beans and zero auto-daubing.
- **Full Board (16/16) Only + ¡Falsa Lotería!:** Win condition is always filling all 16 tiles. Calling *¡LOTERÍA!* early or on an uncalled card blasts a hilarious room-wide roast banner and triggers an 8-second cooldown.

## Run Locally
```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
.venv\Scripts\streamlit.exe run app.py
```
Default local credentials (if no `.streamlit/secrets.toml` exists):
- **Team Passcode:** `TEAM2026`
- **Host PIN:** `9999`

## Deploy to Streamlit Community Cloud (Free)
1. Push this repository to GitHub (`https://github.com/cesarths10/<repo-name>`).
2. Go to [share.streamlit.io](https://share.streamlit.io) → **Create app** → select your repo, branch `main`, and main file `app.py`.
3. Under **Advanced settings → Secrets**, add:
   ```toml
   TEAM_PASSCODE = "YOUR_TEAM_CODE"
   HOST_PIN = "YOUR_HOST_PIN"
   ```
4. Share the live `*.streamlit.app` link and Team Passcode in MS Teams!

## Upgrading Any Card Art Later
Drop any `.jpg` or `.png` named `<slug>.jpg` (e.g., `03_the_bot.jpg`) into `assets/raw_cards/` and run:
```powershell
.venv\Scripts\python.exe scripts/optimize_cards.py
```
It crops to 3:4 (`360×480`) and saves optimized `.webp` files to `assets/cards/`, which the app automatically prioritizes.
