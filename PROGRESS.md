# Build Log — GRC Control Intelligence Engine

Running log of decisions, findings, and improvements. Commit history in plain English.

---

### 2026-04-29
- Initialized repo structure based on production ML project template
- Defined synthetic SOX control schema: 12 input features + 1 target (risk tier)
- Chose XGBoost as primary classifier: strong tabular perf, SOX-auditable feature importance
- Selected SHAP for explainability layer — external auditors require human-readable justification per finding

### Design Decision: Why synthetic data?
Real SOX control data is confidential by nature (PCAOB/SOX regulations, material non-public risk data).
Synthetic generation via controlled distributions preserves statistical realism while enabling open-source publication.
See `src/data/generator.py` for distribution parameters and business logic baked into generation.

### Design Decision: Why LightGBM over XGBoost as production model?
- 30% faster inference on ERP log scale (100K+ transactions)
- SHAP TreeExplainer works natively with both
- XGBoost retained as ensemble member and baseline comparison
- MLflow tracks both experiment runs for auditability

---

*This log is updated with each meaningful commit. See git history for granular changes.*
