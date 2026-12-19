# `Ticket-418`: Service Configuration Drift & Missing Secret Auditor

## Overview
Before a deployment window, on-call engineers need a reliable way to audit service configuration files across environments (for example, comparing a `staging` baseline against a `production` target). Unreviewed drift, missing keys, unexpected overrides, or blank/unset secrets can cause outages or silent misconfigurations in production.

This practice project challenges you to build a Python utility that compares two configuration snapshots and produces a clear, actionable drift and hygiene report.
         
---

## Audit Requirements
Given a **baseline config** (`staging`), a **target config** (`production`), and a list of **`allowed_drift_keys`**, your auditor should detect:

1. **Missing Keys:** Keys present in `staging` that are missing in `production`.
2. **Extra Keys:** Keys present in `production` that do not exist in `staging` (potential unmanaged overrides).
3. **Drifted Values:** Keys present in both environments whose values differ—**excluding** any key listed in `allowed_drift_keys` (such as environment-specific hosts, replica counts, or log levels).
4. **Unset / Empty Values:** Keys in `production` with empty/unset values (such as `""`, `None`, or whitespace-only strings) when `staging` has a non-empty value.

---

## Sample Input & Expected Output

### `staging_config.json`
```json
{
  "service_name": "payments-api",
  "replicas": 2,
  "log_level": "DEBUG",
  "db_host": "staging-pg.internal",
  "db_pool_size": 10,
  "request_timeout_sec": 30,
  "feature_new_ledger": true,
  "stripe_webhook_secret": "whsec_stg_12345"
}
```

### `production_config.json`
```json
{
  "service_name": "payments-api",
  "replicas": 6,
  "log_level": "INFO",
  "db_host": "prod-pg.internal",
  "db_pool_size": 25,
  "request_timeout_sec": 30,
  "feature_new_ledger": false,
  "stripe_webhook_secret": "",
  "legacy_debug_mode": "true"
}
```

### `allowed_drift_keys`
```json
["replicas", "log_level", "db_host"]
```

### Expected Report
* **Missing in prod:** `[]`
* **Extra in prod:** `["legacy_debug_mode"]`
* **Drifted keys (unexpected):**
  * `db_pool_size`: staging `10` vs. prod `25`
  * `feature_new_ledger`: staging `True` vs. prod `False`
* **Empty/unset in prod:** `["stripe_webhook_secret"]`

---

## Edge Cases & Production Pitfalls
* **Boolean vs. integer comparison:** In Python, `True == 1` and `False == 0` evaluate to `True`. Be careful when comparing booleans and numbers (`isinstance(val, bool)` is worth keeping in mind).
* **Falsy vs. empty values:** Values like `0` or `False` are valid configured settings—do not treat them as missing or empty secrets/strings.
* **Nested configuration blocks:** Real services often nest settings (e.g., `{"auth": {"jwt_ttl": 900}}`). Plan how you want to handle or flatten nested dictionaries.
* **Missing or invalid files:** Handle nonexistent file paths and malformed JSON gracefully with clear error messages.

---

## Stretch / Interview Extensions
* **CI/CD exit codes:** Exit with code `1` when drift or empty values are found so it can gate pipelines, with an optional `--warn-only` flag to exit `0` after reporting.
* **Secret redaction:** Mask values for keys matching sensitive patterns (such as `secret`, `token`, `password`, or `key`, case-insensitive) in output logs.
* **YAML support:** Add support for `.yaml` / `.yml` config files in addition to `.json`.

---

## Suggested Project Structure
```text
devops-418-config-auditor/
├── README.md
├── auditor.py
├── staging_config.json
└── production_config.json
```