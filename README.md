# 🎬 CinemaCityHub

**Your Ultimate Telegram Movie Filter Bot**

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)](https://python.org)
[![Pyrogram](https://img.shields.io/badge/Pyrogram-2.0-green?style=for-the-badge)](https://pyrogram.org)
[![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-brightgreen?style=for-the-badge&logo=mongodb)](https://mongodb.com)
[![Render](https://img.shields.io/badge/Hosted-Render-blueviolet?style=for-the-badge)](https://render.com)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

---

## ✨ Features

- 🔍 Search movies by name instantly
- 🌐 Filter by language — Tamil, Hindi, English, Telugu, Malayalam & more
- 📽️ Filter by quality — 4K, 1080p, 720p, 480p
- ⏳ Auto-delete files after 5 minutes
- 🔒 Force subscribe — users must join channel
- 🚀 Always online — keep-alive + self-ping on Render free tier
- 🍃 MongoDB — fast indexed search

---

## 📁 Project Structure

```
CinemaCityHub/
├── bot.py              ← Main bot + all handlers registered
├── config.py           ← Environment variables
├── database.py         ← MongoDB operations
├── handlers.py         ← Search, index, all callback logic
├── force_sub.py        ← Force subscribe system
├── auto_delete.py      ← Auto-delete countdown timer
├── lang_detector.py    ← Language & quality detection
├── keyboards.py        ← All inline button layouts
├── keep_alive.py       ← aiohttp HTTP server for Render
├── pinger.py           ← Self-ping every 10 min
├── render.yaml         ← Render auto-deploy config
├── requirements.txt    ← Python dependencies
├── .env.example        ← Credential template
├── .gitignore          ← Protect secrets
└── README.md
```

---

## 🚀 Quick Deploy

### 1. Clone
```bash
git clone https://github.com/YOUR_USERNAME/CinemaCityHub
cd CinemaCityHub
```

### 2. Install
```bash
pip install -r requirements.txt
```

### 3. Configure
```bash
cp .env.example .env
# Fill in .env with your credentials
```

### 4. Run locally
```bash
python bot.py
```

### 5. Deploy on Render (free)
- Go to [render.com](https://render.com)
- New Web Service → connect GitHub repo
- Add all env variables
- Start command: `python bot.py`
- Plan: **Free**

---

## ⚙️ Environment Variables

| Variable | Description |
|---|---|
| `API_ID` | From my.telegram.org |
| `API_HASH` | From my.telegram.org |
| `BOT_TOKEN` | From @BotFather |
| `MONGO_URI` | MongoDB Atlas connection string |
| `DB_CHANNEL` | Channel ID for file storage |
| `FORCE_SUB_CHANNEL` | Channel users must join |
| `FORCE_SUB_INVITE` | Invite link for force-sub channel |
| `BOT_USERNAME` | Your bot's username |
| `AUTO_DELETE_SECONDS` | Delete timer (default: 300) |
| `RENDER_URL` | Your Render URL for self-ping |

---

## 🤖 Bot Must Be Admin In

| Chat | Permission needed |
|---|---|
| Force sub channel | Read members |
| Movie group | Delete messages |
| DB channel | Read messages |

---

## 🌐 Supported Languages

Tamil • Hindi • English • Telugu • Malayalam • Kannada • Bengali • Marathi • Punjabi • Dual Audio • Multi Audio

## 📽️ Supported Qualities

4K UHD • 1080p FHD • 720p HD • 480p SD • 360p CAM

---

## 📜 License

MIT License — free to use and modify.

---

<div align="center">Made with ❤️ — CinemaCityHub</div>
