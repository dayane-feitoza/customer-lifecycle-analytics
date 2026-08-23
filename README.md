# 📈 Customer Lifecycle Analytics

**Map, measure, and predict the entire customer journey — from first click to loyal advocate (or churn).**

> Understand not just *who* your customers are, but *how* they evolve. Track retention by cohort, identify funnel bottlenecks, and predict churn before it happens.

---

## 🎯 What This Does

| Module | What it does | Business impact |
|--------|-------------|-----------------|
| **Journey Funnel** | Maps conversion rates from lead → onboarding → purchase → growth | Find exactly where you're losing customers |
| **Cohort Analysis** | Tracks retention month-over-month by signup cohort | See if retention is improving or declining over time |
| **Churn Prediction** | ML model that predicts which customers will leave | Save revenue by intervening before they go |
| **Channel Analysis** | Compares acquisition channels by conversion & CLV | Know where to invest your marketing budget |

---

## 📊 Sample Output

### Customer Journey Funnel
![Journey Funnel](outputs/journey_funnel.png)

### Cohort Retention Heatmap
![Cohort Retention](outputs/cohort_retention.png)

### Retention Curves by Cohort
![Cohort Curves](outputs/cohort_curves.png)

### Lifecycle Stage Distribution & CLV
![Lifecycle Stages](outputs/lifecycle_stages.png)

### Channel Performance
![Channel Performance](outputs/channel_performance.png)

### Churn Prediction — Multi-Panel Analysis
![Churn Analysis](outputs/churn_analysis.png)

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/dayane-feitoza/customer-lifecycle-analytics.git
cd customer-lifecycle-analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline
python main.py
```

---

## 📂 Project Structure

```
customer-lifecycle-analytics/
├── main.py                          # Run the full pipeline
├── requirements.txt                 # Dependencies
├── data/
│   ├── generate_data.py             # Generates realistic journey data
│   ├── customer_events.csv          # 3,000+ lifecycle events
│   └── customer_profiles.csv        # 600 customer profiles
├── src/
│   ├── journey_analysis.py          # Funnel & lifecycle mapping
│   ├── cohort_analysis.py           # Cohort retention analysis
│   └── churn_prediction.py          # ML churn prediction
├── outputs/
│   ├── journey_funnel.png           # Conversion funnel
│   ├── lifecycle_stages.png         # Stage distribution + CLV
│   ├── channel_performance.png      # Channel comparison
│   ├── cohort_retention.png         # Retention heatmap
│   ├── cohort_curves.png            # Retention curves
│   ├── churn_analysis.png           # 4-panel churn analysis
│   └── churn_predictions.csv        # Scored customers with risk level
└── README.md
```

---

## 🔍 How It Works

### Customer Journey Funnel (AARRR Framework)

Tracks customers through the pirate metrics framework:

| Stage | Metric | What we measure |
|-------|--------|-----------------|
| **Acquisition** | Lead count | Total visitors who became leads |
| **Activation** | Onboarding rate | % who completed onboarding |
| **Revenue** | Conversion rate | % who made a purchase |
| **Retention** | Active rate | % still active after conversion |
| **Referral** | Growth rate | % who entered growth stage |

### Cohort Retention

Groups customers by signup month and tracks how many remain active over time. The retention heatmap reveals:
- **Month 1 drop-off**: The critical first-month retention cliff
- **Stabilization point**: When retention flattens (your loyal base)
- **Cohort comparison**: Are newer cohorts retaining better than older ones?

### Churn Prediction (Machine Learning)

A Gradient Boosting model trained on behavioral signals:
- **Total Events**: Engagement volume (strongest predictor)
- **Days Since Signup**: Customer tenure
- **Features Used**: Product adoption depth
- **Support Tickets**: Satisfaction signals
- **NPS Score**: Sentiment indicator

Outputs a **churn risk score** per customer:
**🟢 Low → 🟡 Medium → 🟠 High → 🔴 Critical**

Model performance: **97.6% AUC** with 92% accuracy.

---

## 🛠️ Using Your Own Data

### customer_events.csv

| Column | Type | Description |
|--------|------|-------------|
| `customer_id` | string | Unique identifier |
| `event_type` | string | signup, first_purchase, churned, etc. |
| `event_date` | datetime | When the event happened |
| `lifecycle_stage` | string | Stage at time of event |
| `channel` | string | Acquisition channel |

### customer_profiles.csv

| Column | Type | Description |
|--------|------|-------------|
| `customer_id` | string | Unique identifier |
| `signup_date` | date | When they signed up |
| `current_plan` | string | Current plan tier |
| `lifecycle_stage` | string | Current stage |
| `onboarded` | bool | Completed onboarding? |
| `made_purchase` | bool | Made a purchase? |
| `support_tickets` | int | Support ticket count |
| `features_used` | int | Feature adoption count |
| `clv_estimate` | float | Estimated lifetime value |

---

## 🔗 Related Projects

- [Customer Intelligence Suite](https://github.com/dayane-feitoza/customer-intelligence-suite) — RFM segmentation & lead scoring with ML

---

## 📈 Next Steps & Roadmap

- [ ] Interactive Streamlit dashboard
- [ ] Survival analysis (time-to-churn)
- [ ] Predictive CLV modeling
- [ ] Automated retention playbooks
- [ ] A/B test impact on retention

---

## 🧰 Tech Stack

- **Python 3.10+**
- **Pandas** — data manipulation
- **Scikit-learn** — machine learning
- **Matplotlib & Seaborn** — visualizations
- **NumPy** — numerical computing

---

## 👤 Author

**Dayane Feitoza** — [GitHub](https://github.com/dayane-feitoza)

Data-driven strategist focused on customer intelligence, lifecycle analytics, and growth through data science.

---

## 📄 License

MIT License — feel free to use, modify, and share.
