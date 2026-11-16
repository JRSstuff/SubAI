<div align="center">

# 🌊 SubAI (TubigLoop)
### Turn Clogged Urban Drains into Verified Municipal Missions & Closed-Loop Recycling in Cagayan de Oro City

[![Next.js](https://img.shields.io/badge/Next.js-16.4.2-black?style=for-the-badge&logo=next.js)](https://nextjs.org/)
[![React](https://img.shields.io/badge/React-19.3.0-blue?style=for-the-badge&logo=react)](https://react.dev/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-38B2AC?style=for-the-badge&logo=tailwind-css)](https://tailwindcss.com/)
[![Firebase](https://img.shields.io/badge/Firebase-Firestore_%26_Auth-FFA000?style=for-the-badge&logo=firebase)](https://firebase.google.com/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-3.6_Flash_Vision-4285F4?style=for-the-badge&logo=google)](https://ai.google.dev/)
[![Leaflet GIS](https://img.shields.io/badge/Leaflet-GIS_Mapping-199900?style=for-the-badge&logo=leaflet)](https://leafletjs.com/)

<br />

<img src="docs/media/gifs/hero-subai-loop.gif" alt="SubAI Closed-Loop Walkthrough" width="92%" />

<br />

*From one photo of a clogged drain to a verified kilogram of recycled plastic, with auditable evidence at every step.*

</div>

---

## 🌧️ The Problem

In **Cagayan de Oro City (CDO)**, flash floods across major arterial corridors—Lapasan Highway, C.M. Recto, Carmen Market, Cogon Public Market, the USTP Quadrangle, and Macasandig—strike within **30 to 60 minutes** of sudden torrential rainfall. 

The root cause is rarely absent civil engineering: it is acute **drainage choking**. Stormwater culverts and curb inlets become choked with post-consumer PET bottles, single-use food sachets, construction rubble, and upstream dredged silt. When rainfall peaks, water backs up onto highways and urban communities. 

Citizens lack an auditable way to submit actionable reports, municipal maintenance teams respond blind without load estimations, and cleared debris often washes straight back into riverbanks or open dumps.

---

## 🏛️ The Philosophy

> "Software ra atong product. Atong trabaho kay klarohon ang report, assignment ug evidence. Ang actual cleanup ug recycling kay sa participating personnel ug partners."

*English Translation:*
> **"Our software coordinates information, assignments, and verified chain-of-custody evidence; physical handling and weighing are done by authorized sanitation personnel and certified recycling partners."**

**SubAI is NOT a gamified app.** There are no badges, leaderboard points, or token incentives. It is an auditable municipal command and chain-of-custody engine connecting Citizens, Reviewers/Dispatchers, Field Collectors, and Certified Recyclers (MRFs) under strict mathematical conservation rules.

---

## 🔄 How It Works

SubAI enforces an auditable 7-step loop across municipal stakeholders:

```mermaid
flowchart LR
    A["1. Citizen Intake\n(/report)"] --> B["2. Review Triage\n(/review)"]
    B --> C["3. Priority Dispatch\n(/review modal)"]
    C --> D["4. Field Collection\n(/tasks)"]
    D --> E["5. Recycler Handover\n(/tasks modal)"]
    E --> F["6. Four-Eyes Audit\n(/review)"]
    F --> G["7. Operations Dashboard\n(/dashboard)"]

    classDef citizen fill:#92EEFF,stroke:#0284C7,stroke-width:2px,color:#0F172A;
    classDef reviewer fill:#30AFFF,stroke:#0369A1,stroke-width:2px,color:#FFFFFF;
    classDef collector fill:#D8FFC5,stroke:#10B981,stroke-width:2px,color:#0F2E1B;
    classDef recycler fill:#C4F7CA,stroke:#059669,stroke-width:2px,color:#064E3B;
    classDef dashboard fill:#0F172A,stroke:#30AFFF,stroke-width:2px,color:#FFFFFF;

    class A citizen;
    class B,C,F reviewer;
    class D,E collector;
    class G dashboard;
```

### Municipal Closed-Loop Lifecycle Summary

| Step | Role | Action | Proof & Audit Record | Value to CDO |
| :---: | :--- | :--- | :--- | :--- |
| **1. Submit** | **Citizen** | Snaps drain obstruction photo, auto-locks GPS, reviews AI classification tags. | Compressed photo (<300 KB), GPS coords, immutable reference (`TL-2026-XXXX`). | Fast reporting (<15s) during storms on weak mobile networks. |
| **2. Review** | **Reviewer** | Audits intake queue, inspects high-res photo lightbox, links duplicates. | Linked report ID (`duplicate_of_id`), mandatory rejection audit note. | Eliminates redundant truck dispatches for the same culvert bottleneck. |
| **3. Assign** | **Reviewer** | Scores Obstruction (0–3) + Disruption (0–2) to compute 0–5 Priority Band; dispatches crew. | Active cleanup task order with target deadline and authorized crew assignment. | Objective mathematical scoring removes political favoritism from triage. |
| **4. Collect** | **Collector** | Clears culvert, takes after photo, logs category batch weights (+1/+5/+10kg). | Before & after clearance photos, segregated scale batch log (`collection_batches`). | Segregation at point of recovery preserves clean PET value; honest unmeasured toggle. |
| **5. Hand Over** | **Collector & MRF** | Delivers diverted plastic to certified MRF, logs accepted mass and receipt photo. | Recipient scale receipt ticket, remaining custody balance logged. | Rejected contaminated plastic is never silently booked as recycled. |
| **6. Confirm** | **Reviewer** | Audits scale receipt ticket, confirms accepted mass, and closes task order. | Reviewer confirmation timestamp and permanent work order disposition. | Four-eyes principle: collectors cannot self-approve recycling claims. |
| **7. Reconcile** | **Dashboard** | Reconciles citywide mass balance ledger, material fractions, and telemetry. | Exportable JSON audit telemetry file (`subai_audit_metrics_pilot.json`). | Total Collected = Recycled + Custody Balance + Residual/Silt. Zero greenwashing. |

---

## 🌟 Feature Tour

Throughout this walkthrough, we track a single continuous real-world case:  
**`TL-2026-4821 • C.M. Recto Highway Box Culvert Inflow`**

### Step 1: Citizen Intake & Gemini AI Vision (`/report`)

<p align="center">
  <img src="docs/media/gifs/scene1-report.gif" alt="Citizen Report Mobile Walkthrough" width="360" />
</p>

A citizen captures a photo of a clogged curb inlet. SubAI compresses the image client-side to under 300 KB (960×960 @ 0.72 JPEG) before transmission, ensuring reliable uploads during severe thunderstorms. With one tap, `navigator.geolocation` locks the coordinates and resolves the OpenStreetMap address. Google Gemini Vision scans the photo in real time—classifying the culvert structure, detecting PET bottles, sachets, and silt, and suggesting a descriptive summary. The citizen reviews the tags, adjusts severity, and submits to receive receipt **`TL-2026-4821`**.

> **Why this exists:** Reporting must complete in under 15 seconds during storms on degraded cellular networks, and AI suggestions must never be an unchallengeable black box.

---

### Step 2: Reviewer Triage Queue & Zoom Lightbox (`/review`)

<p align="center">
  <img src="docs/media/gifs/scene2-review-triage.gif" alt="Reviewer Triage Queue Walkthrough" width="800" />
</p>

Municipal dispatchers monitor the intake queue organized into tabs: *Submitted*, *Verified*, *Needs inspection*, *Rejected*, and *Handovers*. Dispatchers open report `TL-2026-4821` in a high-resolution zoom lightbox, inspecting debris density down to individual plastic containers. When multiple citizens report the same culvert bottleneck, dispatchers link duplicates directly to the primary ticket (`duplicate_of_id`), while any rejected reports require mandatory audit-logged explanations.

> **Why this exists:** Ten citizens photographing the same flooded culvert should produce one coordinated work order, not ten redundant truck dispatches; all rejections are permanently audit-logged.

---

### Step 3: Objective Priority Matrix & Crew Dispatch (`/review`)

<p align="center">
  <img src="docs/media/gifs/scene3-review-dispatch.gif" alt="Priority Matrix Dispatch Modal" width="800" />
</p>

Opening the dispatch modal for `TL-2026-4821`, the reviewer fills in the CEIW Priority Matrix: **Obstruction Severity (3)** plus **Traffic/Flood Disruption Impact (2)**, resolving to a **High Priority Band (5 / 5)**. The reviewer assigns **Facilities Operations Team 1**, sets a target completion deadline, and confirms the work order.

> **Why this exists:** Objective mathematical scoring removes favoritism and political bias from deciding which choked drainage bottleneck gets cleaned first.

---

### Step 4: Field Collection & Batch Scale Weighing (`/tasks`)

<p align="center">
  <img src="docs/media/gifs/scene4-collector-tasks.gif" alt="Field Collector Weighing Mobile" width="360" />
</p>

On mobile phones, drainage crews open task `TL-2026-4821` with color-coded priority badges. Crews review the citizen before photo and upload proof of the cleared drainage. Using quick-increment controls (+1, +5, +10 kg) calibrated to hanging field scales, crews log **30.0 kg of PET Bottles**, **4.0 kg of flexible plastics**, **4.0 kg of residual waste**, and **2.0 kg of dredged silt**. For remote ditches where scales are unavailable, crews toggle *"Scale Measurement Unavailable"* to record qualitative clearance with strictly 0 numeric kg.

> **Why this exists:** Segregation at the point of recovery preserves clean PET value; the honest unmeasured toggle ensures zero fabricated kilograms enter the municipal ledger.

---

### Step 5: Certified Recycler Handover (`/tasks`)

<p align="center">
  <img src="docs/media/gifs/scene5-collector-handover.gif" alt="Recycler Handover Modal Mobile" width="360" />
</p>

Under the *Completed* tab, the collector initiates a formal handover for `TL-2026-4821`. The collector selects **CDO Materials Recovery Facility (Barangay Lapasan)** and submits 30.0 kg of collected PET bottles. The MRF inspector accepts **24.0 kg** of clean beverage containers and rejects 6.0 kg of mud-contaminated labels. The interface automatically calculates:  
$$\text{Remaining Balance in Custody} = 30.0\text{ kg} - 24.0\text{ kg} = 6.0\text{ kg}$$  
The collector attaches digital weigh ticket photo #5192 and submits for review.

> **Why this exists:** Contaminated or rejected plastic is never silently booked as recycled; it remains in collector custody until re-sorted.

---

### Step 6: Four-Eyes Handover Audit & Task Close (`/review`)

<p align="center">
  <img src="docs/media/gifs/scene6-reviewer-confirm.gif" alt="Reviewer Handover Confirmation" width="800" />
</p>

Under the *Handovers (Step 6)* tab, a municipal reviewer inspects the uploaded MRF weigh ticket photo, verifies the accepted mass (24.0 kg), and executes **[Confirm Handover]**. Once confirmed, the reviewer issues **[Close Task (Step 7)]** with auditable disposition notes, permanently retiring the work order.

> **Why this exists:** A field collector cannot approve their own recycling claim; four-eyes verification enforces municipal governance.

---

### Step 7: Reconciled Mass Balance Dashboard (`/dashboard`)

<p align="center">
  <img src="docs/media/gifs/scene7-dashboard.gif" alt="Operations Dashboard Reconciled Mass Balance" width="800" />
</p>

The executive dashboard tracks municipal impact in real time across 4 core KPI cards:
- **Total Collected:** Total mass extracted across city culverts
- **Accepted Recycled:** Verified MRF diversion mass
- **Awaiting Handover:** Plastics remaining in collector custody
- **Residual & Silt:** Waste diverted to sanitary disposal

Officials can toggle between **Live Pilot** telemetry and **Grand Plan Demo** projections, view Recharts material category breakdowns, and export full JSON audit logs with one click.

> **Why this exists:** Every single gram is mathematically conserved across the entire city loop, eliminating greenwashing and phantom metrics.

---

### Bonus 1: Interactive GIS Drainage Hotspot Map (`/map`)

<p align="center">
  <img src="docs/media/gifs/bonus-map.gif" alt="Interactive GIS Map" width="800" />
</p>

An interactive Leaflet map displays geo-referenced drainage points color-coded by operational status:
- 🔴 **Red:** High priority unassigned obstruction (Score $\ge 4$)
- 🟡 **Amber:** Medium priority obstruction (Score 2–3)
- 🔵 **Cyan:** In progress / dispatched to field crew
- 🟢 **Green:** Fully cleared and verified culvert

Includes search filtering by street and a one-tap toggle to an accessible, screen-reader-compliant list view.

---

### Bonus 2: Rain Bank Stormwater Harvesting (`/rain-bank`)

<p align="center">
  <img src="docs/media/gifs/bonus-rain-bank.gif" alt="Rain Bank Harvesting Calculator" width="800" />
</p>

An engineering simulator for campus rooftop rainwater harvesting. Entering building roof area (e.g. 750 m²), rainfall intensity (e.g. 25 mm), and runoff coefficient (0.85), Rain Bank calculates projected stormwater yield:
$$\text{Harvested Yield (Liters)} = \text{Roof Area (m}^2) \times \text{Rainfall (mm)} \times \text{Runoff Efficiency (0.85)}$$
Features an animated cistern fullness gauge and overflow alert to project peak runoff diversion away from city streets.

---

### Bonus 3: Role-Based Access Control & Audit Telemetry (`/admin`)

<p align="center">
  <img src="docs/media/gifs/bonus-admin.gif" alt="Admin Portal & User Roles" width="800" />
</p>

System administrators manage municipal user roles (Citizen Reporter, Review Authority, Field Collector, Partner Recycler, System Administrator) and view comprehensive audit telemetry across all report lifecycles.

---

## ⚖️ The Mass Balance Guarantee

To eradicate phantom diversion metrics and greenwashing, SubAI enforces strict mathematical conservation across all collections:

$$\text{Total Weighed Mass} = \text{Accepted Recycled} + \text{Pending Handover} + (\text{Residual Waste} + \text{Dredged Silt})$$

### Custody Balance Preservation Rules
1. **Never Mark Rejected as Recycled:** If an MRF rejects 6.0 kg from a 30.0 kg PET delivery, that 6.0 kg remains tracked under the collector's custody balance. It is never marked as recycled.
2. **Honest Qualitative Clearances:** If crews clear remote ditches without hanging scales, toggling *"Scale Measurement Unavailable"* records `is_unmeasured: true` and `measured_kg: 0`. Qualitative clearances require before/after photo proof, but never inject fabricated kilograms into city reports.

---

## 👥 Roles and Permissions

| Role | Allowed Routes | Primary Permissions | Accountability |
| :--- | :--- | :--- | :--- |
| **Citizen Reporter** | `/report`, `/map` | Capture drain photo, pin GPS, review Gemini AI tags, submit report. | Geo-referenced evidence submitter. |
| **Review Authority** | `/review`, `/map`, `/dashboard` | Triage queue, link duplicate reports, score 0–5 priority, dispatch crews, confirm MRF receipts, close work orders. | Four-eyes municipal governance. |
| **Field Collector** | `/tasks`, `/map` | View dispatched tasks, upload before/after photos, log batch scale weights, initiate MRF handovers. | Physical field clearance & chain of custody. |
| **Partner Recycler** | `/dashboard`, `/tasks` | Inspect recovered plastic batches, issue scale receipt tickets, accept valid recyclable kilograms. | Certified material circular diversion. |
| **System Administrator** | All routes (`/admin`, etc.) | User governance, RBAC role reassignment, and system telemetry auditing. | Citywide platform oversight. |

---

## 🎥 Demo Video Walkthrough

Watch the complete **3-minute 20-second (200s)** end-to-end walkthrough demonstrating case **`TL-2026-4821`** moving through all 7 stages:

<p align="center">
  <a href="docs/media/video/subai_demo_walkthrough.mp4">
    <img src="docs/media/video/video_thumbnail.png" alt="Watch SubAI Demo Walkthrough Video" width="85%" />
  </a>
  <br />
  <strong><a href="docs/media/video/subai_demo_walkthrough.mp4">▶️ Watch Demo Video: docs/media/video/subai_demo_walkthrough.mp4</a></strong> (1080p, 30fps, 9.78 MB)
</p>

- 📄 **Spoken Narration Script:** [`docs/media/video/narration.md`](docs/media/video/narration.md) (with timestamps & rationales)
- 📝 **Closed Captions (.srt):** [`docs/media/video/subai_demo.srt`](docs/media/video/subai_demo.srt)

---

## 📸 Screenshots Gallery

| Citizen Intake (Mobile) | Reviewer Triage Queue (Desktop) |
| :---: | :---: |
| <img src="docs/media/screenshots/01-report-mobile.png" alt="01 Report Mobile" width="280" /> | <img src="docs/media/screenshots/02-review-triage.png" alt="02 Review Triage" width="480" /> |
| **Priority Matrix & Dispatch (Desktop)** | **Collector Batch Weighing (Mobile)** |
| <img src="docs/media/screenshots/03-review-dispatch.png" alt="03 Review Dispatch" width="480" /> | <img src="docs/media/screenshots/04-tasks-mobile.png" alt="04 Tasks Mobile" width="280" /> |
| **Recycler Handover Modal (Mobile)** | **Reviewer Handover Audit & Close (Desktop)** |
| <img src="docs/media/screenshots/05-handover-mobile.png" alt="05 Handover Mobile" width="280" /> | <img src="docs/media/screenshots/06-review-handover-confirm.png" alt="06 Review Handover Confirm" width="480" /> |
| **Reconciled Mass Balance Dashboard** | **Interactive GIS Drainage Map** |
| <img src="docs/media/screenshots/07-dashboard.png" alt="07 Dashboard" width="480" /> | <img src="docs/media/screenshots/08-map.png" alt="08 Map" width="480" /> |
| **Rain Bank Harvesting Model** | **Admin RBAC Governance** |
| <img src="docs/media/screenshots/09-rain-bank.png" alt="09 Rain Bank" width="480" /> | <img src="docs/media/screenshots/10-admin.png" alt="10 Admin" width="480" /> |

---

## 💻 Tech Stack

- **Framework:** [Next.js 16.4.2](https://nextjs.org/) (Turbopack, App Router, Server Actions)
- **UI Library:** [React 19.3.0](https://react.dev/) + TypeScript 5
- **Styling:** [Tailwind CSS v4](https://tailwindcss.com/)
- **Database:** [Cloud Firestore](https://firebase.google.com/docs/firestore) (`reports`, `cleanup_tasks`, `collection_batches`, `handovers`, `users`)
- **Authentication:** [Firebase Auth](https://firebase.google.com/docs/auth) with RBAC sessions
- **Multimodal AI:** [Google Gemini 3.6 Flash / 3.5 Flash](https://ai.google.dev/) (real-time multimodal drainage vision triage)
- **Geospatial Mapping:** [Leaflet 1.9.4](https://leafletjs.com/) with OpenStreetMap raster tiles
- **Animations:** [GSAP 3.15](https://greensock.com/gsap/) & [Framer Motion 14.6](https://www.framer.com/motion/)
- **Icons:** [Lucide React 1.61](https://lucide.dev/)
- **Media Automation:** Playwright, FFmpeg 7.1, Pillow

---

## 🚀 Getting Started

### Prerequisites
- Node.js 20+ (Node 22 LTS recommended)
- npm 10+
- Google Cloud / Firebase project with Firestore and Auth enabled
- Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/JRSstuff/SubAI.git
   cd SubAI
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment variables (`.env.local`):**
   ```env
   # Google Gemini API Key
   GEMINI_API_KEY=your_gemini_api_key

   # Firebase Configuration
   NEXT_PUBLIC_FIREBASE_API_KEY=your_firebase_api_key
   NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_project.firebaseapp.com
   NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_project_id
   NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_project.appspot.com
   NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_sender_id
   NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id
   ```

4. **Seed baseline presentation demo data:**
   ```bash
   node scripts/seed_demo_data.js
   ```

5. **Start local development server:**
   ```bash
   npm run dev
   ```
   Open [http://localhost:3000](http://localhost:3000) in your browser.

### 🔑 Demo Logins (Evaluation Only)
All demo accounts use password **`subai123`**:

| Account Alias | Email | Role | Default Route |
| :--- | :--- | :--- | :--- |
| `reporter` | `reporter@subai.ph` | Community Citizen | `/report` |
| `reviewer` | `reviewer@subai.ph` | Review Authority | `/review` |
| `collector` | `collector@subai.ph` | Field Collector | `/tasks` |
| `recycler` | `recycler@subai.ph` | Partner Recycler | `/dashboard` |
| `admin` | `admin@subai.ph` | System Administrator | `/admin` |

> *Note: These pre-configured credentials are provided solely for evaluation and demo review. Production deployments enforce strict Google OAuth and municipal SSO.*

---

## 📁 Project Structure

```text
TubigLoop/
├── docs/
│   └── media/
│       ├── gifs/               # 11 optimized GIF walkthroughs + hero GIF
│       ├── screenshots/        # Clean, full-viewport PNGs (<500 KB)
│       └── video/              # 1080p MP4 walkthrough, narration.md, captions.srt
├── public/
│   ├── demo/                   # Baseline demonstration drainage imagery
│   └── LogoWithText.png        # Official SubAI brand logo
├── scripts/
│   ├── demo/                   # Master demo recording pipeline
│   │   ├── config.js           # Viewport & browser configuration
│   │   ├── capture_flow.js     # Playwright real browser automation
│   │   ├── build_gifs.py       # Palette-optimized GIF generator
│   │   ├── generate_voiceover.py # Windows TTS speech synthesizer
│   │   ├── assemble_video.py   # 1080p MP4 compositor & audio muxer
│   │   └── run_all.js          # Single-command runner
│   └── seed_demo_data.js       # Firestore demonstration dataset seeder
├── src/
│   ├── app/
│   │   ├── actions/            # Next.js Server Actions (operations.ts, auth.ts)
│   │   ├── admin/              # RBAC security & audit log portal
│   │   ├── api/analyze/        # Gemini Vision multimodal analysis endpoint
│   │   ├── dashboard/          # Operations & reconciled mass balance ledger
│   │   ├── map/                # Interactive Leaflet GIS drainage map
│   │   ├── rain-bank/          # Stormwater harvesting simulation model
│   │   ├── report/             # Citizen photo intake & AI classification (Mobile)
│   │   ├── review/             # Reviewer triage queue, priority matrix & handovers
│   │   ├── tasks/              # Collector task board & batch scale weighing (Mobile)
│   │   ├── layout.tsx          # Root layout with brand tokens
│   │   └── page.tsx            # Landing stage with AuthCard
│   ├── components/
│   │   ├── auth/AuthCard.tsx   # Fast demo account switcher & auth forms
│   │   ├── layout/Navbar.tsx   # Responsive navigation bar
│   │   └── map/CampusMap.tsx   # Leaflet map component with clustering
│   └── lib/
│       ├── firebase/           # Firestore schema, queries, mass balance math
│       ├── cdo-geocode.ts      # OpenStreetMap reverse geocoding for CDO
│       ├── gemini.ts           # Gemini 3.6 Flash multimodal vision integration
│       └── image-compress.ts   # Client-side canvas compression (<300 KB)
├── .env.local                  # Environment credentials (gitignored)
└── package.json                # Project dependencies and demo scripts
```

---

## 🔁 Re-recording the Demo

The entire demo package—screenshots, GIFs, narration, and the 1080p walkthrough video—can be regenerated with a single command:

```bash
npm run demo:record
```
*(Or directly: `node scripts/demo/run_all.js`)*

This automated command will:
1. Reset and re-seed the demonstration database (`scripts/seed_demo_data.js`).
2. Drive the real browser via Playwright across Desktop (1440×900) and Mobile (390×844) viewports.
3. Generate all palette-optimized scene GIFs and the hero loop GIF under 5 MB (`scripts/demo/build_gifs.py`).
4. Synthesize the voiceover audio track from `narration.md` (`scripts/demo/generate_voiceover.py`).
5. Assemble the final 1080p 30fps MP4 video (`scripts/demo/assemble_video.py`).

---

## ⚠️ Roadmap & Limitations

- **Rain Bank is an Estimated Engineering Model:** The rainwater harvesting yield equation ($A \times R \times 0.85$) is a mathematical model for rainwater diversion, not live ultrasonic tank telemetry.
- **AI Triage is Human-in-the-Loop:** Google Gemini Vision provides fast, accurate initial tags and severity scores, but city sanitation personnel retain final discretion to edit or reject tags.
- **Field Scales vs Remote Ditches:** Hanging digital scales are standard for municipal squads; for remote ditches where scales cannot be transported, SubAI enforces the honest unmeasured toggle so no false numbers enter city records.

---

## 📜 Credits and License

- **Team:** USTP Team PewPew • University of Science and Technology of Southern Philippines (USTP CDO)
- **Pilot Location:** Cagayan de Oro City, Northern Mindanao, Philippines
- **License:** MIT License (or Municipal Open Government License)
