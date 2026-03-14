<div align="center">

# 🤖 Groq Finance Agent

### ⚡ A blazing-fast AI-powered finance assistant built with Groq + Agno + Llama 3.1

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Groq](https://img.shields.io/badge/Groq-LPU%20Powered-F55036?style=for-the-badge&logo=groq&logoColor=white)](https://groq.com)
[![Agno](https://img.shields.io/badge/Agno-Agent%20Framework-6C63FF?style=for-the-badge)](https://agno.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Free Tier](https://img.shields.io/badge/API-FREE%20TIER-brightgreen?style=for-the-badge)](https://console.groq.com)

<br/>

> **Ask anything about stocks, markets, and financial news — get answers in under 10 seconds, completely free!**

</div>

---

## ✨ What Can It Do?

| Capability | Example |
|---|---|
| 📈 **Live Stock Prices** | *"What is the current price of Apple AAPL?"* |
| 📊 **Financial Metrics** | *"What is the market cap and P/E ratio of NVIDIA?"* |
| 📰 **Market News** | *"What's the latest news about Tesla?"* |
| 🔍 **Stock Comparison** | *"Compare Microsoft vs Google stock price"* |
| 💹 **Any Ticker** | Works with any publicly traded stock worldwide |

---

## 🏗️ Architecture

```
┌─────────────────┐     WebSocket     ┌──────────────────┐
│   Agno OS UI    │ ◄───────────────► │  Local Backend   │
│ os.agno.com     │                   │ localhost:7777   │
└─────────────────┘                   └────────┬─────────┘
                                               │
                              ┌────────────────┼─────────────────┐
                              │                │                 │
                    ┌─────────▼──────┐ ┌───────▼──────┐ ┌──────▼──────┐
                    │  Groq LLM API  │ │  YFinance    │ │ DuckDuckGo  │
                    │ llama-3.1-8b   │ │ Stock Data   │ │ Web Search  │
                    └────────────────┘ └──────────────┘ └─────────────┘
```

---

## 🚀 Quick Start

### Step 1 — Clone the repo

```bash
git clone https://github.com/harshaddhonde4/Groq_Finance_Agent.git
cd Groq_Finance_Agent
```

### Step 2 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Get your FREE Groq API Key

1. Go to 👉 **[https://console.groq.com/keys](https://console.groq.com/keys)**
2. Sign up for free (no credit card needed)
3. Click **"Create API Key"**
4. Copy the key (starts with `gsk_...`)

### Step 4 — Set up your environment

```bash
cp .env.example .env
```

Open `.env` and paste your key:

```env
GROQ_API_KEY=gsk_your_key_here
```

### Step 5 — Run the agent

```bash
python gemini_finance_agent.py
```

### Step 6 — Open the UI

Visit 👉 **[https://os.agno.com](https://os.agno.com)**

- Sign up for free
- Connect your local agent at `http://localhost:7777`
- Start chatting with **Groq Finance Agent** 🎉

---

## 💬 Demo

<div align="center">

| Query | Response Time |
|---|---|
| *"What is Apple AAPL current stock price?"* | ⚡ ~8 seconds |
| *"What is Tesla TSLA price?"* | ⚡ ~8 seconds |
| *"Latest news about NVIDIA?"* | ⚡ **5 seconds** |

</div>

---

## 📦 Tech Stack

| Technology | Purpose | Free Tier |
|---|---|---|
| 🟠 **[Groq](https://groq.com)** | LLM inference (ultra-fast LPU chip) | ✅ 14,400 req/day |
| 🦙 **Llama 3.1 8B Instant** | Language model for reasoning & tool use | ✅ Free |
| 🐍 **[Agno](https://agno.com)** | Agent framework + UI | ✅ Free |
| 📈 **YFinance** | Real-time stock data | ✅ Free |
| 🦆 **DuckDuckGo** | Web search for financial news | ✅ Free |

> **100% Free to run** — no credit card required for any component!

---

## 📁 Project Structure

```
Groq_Finance_Agent/
├── gemini_finance_agent.py   # Main agent code
├── requirements.txt          # Python dependencies
├── .env.example              # Template for environment variables
├── .env                      # Your API key (⚠️ never commit this!)
└── README.md
```

---

## ⚙️ Configuration

The agent auto-loads your API key via `python-dotenv`. No need to set environment variables manually.

To change the model, edit `gemini_finance_agent.py`:

```python
# Available Groq models (all free tier):
model=Groq(id="llama-3.1-8b-instant")    # Fastest ⚡
model=Groq(id="llama-3.3-70b-versatile") # Most capable 🧠
```

---

## 🔒 Security

- ✅ `.env` is in `.gitignore` — your API key is **never** committed
- ✅ `.env.example` is committed as a safe template
- ✅ No keys are hardcoded in source code

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

---

<div align="center">

**Built with ❤️ using [Agno](https://agno.com) + [Groq](https://groq.com)**

⭐ Star this repo if you found it useful!

</div>
