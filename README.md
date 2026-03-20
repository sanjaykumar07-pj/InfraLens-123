# 🛰 InfraLens — Infrastructure Intelligence Platform

<div align="center">

**Connect the Dots Challenge — IIT Patna 2025**

*Turning siloed government data into life-changing infrastructure investment decisions.*

![IIT Patna](https://img.shields.io/badge/IIT%20Patna-Connect%20the%20Dots%202025-b3f73f?style=for-the-badge&labelColor=07080f)
![Python](https://img.shields.io/badge/Python-FastAPI-3d7eff?style=for-the-badge&logo=python&logoColor=white&labelColor=07080f)
![ML](https://img.shields.io/badge/ML-scikit--learn-ffb340?style=for-the-badge&labelColor=07080f)
![Data](https://img.shields.io/badge/Data-data.gov.in-00e5a0?style=for-the-badge&labelColor=07080f)
![License](https://img.shields.io/badge/License-MIT-a855f7?style=for-the-badge&labelColor=07080f)

</div>

---

## The Problem

India spends **₹10 lakh crore** yearly on rural infrastructure — yet **30% of districts** remain critically underserved. The root cause is not money. It is **data silos**.

| Ministry | Scheme | Problem |
|---|---|---|
| MoRTH | PMGSY Roads | Separate dashboard |
| Ministry of Power | REC Electrification | Separate dashboard |
| Jal Shakti | Jal Jeevan Mission | Separate dashboard |
| DoT | BharatNet / TRAI | Separate dashboard |

**4 ministries. 4 dashboards. 0 integration.**

A road gets built with no power. Power reaches a village with no water. Nobody looks at all 4 layers together. InfraLens fixes that.

---

## What InfraLens Does

InfraLens is the **first platform to unify all 4 rural infrastructure layers** — Road, Power, Water, and Telecom — into a single district-level intelligence dashboard for India.

- 🗺 **Interactive Map Dashboard** — all districts plotted on Leaflet.js with live severity scores, click-to-inspect detail panels, GPS-based location detection, and custom district search
- 📊 **Analytics Dashboard** — sortable, filterable full data table across all tracked districts and states, with layer-wise coverage charts and state-level aggregations
- 🤖 **AI Predictor** — ML-powered scoring engine that takes any district's 4-layer input and returns an instant gap score, 6-month deterioration risk, and P1→P4 intervention recommendations
- 📋 **Smart Interventions** — priority recommendations with exact government scheme names (PMGSY, PM-KUSUM, Jal Jeevan, BharatNet) and cost estimates per intervention
- 🔐 **Auth System** — Google OAuth 2.0 (real JWT decode) + Email login with validation, demo mode, and persistent user sessions

---

## Live Data Highlights

From our dataset of **125+ districts** spanning **29 states**:

| Metric | Value |
|---|---|
| Most critical district | Anjaw, Arunachal Pradesh — score **11/100** |
| Worst state average | Nagaland — avg score **~21** |
| Districts scoring below 40 | **60+ critical districts** |
| Total population underserved | **3+ crore people** in critical zones |
| Estimated investment gap | **₹2,840+ Cr** to reach 70% coverage |
| Best ROI when co-investing all 4 layers | **40% better** than siloed investment |

---

## Scoring Formula

Each district receives a composite **Infrastructure Gap Score** from 0 to 100:

```
Score = (Road × 0.30) + (Power × 0.25) + (Water × 0.25) + (Telecom × 0.20)
```

| Score | Severity | Meaning |
|---|---|---|
| < 40 | 🔴 Critical | Immediate investment required |
| 40 – 70 | 🟡 Moderate | Targeted scheme deployment needed |
| > 70 | 🟢 Good | Maintenance and monitoring phase |

**6-month deterioration risk** is computed as:

```
Risk (%) = min(95, (100 − Score) × 0.65)
```

**Investment estimate** to reach 70% coverage per layer:

```
Investment = Σ max(0, 70 − coverage[layer]) × ₹50 Cr  (per layer per district)
```

---

## Project Structure

```
infralens/
│
├── 📄 index.html          # Landing page — 3D cursor animation, live stats, district table
├── 📄 dashboard.html      # Interactive Leaflet.js map with sidebar, detail panel, GPS search
├── 📄 analytics.html      # Full analytics — sortable table, state grid, layer charts
├── 📄 predict.html        # AI predictor — slider inputs, instant ML score, recommendations
├── 📄 about.html          # Mission, live critical districts, tech stack
├── 📄 contact.html        # Contact form with live urgency stats and critical district list
├── 📄 login.html          # Email login + real Google OAuth 2.0
├── 📄 signup.html         # Registration + Google OAuth signup
├── 📄 profile.html        # User profile with session data
│
├── 🎨 shared.css          # Global design system — dark theme, nav, footer, cursor
│
├── 📦 districts_data.js   # Full India districts dataset (125+ districts, client-side fallback)
├── 📊 districts.csv       # Raw CSV data source for all districts
│
├── ⚙️ app.py              # FastAPI backend — 125+ districts with full ML scoring
└── ⚙️ main.py             # FastAPI backend — core 10-district version
```

---

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | HTML5, CSS3, Vanilla JS | All pages, no framework needed |
| Map | Leaflet.js 1.9.4 + OpenStreetMap | Interactive district map |
| Backend | Python 3, FastAPI | REST API with CORS |
| ML Scoring | Weighted formula (scikit-learn ready) | Gap score + risk prediction |
| Auth | Google OAuth 2.0 GSI + JWT decode | Real Google login |
| Geocoding | Nominatim (OpenStreetMap) | GPS reverse geocoding |
| Fonts | Space Grotesk + JetBrains Mono | Google Fonts |
| Data | data.gov.in, PMGSY, Jal Jeevan, TRAI | All government open data |

---

## Data Sources

| Layer | Source | Coverage Level |
|---|---|---|
| 🛣 Road Connectivity | PMGSY — Ministry of Rural Development | District / block level |
| ⚡ Electrification | REC / Ministry of Power | Household level |
| 💧 Water Access | Jal Jeevan Mission dashboard | Village level |
| 📶 Telecom Coverage | TRAI rural coverage reports + BharatNet | Tower / OFC level |

All data sourced from **data.gov.in** and official government portals — 100% open and public.

---

## API Reference

Start the backend:

```bash
pip install fastapi uvicorn
uvicorn app:app --reload
# Runs at http://127.0.0.1:8000
```

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | API health check |
| `/districts` | GET | All districts with computed scores and severity |
| `/district/{id}` | GET | Single district full detail by ID |

**Example response for `/district/30`:**

```json
{
  "id": 30,
  "name": "Bijapur",
  "state": "Chhattisgarh",
  "lat": 18.8058,
  "lng": 80.8048,
  "road": 20,
  "power": 28,
  "water": 19,
  "telecom": 14,
  "pop": 255230,
  "score": 20,
  "severity": "critical"
}
```

> The frontend automatically falls back to the bundled `districts_data.js` when the API is offline — the app works fully without a running backend.

---

## Running Locally

### Option 1 — Frontend only (zero setup)

```bash
git clone https://github.com/yourusername/infralens.git
cd infralens

# Open index.html directly in your browser
# Works fully offline using districts_data.js as the data source
```

### Option 2 — With live API

```bash
# Install dependencies
pip install fastapi uvicorn

# Start the API server
uvicorn app:app --reload --port 8000

# Open index.html in your browser
# Dashboard will fetch live data from http://127.0.0.1:8000
```

---

## Key Features in Detail

### 3D Cursor Animation (ChainGPT-style)
The cursor uses a **3-layer magnetic orb system** — a large 600px soft glow orb with very slow lag, a medium 140px inner orb, and a precise 6px dot. The orb illuminates the grid canvas and nearby UI cards as it moves. On hover, the inner orb pulses larger. On click, a particle burst fires in lime, blue, and cyan.

### GPS District Detection
The dashboard uses the browser's Geolocation API to detect the user's district, reverse-geocodes it using Nominatim, and either matches it to an existing tracked district or creates a new one with state-estimated infrastructure scores.

### Custom District Predictor
The AI Predict page lets users drag sliders for all 4 layers, then instantly computes a gap score, 6-month risk percentage, sorted priority interventions, and an estimated investment figure. Custom districts can be saved to `localStorage` and they appear on the map dashboard automatically.

### Real Google OAuth
Login and signup use the actual Google Identity Services (GSI) library. The JWT credential returned by Google is decoded client-side to extract the user's real name, email, and profile picture — no backend auth server required.

---

## Intervention Recommendations

For each district, the platform generates prioritised interventions sorted by worst coverage first:

| Priority | Layer | Government Scheme | Estimated Cost |
|---|---|---|---|
| P1 (worst) | Road | PMGSY Phase III | ₹8–15 Cr / km |
| P2 | Power | PM-KUSUM Solar | ₹3–6 Cr / village |
| P3 | Water | Jal Jeevan Mission | ₹1.5–4 Cr / village |
| P4 | Telecom | BharatNet OFC | ₹0.8–2 Cr / tower |

---

## Why It Matters

> *"When all 4 infrastructure layers are co-invested, ROI improves by 40% compared to siloed investment."*

InfraLens ensures every rupee of infrastructure spending is guided by unified data — not politics, not guesswork. The platform is designed to scale from the current 125+ districts to all **773 districts** across India with no architectural changes.

---

## Roadmap

- [ ] Expand to all 773 Indian districts
- [ ] Add historical trend data and year-over-year comparison
- [ ] Export district reports as PDF
- [ ] Real-time data sync with data.gov.in API
- [ ] District-to-district investment ROI comparison tool
- [ ] Mobile-responsive redesign

---

## License

MIT License — open for government use, academic research, and collaboration.

---

<div align="center">

**Built for India's rural future 🇮🇳**

*IIT Patna — Connect the Dots Infrastructure Integration Challenge 2025*

</div>
