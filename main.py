"""
Customer Lifecycle Analytics
==============================
Complete pipeline: data → cohort analysis → journey mapping → churn prediction.

Usage:
    python main.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
os.makedirs("outputs", exist_ok=True)

def main():
    print("\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║     📈 CUSTOMER LIFECYCLE ANALYTICS                   ║")
    print("║     Journey · Cohorts · Churn Prediction              ║")
    print("╚════════════════════════════════════════════════════════╝")
    
    # Step 1: Generate data
    data_path = "data/customer_profiles.csv"
    if not os.path.exists(data_path):
        print("\n📦 Generating datasets...\n")
        exec(open("data/generate_data.py").read())
    
    # Step 2: Journey Analysis
    print("\n")
    from src.journey_analysis import run_journey_analysis
    funnel, profiles = run_journey_analysis()
    
    # Step 3: Cohort Analysis
    print("\n")
    from src.cohort_analysis import run_cohort_analysis
    retention, sizes, cohort_insights = run_cohort_analysis()
    
    # Step 4: Churn Prediction
    print("\n")
    from src.churn_prediction import run_churn_prediction
    scored, results = run_churn_prediction()
    
    # Summary
    print("\n\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║  📂 OUTPUT FILES GENERATED                            ║")
    print("╠════════════════════════════════════════════════════════╣")
    print("║                                                        ║")
    print("║  📊 outputs/journey_funnel.png                         ║")
    print("║  📊 outputs/lifecycle_stages.png                       ║")
    print("║  📊 outputs/channel_performance.png                    ║")
    print("║  📊 outputs/cohort_retention.png                       ║")
    print("║  📊 outputs/cohort_curves.png                          ║")
    print("║  📊 outputs/churn_analysis.png                         ║")
    print("║  📋 outputs/churn_predictions.csv                      ║")
    print("║                                                        ║")
    print("╚════════════════════════════════════════════════════════╝")


if __name__ == "__main__":
    main()
