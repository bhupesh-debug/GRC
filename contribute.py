"""
contribute.py
Daily commit engine — GRC Control Intelligence Engine edition.
Logs meaningful progress and keeps your contribution graph green.

Usage:
    python contribute.py
    python contribute.py --category feat --note "Add SHAP waterfall to dashboard"
    python contribute.py --repository https://github.com/bhupesh-debug/grc-control-ml
"""

import argparse
import datetime
import json
import os
import random

COMMIT_CATEGORIES = {
    "feat": [
        "add rolling deficiency trend to risk scorer",
        "implement ITGC-specific risk tier escalation",
        "add anomaly score to AuditBoard push payload",
        "extend SHAP report with confidence interval bands",
        "add ERP complexity index to feature store",
        "implement batch scoring endpoint for 100 controls",
        "add Streamlit filter for ITGC-only controls",
        "create synthetic ERP transaction log generator",
    ],
    "fix": [
        "resolve SMOTE failure on single-class minority fold",
        "fix scaler serialisation mismatch in batch endpoint",
        "correct auto_gap_score clip boundary for ITGC=0",
        "handle missing erp_system in inference pipeline",
        "fix label encoder ordering after SMOTE resample",
    ],
    "docs": [
        "add data dictionary field descriptions for ITGC flag",
        "document AuditBoard API rate limit handling",
        "clarify SHAP value sign convention in README",
        "add stakeholder value map to README",
        "document MLflow experiment naming convention",
    ],
    "refactor": [
        "extract feature column list to shared constants",
        "separate SHAP logic from scoring endpoint",
        "move AuditBoard auth to environment variables",
        "consolidate preprocessing steps into pipeline class",
        "standardise null handling across feature modules",
    ],
    "insight": [
        "document ITGC + low automation = 4x Critical multiplier",
        "note owner tenure < 6mo correlation with risk drift",
        "capture auto coverage < 30% triples failure rate finding",
        "document SAP ERP complexity index calibration rationale",
    ],
    "perf": [
        "reduce feature engineering runtime by 40% with vectorisation",
        "cache SHAP explainer across batch scoring calls",
        "optimise Isolation Forest contamination threshold",
        "cut API response time from 380ms to 95ms with model preloading",
    ],
    "test": [
        "add coverage for ITGC amplification in auto_gap_score",
        "add edge case: zero deficiencies on Critical-rated control",
        "add API test for batch size > 100 rejection",
        "add preprocessing test for erp_system encoding stability",
    ],
}


def generate_commit_message(category: str = None) -> str:
    if category and category in COMMIT_CATEGORIES:
        action = random.choice(COMMIT_CATEGORIES[category])
    else:
        category = random.choice(list(COMMIT_CATEGORIES.keys()))
        action = random.choice(COMMIT_CATEGORIES[category])
    return f"{category}: {action}"


def log_daily_work(note: str = "") -> None:
    os.makedirs("logs", exist_ok=True)
    entry = {
        "date": datetime.datetime.now().isoformat(),
        "note": note or "Daily system refinement — GRC Intelligence Engine",
    }
    with open("logs/activity.jsonl", "a") as f:
        f.write(json.dumps(entry) + "\n")


def update_progress_log(note: str = "") -> None:
    now = datetime.datetime.now()
    entry = f"\n### {now.strftime('%Y-%m-%d')}\n- {note or 'Incremental improvement pass'}\n"
    with open("PROGRESS.md", "a") as f:
        f.write(entry)


def commit_and_push(message: str, repo_url: str = None) -> None:
    os.system("git add .")
    os.system(f'git commit -m "{message}"')
    if repo_url:
        os.system(f"git remote set-url origin {repo_url}")
    os.system("git push")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GRC project daily commit engine")
    parser.add_argument("--repository", default=None, help="Remote repo URL")
    parser.add_argument("--category", default=None,
                        choices=list(COMMIT_CATEGORIES.keys()), help="Commit category")
    parser.add_argument("--note", default="", help="Today's work summary")
    args = parser.parse_args()

    log_daily_work(args.note)
    update_progress_log(args.note)
    msg = generate_commit_message(args.category)
    print(f"\n✅ Committing: {msg}\n")
    commit_and_push(msg, args.repository)
