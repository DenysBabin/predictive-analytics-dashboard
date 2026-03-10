# Telecom Churn Predictor

![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-7-646CFF?style=flat-square&logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3-38B2AC?style=flat-square&logo=tailwind-css&logoColor=white)
![BigML](https://img.shields.io/badge/ML-BigML-FF6B35?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

A client-side web application that predicts customer churn in the telecom industry using a Decision Tree model trained in BigML. The model logic runs entirely in the browser — no backend, no API calls, instant predictions.

**Live demo:** `https://your-domain.com` ← replace with your deployment URL

---

## Project Overview

Customer churn is one of the most expensive problems in the telecom industry — acquiring a new customer costs 5–7× more than retaining an existing one. This project demonstrates a full ML workflow: from raw data analysis to a deployed, interactive prediction tool.

The app takes 5 key customer attributes as input and immediately predicts whether the customer is likely to leave the company (churn) or stay.

---

## Data Analysis Workflow

### 1. Dataset
The analysis was performed on the **Churn in the Telecom Industry** dataset — a well-known benchmark dataset containing 20 attributes per subscriber (call durations, charges, plan types, customer service interactions, etc.) and a binary churn label.

The dataset was cloned into a BigML project and explored using the platform's built-in analytics tools.

### 2. Decision Tree (default settings)
A Decision Tree model was trained on the full 20-feature dataset using BigML's default configuration. This gave a baseline model and — critically — a **feature importance ranking** for all 20 attributes.

### 3. Feature Selection
> Data preparation is 90% of the project.

Based on the importance scores from the initial tree, the top 5 features were identified:

| Rank | Feature                  | Why it matters                                           |
|------|--------------------------|----------------------------------------------------------|
| 1    | `total_day_charge`       | Primary billing signal — very high charges drive churn   |
| 2    | `total_eve_minutes`      | Heavy evening usage correlates with churn patterns       |
| 3    | `customer_service_calls` | 4+ calls signals frustration and unresolved issues       |
| 4    | `international_plan`     | Customers with intl plans show distinct churn behavior   |
| 5    | `total_day_minutes`      | Volume indicator, used in edge-case branches of the tree |

The remaining 15 features were dropped — they added noise and complexity without meaningful predictive gain.

### 4. Final Model
A second Decision Tree was trained using only these 5 features. The model was exported via **BigML's Actionable Model Download** feature as Python code — a clean, readable `predict_churn()` function with pure if-else logic.

### 5. Port to JavaScript
The Python if-else tree was translated 1:1 to JavaScript. Since the model is pure conditional logic (no matrix operations, no numerical libraries), it runs entirely client-side. The translation was validated by running identical test cases through both the Python original and the JS version.

---

## Tech Stack

| Layer      | Technology         | Purpose                                      |
|------------|--------------------|----------------------------------------------|
| Frontend   | React 19           | Component-based UI, state management         |
| Build tool | Vite 7             | Fast dev server, optimized production builds |
| Styling    | Tailwind CSS v3    | Utility-first CSS, no custom stylesheets     |
| ML model   | Vanilla JavaScript | Ported decision tree — zero dependencies     |
| Training   | BigML              | AutoML platform for tree training & export   |

No backend server required. The entire application is a static site.

---

## Key Features

- **Instant predictions** — decision tree runs in O(depth) time, no latency
- **6 Quick Examples** — pre-filled scenarios covering all major branches of the tree (4 churn cases, 2 stay cases), verified against the original Python model
- **Input validation** — clear error messages for invalid or missing values
- **Modal info panels** — "How the Model Works", "Model Info", and "Implementation" available on demand without cluttering the UI
- **Fully responsive** — two-column layout on desktop, stacked on mobile
- **Zero dependencies for inference** — no TensorFlow.js, no ONNX, no API

---

## How to Run Locally

**Prerequisites:** Node.js 18+

```bash
# Clone the repository
git clone https://github.com/your-username/churn-predictor.git
cd churn-predictor/churn-app

# Install dependencies
npm install

# Start development server
npm run dev
# → http://localhost:5173

# Build for production
npm run build
# → output in dist/
```

---

## Deployment (VPS / Static Hosting)

The production build outputs a `dist/` folder with static files. Deploy it anywhere that serves HTML/CSS/JS.

### Option A — Nginx on VPS

```bash
# 1. Build locally
npm run build

# 2. Copy dist/ to your server
scp -r dist/ user@your-server:/var/www/churn-app/

# 3. Nginx config (/etc/nginx/sites-available/churn-app)
server {
    listen 80;
    server_name your-domain.com;
    root /var/www/churn-app;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}

# 4. Enable site and reload
sudo ln -s /etc/nginx/sites-available/churn-app /etc/nginx/sites-enabled/
sudo nginx -s reload
```

### Option B — Netlify Drop (fastest)

1. Run `npm run build`
2. Go to [netlify.com/drop](https://netlify.com/drop)
3. Drag the `dist/` folder onto the page
4. Get a public URL instantly

---

## Project Structure

```
churn-app/
├── src/
│   ├── App.jsx              # Main component — form, examples, modals
│   ├── predictChurn.js      # Decision tree logic (ported from Python/BigML)
│   ├── main.jsx             # React entry point
│   └── index.css            # Tailwind directives
├── public/
├── index.html
├── vite.config.js
├── tailwind.config.js
└── package.json
```

---

## Model Behavior Notes

The model predicts `False` (stay) by default — this reflects the real-world class imbalance in the training data (~85% of customers do not churn). To trigger a `True` (churn) prediction, look for:

- `total_day_charge > $43.43` — enters the high-risk branch
- `total_day_charge > $54.14` — immediate churn prediction
- `customer_service_calls > 3` combined with moderate charges
- `international_plan = Yes` combined with elevated evening usage

---

## Course Context

This project was developed as part of **4IZ569 – Data in the Cloud (LS2026)** at Prague University of Economics and Business (VŠE).

Assignment: Clone the Telecom Churn dataset in BigML, train a decision tree, identify the 5 most important features, train a refined model, export it, and build a web application for churn prediction.

---

*Built with React + Vite + Tailwind CSS. ML pipeline powered by BigML.*
