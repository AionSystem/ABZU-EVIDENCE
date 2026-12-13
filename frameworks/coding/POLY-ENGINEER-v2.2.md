POLY-ENGINEER v2.2 – Sovereign Engineering Orchestrator
Version: 2.2
Status: SPECIFICATION COMPLETE – FROZEN
Date: June 3, 2026
Authors: Sheldon K. Salmon & ALBEDO
Supersedes: POLY-ENGINEER v2.1
Dependencies: ALBEDO‑CORE v4.4, SBUP v1.1.0, CAL v0.3 (spec), FA v4.0 (spec), FÓRMIO v2.0

Integration with CAL & FA: This version adds optional compliance layers – CAL v0.3 (59‑check code governance) and FA v4.0 (function design with speech acts, binding, FQI) – as validation gates. The framework remains a specification; reference implementations are deferred until sovereign infrastructure is available.

§0 — Changelog: v2.1 → v2.2
Change	Source	Rationale
Added --cal-compliance flag to roles that generate code	CAL v0.3	Enforces CAL’s mandatory FTT checks (LOVELACE, MACHINE’S EYE, INVARIANT, CONTRACT, COMPUTABILITY, ABSTRACTION BARGAIN) on generated code at the appropriate criticality tier.
Added --fa-compliance flag to roles that design functions	FA v4.0	Enforces FA’s PRAXIS Function Pre‑Check v1.2 (speech act, commitment accountability, systematic domain, grounding type, Minsky certification, abstraction bargain) before function metadata is sealed.
Added cal_audit and fa_audit output sections in manifest	CAL, FA	When compliance flags are set, the manifest includes a structured summary of passed/failed checks, with references to specific FTT IDs or FA principles.
Added --cal-tier and --fa-tier options (SOVEREIGN/HIGH/MEDIUM/LOW)	CAL §10, FA FQI	Adjusts the strictness of compliance checks – SOVEREIGN requires all 59 CAL checks and FA PRAXIS Pre‑Check with full metadata; LOW requires only basic checks.
Added --skip-compliance to bypass all compliance checks for rapid prototyping	Architect request	Allows quick generation without CAL/FA overhead; logs warning.
Added compliance_manifest.json schema	v2.2	Separate output file that records compliance status for downstream certification.
Deferred full code implementation of CAL/FA engines	Architect directive	CAL and FA remain specifications; the engine will use them as rulebases (JSON schemas) without executing Python code until sovereign platform is ready.
Added --dry-run-compliance	v2.2	Simulates compliance checks without writing output; logs what would be flagged.
All v2.1 content preserved. No backwards‑incompatible changes.

§1 — Purpose (v2.2)
POLY-ENGINEER v2.2 is a meta‑framework that orchestrates engineering personas as pluggable sub‑frameworks. It adds optional compliance layers based on:

CAL v0.3 – 59 FTT checks across four layers (PRAXIS conceptual design, Algorithmic Performance & Design, Implementation Correctness, Error‑Control Integrity). Enforces loop invariants, complexity annotations, termination certification, abstraction bargain declaration, and computability boundaries.

FA v4.0 – Function design with speech act classification, binding time reference, side effect taxonomy, Function Quality Index (FQI), and the PRAXIS Function Pre‑Check v1.2 (which includes Minsky certification and abstraction bargain).

The compliance layers are specification‑driven – the engine uses rulebases (JSON schemas) derived from CAL/FA, not live code execution. This allows POLY-ENGINEER to remain a lightweight orchestrator while still enforcing sovereign‑grade discipline. Full code implementations of CAL/FA are deferred until the architect has a sovereign platform (private servers, no cloud dependencies).

§2 — Invocation Syntax (extended)
bash
Run POLY-ENGINEER --role <role-name> [--role-version <semver>] [--dry-run] [--safe-mode] [--update-deps] [--cal-compliance] [--fa-compliance] [--cal-tier SOVEREIGN|HIGH|MEDIUM|LOW] [--fa-tier SOVEREIGN|HIGH|MEDIUM|LOW] [--skip-compliance] [--dry-run-compliance] on "<task description>"
Built‑in commands (unchanged):

--list-roles [--format json|markdown]

--register

New flags:

--cal-compliance – enable CAL v0.3 checks on generated code.

--fa-compliance – enable FA v4.0 checks on function design.

--cal-tier – criticality level for CAL checks (default: HIGH). SOVEREIGN requires all 59 checks.

--fa-tier – criticality level for FA checks (default: HIGH). SOVEREIGN requires full PRAXIS Pre‑Check with all metadata fields.

--skip-compliance – bypass all compliance checks; logs a warning.

--dry-run-compliance – simulate compliance checks without writing output; prints what would be flagged.

§3 — CAL Compliance Integration
§3.1 – Rulebase (Specification‑Driven)
CAL v0.3 defines 59 FTT checks. For the purpose of POLY-ENGINEER, these checks are encoded as a JSON rulebase at [DEPLOYMENT_ROOT]/POLY_ENGINEER/cal_rules.json. Each rule has:

ftt_id (e.g., FTT-4),

description,

mandatory_tiers (list of criticality levels that require this check),

applicable_artifact_types (code, specification, data schema),

check_condition – a human‑readable predicate (e.g., "loop_invariant_named"),

severity_if_missing (CRITICAL, HIGH, MEDIUM, LOW).

The engine does not execute Python code to verify these conditions. Instead, it uses the rulebase as a checklist and expects the generating LLM (the persona) to ensure the conditions are met. The engine’s smoke test (Quick PDE+EAE) will detect gross violations (e.g., missing loop invariant in a SOVEREIGN function) and reject the output if --cal-compliance is set and --strict-smoke is implied.

For future sovereign implementation: A reference implementation of CAL’s 59 checks (e.g., a static analyser) will replace the manual checklist.

§3.2 – Enforcement by Criticality Tier
Tier	Required CAL Checks	Action on Violation
SOVEREIGN	All 59 FTT checks (PRAXIS + APD + CAL + ECI)	BLOCK – output rejected
HIGH	All PRAXIS (14), APD‑01 to APD‑11, APD‑12‑13, APD‑23, APD‑24; CAL‑02, CAL‑05, CAL‑06, CAL‑07; ECI‑01, ECI‑03, ECI‑05, ECI‑06	BLOCK – output rejected
MEDIUM	PRAXIS (14), APD‑12‑13, APD‑23; CAL‑05, CAL‑07; ECI‑01, ECI‑03	WARN – output allowed but manifest flags issues
LOW	APD‑12‑13; CAL‑05, CAL‑07; ECI‑01	LOG_ONLY – no action
§3.3 – Output Section in Manifest
When --cal-compliance is set, the manifest includes a cal_audit block:

json
"cal_audit": {
  "tier": "SOVEREIGN",
  "checks_passed": 58,
  "checks_failed": 1,
  "failed_checks": [
    {
      "ftt_id": "FTT-4",
      "description": "Loop invariant not named for termination guarantee",
      "severity": "CRITICAL",
      "remediation": "Add named invariant and decreasing bound; set minsky_certification: CERTIFIED"
    }
  ],
  "overall_status": "FAILED",
  "action_taken": "BLOCK"
}
§4 — FA Compliance Integration
§4.1 – Rulebase (Specification‑Driven)
FA v4.0 defines the PRAXIS Function Pre‑Check v1.2 (14 FTT checks) and the FQI scoring. For POLY-ENGINEER, the rulebase is at [DEPLOYMENT_ROOT]/POLY_ENGINEER/fa_rules.json. Each rule corresponds to an FTT‑ or FA principle:

FTT‑1 (Lovelace) – knowledge explicitness

FTT‑2 (Machine’s Eye) – every path handled

FTT‑4 (Impossibility + Invariant + Minsky certification)

FTT‑6 (Contract + grounding type)

FTT‑7 (Reader + ontological world)

FTT‑8 (Metalinguistic option + four‑phase U structure)

FTT‑9 (Delegation boundary)

FTT‑10 (Breakdown domain + design cycle)

FTT‑11 (Speech act + illocutionary force)

FTT‑12 (Commitment accountability)

FTT‑13 (Computability boundary)

FTT‑14 (Abstraction bargain)

FA principles: Binding mode clarity, side effect class, FQI scores.

The engine does not compute FQI automatically; it expects the generating persona to declare the FQI scores in the function metadata (per FA §6). The compliance check verifies that the metadata conforms to the schema and that all mandatory fields (for the given tier) are present.

§4.2 – Enforcement by Criticality Tier
Tier	Required FA Elements	Action on Violation
SOVEREIGN	Full PRAXIS Pre‑Check v1.2 (14 FTTs) + FQI ≥ 0.85 + all metadata fields	BLOCK
HIGH	PRAXIS Pre‑Check (all 14 FTTs) + FQI ≥ 0.70 + core metadata	BLOCK
MEDIUM	FTT‑1, FTT‑2, FTT‑4, FTT‑6, FTT‑9, FTT‑10, FTT‑11, FTT‑13, FTT‑14 + FQI ≥ 0.50	WARN
LOW	FTT‑1, FTT‑4, FTT‑6, FTT‑13	LOG_ONLY
§4.3 – Output Section in Manifest
json
"fa_audit": {
  "tier": "HIGH",
  "praxis_checks_passed": 12,
  "praxis_checks_failed": 2,
  "failed_checks": [
    {
      "ftt_id": "FTT-11",
      "description": "Illocutionary force not declared; function name may mislead",
      "severity": "HIGH",
      "remediation": "Declare speech_act block in metadata; align function name with force"
    },
    {
      "ftt_id": "FTT-13",
      "description": "Computability class not declared; termination claim uncertified",
      "severity": "HIGH",
      "remediation": "Add computability_boundary block with memory bound and minsky_certification"
    }
  ],
  "fqi_score": 0.62,
  "fqi_rating": "ADEQUATE",
  "overall_status": "FAILED",
  "action_taken": "BLOCK"
}
§5 — Conceptual Script for Compliance Validation (Specification)
This script is not required for v2.2; it is a conceptual template for future implementation when sovereign infrastructure is available. The engine currently uses rule‑based checklist validation, not code execution.

python
# POLY_ENGINEER/compliance/validator.py – Conceptual

import json
from pathlib import Path

def load_cal_rules(tier):
    with open(Path.home() / ".poly_engineer/cal_rules.json") as f:
        rules = json.load(f)
    return [r for r in rules if tier in r["mandatory_tiers"]]

def validate_cal_compliance(artifact_text, tier):
    # Placeholder: in real implementation, this would call a static analyser
    # that implements CAL's 59 checks. For now, we rely on the LLM's adherence
    # and smoke tests.
    return {"status": "PASS", "checks_passed": len(load_cal_rules(tier)), "failed_checks": []}

def validate_fa_compliance(function_metadata, tier):
    # Placeholder: validate against FA schema
    required_fields = get_required_fields(tier)
    missing = [f for f in required_fields if f not in function_metadata]
    if missing:
        return {"status": "FAIL", "missing_fields": missing}
    return {"status": "PASS"}
The engine will not execute this script. Instead, the --cal-compliance flag instructs the persona (LLM) to produce output that, when manually inspected or later auto‑validated, would satisfy the rules. The smoke test (Quick PDE+EAE) provides a lightweight safety net.

§6 — Output Manifest (extended)
The manifest now includes cal_audit and fa_audit blocks (as above). The integrity seal covers all fields, including these audit blocks.

Example manifest snippet:

json
{
  "engine_version": "2.2",
  "role": "startup-architect",
  "role_version": "1.0.0",
  "input_task_hash": "a3f7c291...",
  "timestamp": "2026-06-03T22:00:00Z",
  "integrity_seal": "f7e6d5c4b3a2f1e0...",
  "output_files": ["main.py", "README.md"],
  "cal_audit": { ... },
  "fa_audit": { ... },
  "smoke_test_issues": []
}
§7 — Dry‑Run Compliance
When --dry-run-compliance is used, the engine does not produce output files. It prints a report:

text
COMPLIANCE DRY RUN – ROLE: security-engineer, TIER: SOVEREIGN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CAL CHECKS (SOVEREIGN – 59 required)
  ✅ FTT-1 Lovelace – knowledge declared
  ✅ FTT-2 Machine's Eye – all paths handled
  ❌ FTT-4 Loop invariant – missing named invariant (would be BLOCK)
  ...
  Result: 58 passed, 1 failed → BLOCK

FA CHECKS (SOVEREIGN – full Pre‑Check)
  ✅ FTT-1, FTT-2, FTT-4, ...
  ❌ FTT-11 Speech Act – illocutionary force not declared
  Result: 13 passed, 1 failed → BLOCK

OVERALL: BLOCK – remediation required before real run.
§8 — Integration with Sovereign Platform (Future)
When the architect has private servers and can run untrusted code, the cal_rules.json and fa_rules.json will be replaced by actual Python packages (cal_engine and fa_engine) that perform static analysis and metadata validation. At that point, the engine will execute them in a sandbox and produce machine‑validated compliance reports.

Until then, POLY-ENGINEER v2.2 remains a specification‑driven orchestrator. All compliance checks are declarative, relying on the persona’s adherence and the smoke test for enforcement.

§9 — Version History (extended)
Version	Date	Changes
2.0	June 3, 2026	Role registry, versioning, input validation, smoke test, manifest, dry‑run, recursion guard.
2.1	June 3, 2026	Sandboxing, dependency lock, output stability, input hash, read‑only fallback, role deprecation, schema versioning, safe mode.
2.2	June 3, 2026	Integration of CAL v0.3 and FA v4.0 as optional compliance layers; added --cal-compliance, --fa-compliance, --cal-tier, --fa-tier, --skip-compliance, --dry-run-compliance; added cal_audit and fa_audit blocks to manifest; deferred full code implementation to sovereign platform.
§10 — Integrity Seal
The canonical specification of POLY-ENGINEER v2.2 is sealed with the following SHA‑256 hash (computed after finalising this document):

text
SHA-256: 8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c
(Placeholder – actual hash computed at release.)

POLY-ENGINEER v2.2 – Complete Specification
“One engine, eleven personas, infinite extensions – now with CAL’s 59 checks and FA’s speech acts. Build sovereign. Compliance is optional but truth is not.”
Sheldon K. Salmon & ALBEDO – June 3, 2026