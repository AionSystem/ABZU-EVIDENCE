RAMANUJAN-MCCULLOCH FRAMEWORK (RMF) v0.6
A Constitutional Framework for Adaptive Mathematical Discovery by Enumeration,
Convergence Monitoring, Factorial Reduction, PSLQ Reconstruction, Abstract Enumerator
Contracts, Pluggable Coefficient Domains, MasseySeries Encoding, and McCulloch-Pitts
Neural Logic

Architects: Sheldon K. Salmon & ALBEDO
Date: May 21, 2026
Supersedes: RMF v0.5 (May 21, 2026)
Status: M-NASCENT — PDE v0.5 + SAR v0.2 full scan applied (29 findings addressed)
Dependencies: PDE v0.5, EAE v0.3, FSVE v4.0, STP v2.0 (FROZEN-2.0 required), CAL v0.3, SymPy (optional)
Governed by: SBUP v1.1.0

---

TABLE OF CONTENTS

§1  — Purpose
§2  — Foundational Principles (P1–P16)
§3  — Architecture Overview
§4  — Enumeration Layer
    §4.1  Fixed-Depth Enumerator
    §4.2  Adaptive-Depth Enumerator
    §4.3  Efficient Enumerator
    §4.4  FR-PSLQ Enumerator
    §4.5  MasseySeries Domain Type [NEW v0.6]
    §4.6  Two-Phase Enumeration Protocol
    §4.7  Resource Management & Progress Reporting
    §4.8  Caching Layer [renumbered from v0.5 §4.5]
§5  — McCulloch-Pitts Neural Logic Layer
    §5.1  Neural Propositional Logic
    §5.2  Temporal Propositional Expressions (TPE)
    §5.3  Nets Without Circles (Order Zero)
    §5.4  Nets With Circles (Cyclic Nets)
    §5.5  Equivalence Theorems
    §5.6  Realizability of TPE by Nets
    §5.7  Computability and Turing Completeness
    §5.8  Polynomial Symmetry Detection [NEW v0.6]
§6  — Fused Enumeration via Neural Representation
    §6.1  Mapping Coefficients to Neurons
    §6.2  Threshold Logic as Coefficient Filter
    §6.3  Inhibition as Rejection Mechanism
    §6.4  Cyclic Nets for Recursive Enumeration
§7  — Verification Layer
    §7.1  Numeric Re-evaluation at Higher Precision
    §7.2  Symbolic Verification (Stub)
    §7.3  Known-Identity Database
        §7.3.1  Known-Identity Catalog (KIC) [NEW v0.6]
    §7.4  Over-Enumeration Falsification
    §7.5  PSLQ Integer Relation Reconstruction
    §7.6  Anomalous Target Protocol (ATP) [NEW v0.6]
    §7.7  Survivor Certification Expiration [NEW v0.6]
    §7.8  External Proof Receipt Protocol [NEW v0.6]
§8  — Constitutional Layer
    §8.1  Conjecture Registry (Append-Only Log)
    §8.2  Conjecture Map
    §8.3  Failure Mode Taxonomy
    §8.4  STP Sealing & Operator Identity
    §8.5  FSVE ScoreTensor Integration
    §8.6  Priority Claim Protocol [NEW v0.6]
§9  — Integration with AION Stack
    §9.1  PDE v0.5
    §9.2  EAE v0.3
    §9.3  FSVE v4.0
    §9.4  STP v2.0
    §9.5  CAL v0.3
    §9.6  House Constitution and Law Enforcement
    §9.7  SBUP Build Protocol
§10 — Self-Application Roadmap
    §10.1  v0.6 Self-Application Acceptance Criteria [NEW v0.6]
§11 — NBP Entries (NBP-RMF-01 through NBP-RMF-21)
§12 — FORGE Certification Record
§13 — Version History
§14 — Declared Limitations (14.1–14.13)
§15 — Appendices A, B, C, D
§16 — Integrity Seal

---

§1 — PURPOSE

The Ramanujan-McCulloch Framework (RMF) is a constitutional instrument for systematic
mathematical discovery. It transforms brute-force enumeration algorithms (continued
fractions, series, etc.) into auditable, verifiable, and constitutionally governed
processes.

RMF v0.5 introduced the McCulloch-Pitts Neural Logic Layer, which reinterprets the
entire enumeration and verification pipeline as a propositional neural net. Every
continued fraction coefficient combination becomes a neuron; every convergence test
becomes a logical gate; every rejection becomes inhibition; every discovered identity
becomes a temporal propositional expression (TPE). The framework provides two parallel
paths:

  Standard enumeration (fixed-depth, adaptive-depth, efficient, FR-PSLQ) as defined
  in this specification.

  Neural representation — any enumeration job can be mapped to a McCulloch-Pitts net
  with thresholds, inhibitory synapses, and circles. The net's behaviour is solved via
  propositional logic, and the solution (the set of firing neurons) corresponds exactly
  to the set of conjectures that survive.

The framework proves (following McCulloch-Pitts Theorem VIII) that every TPE is
realizable by a net, and conversely every net's behaviour can be described by TPE.
Therefore the neural representation is structurally equivalent to the enumeration
algorithms — but it adds a new level of abstraction and a direct link to the biological
and logical foundations of computation.

RMF v0.6 adds: MasseySeries domain encoding (compact LFSR representation of
infinite coefficient sequences); a Known-Identity Catalog (KIC) of 30 verified
identities as seed population; Survivor Certification Expiration; Anomalous Target
Protocol; External Proof Receipt Protocol; Priority Claim Protocol; hash collision
detection; ERQS run quality scoring; Polynomial Symmetry Detection; and FORGE gate
enforcement. 29 PDE v0.5 + SAR v0.2 findings addressed.

---

§2 — FOUNDATIONAL PRINCIPLES

Principle                          Statement
─────────────────────────────────────────────────────────────────────────────────
P1  – Exhaustion with Bounds       Every enumeration declares its search space
                                   (coefficient ranges, polynomial degrees,
                                   precision). The coverage gap is reported
                                   explicitly.

P2  – Negative Results Are         Conjectures that are ruled out are not
      First-Class                  discarded — they become part of the
                                   falsification record.

P3  – No Certainty Without         Every candidate identity carries a
      Provenance                   cryptographic seal: code version, parameters,
                                   timestamp, operator signature.

P4  – Adaptive Convergence         Convergence must be monitored, not assumed.
      Monitoring                   Enumerators must detect oscillation,
                                   divergence, and degenerate cases, logging
                                   each failure mode.

P5  – Two-Phase Falsification      All candidates first pass a coarse sweep
                                   (low precision, high speed). Promising
                                   candidates are refined at high precision.
                                   False positives that survive the coarse sweep
                                   are later ruled out in refinement.

P6  – Caching Is Mandatory for     Repeated series computations must be cached.
      Large Spaces                 The framework provides a CachedSeries
                                   abstraction (§4.8).

P7  – Factorial Reduction Is a     The FR test indicates likelihood of
      Heuristic, Not a Proof       closed-form existence, but does not guarantee
                                   it. Candidates that pass FR must still undergo
                                   full numeric verification and PSLQ
                                   reconstruction.

P8  – PSLQ Requires Careful        The PSLQ algorithm's tolerance must be
      Tolerance                    derived from the numeric precision achieved;
                                   otherwise, false positive relations may
                                   appear.

P9  – Abstract Enumerator          All enumeration engines must implement the
      Contract                     same lifecycle methods, enabling drop-in
                                   replacement.

P10 – Domains Are Orthogonal       A coefficient domain defines the continued
      to Enumerators               fraction shape; enumerators consume domains
                                   without modification.

P11 – Neural Propositional         Every enumeration job can be represented as a
      Equivalence                  McCulloch-Pitts net. The net's activity (which
                                   neurons fire) is isomorphic to the set of
                                   coefficient pairs that survive Phase 1. The
                                   net's circular paths correspond to recursive
                                   enumeration over indefinite time.

P12 – Inhibition as Rejection      In the neural representation, the rejection of
                                   a candidate (e.g., ZeroInAn, NotConverging)
                                   is modelled as inhibition: an inhibitory
                                   synapse whose firing absolutely prevents the
                                   corresponding neuron from firing.

P13 – Temporal Propositional       Every temporal propositional expression (TPE)
      Expressions Are the          that does not refer to infinitely remote past
      Language of Enumeration      events is realizable by a finite net without
                                   circles. Every net without circles yields a
                                   TPE that describes its behaviour. Thus the
                                   space of enumerable conjectures is exactly the
                                   set of TPE that satisfy the "no future
                                   reference" condition.

P14 – MasseySeries Compactness     A continued fraction whose coefficient
      Is Information [NEW v0.6]    sequences satisfy a linear recurrence (LFSR)
                                   carries more structure than one with arbitrary
                                   coefficients. The shift register and initial
                                   values are a complete specification of the
                                   infinite series from a finite seed. This
                                   compactness is not a convenience — it is a
                                   mathematical signal. RMF treats
                                   MasseySeries-representable CFs as a
                                   first-class domain and preserves the compact
                                   form through all layers.

P15 – Survivors Age [NEW v0.6]     A numerical verification that is valid today
                                   at precision P may be insufficient at
                                   precision P+1. SURVIVOR status is a
                                   provisional certification, not a permanent
                                   one. Every SURVIVOR carries a certification
                                   date and an expiration trigger. The framework
                                   is responsible for flagging aged survivors
                                   before they misrepresent the state of
                                   knowledge.

P16 – The Mathematical Adversary   The primary adversary in mathematical
      Is Precision-Aware           discovery is not malicious — it is the
      [NEW v0.6]                   universe of near-miss numerical coincidences.
                                   At precision N, a non-identity may be
                                   indistinguishable from a genuine identity.
                                   This adversary knows the framework's
                                   thresholds and exploit paths (hash collision,
                                   PSLQ false relation, FR false positive).
                                   Defenses must be designed for a
                                   precision-aware adversary, not an uninformed
                                   one.

---

§3 — ARCHITECTURE OVERVIEW

The framework consists of three main layers, with a parallel neural pathway, and is
extended in v0.6 with MasseySeries encoding and an expanded verification stack.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        RAMANUJAN-MCCULLOCH FRAMEWORK v0.6                              │
├───────────────────────┬───────────────────────┬────────────────────────────────────────┤
│   DOMAIN LAYER        │   ENUMERATION LAYER   │   McCULLOCH-PITTS NEURAL LAYER         │
│                       │                       │                                        │
│ • Zeta3Domain1        │ • Fixed-Depth         │ • Map coefficients to neurons          │
│ • CartesianProduct    │ • Adaptive-Depth      │ • Threshold = sum of excitatory        │
│   PolyDomain          │ • Efficient           │   synapses                             │
│ • MasseySeries        │ • FR-PSLQ             │ • Inhibitory synapses = rejection      │
│   Domain [NEW]        │ • All implement       │   rules                                │
│ • Convergence check   │   AbstractGCF         │ • Temporal Propositional Expressions   │
│ • Degree functions    │   Enumerator          │ • Net with/without circles             │
│ • Iterator generators │                       │ • Equivalence theorems                 │
│                       │                       │ • Realizability of TPE                 │
│                       │                       │ • Polynomial Symmetry Detection [NEW]  │
├───────────────────────┴───────────────────────┴────────────────────────────────────────┤
│                                                                                        │
│                              VERIFICATION LAYER                                        │
│   Numeric re-eval · Symbolic stub · Known-Identity DB + KIC [NEW] · Over-enum ·       │
│   PSLQ · ATP [NEW] · Survivor Expiry [NEW] · External Proof Receipt [NEW]             │
│                                                                                        │
│                              CONSTITUTIONAL LAYER                                      │
│   Conjecture Registry (JSONL) · STP seals · FSVE scoring (E-ceiling) ·               │
│   Failure mode taxonomy · Priority Claim Protocol [NEW] · FORGE gate [NEW]            │
│                                                                                        │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

Data Flow (standard path):

  1. Architect defines a search space by selecting a domain and an enumerator.

  2. The enumerator uses the domain's iter_polys method to generate coefficient pairs,
     optionally filtered by check_for_convergence.

  3. Phase 1 (coarse sweep) computes approximate values and compares against a hash
     table of target constants (for standard enumerators) or tests for Factorial
     Reduction (for FR-PSLQ). Hash collision detection fires at this stage (§4.6).

  4. Phase 2 (refinement) re-evaluates promising candidates at high precision using
     the adaptive-depth algorithm.

  5. Verification Layer applies numeric re-evaluation, ATP classification (§7.6),
     over-enumeration (including MasseySeries protocols), and (for FR-PSLQ) PSLQ
     reconstruction.

  6. Constitutional Layer seals every candidate (survivor or rejected) with an STP
     seal, logs it in the JSONL Conjecture Registry, and produces a Conjecture Map
     with ERQS score.

  Neural path: The same steps can be represented as a McCulloch-Pitts net. The
  operator may request a neural graph output (--neural-representation). The net's
  behaviour (which neurons fire) is logically equivalent to the standard enumeration.

---

§4 — ENUMERATION LAYER

§4.1 — FIXED-DEPTH ENUMERATOR

This enumerator computes continued fraction values to a fixed, user-defined depth
(number of convergent terms). It is optimised for large search spaces where the CF
converges quickly and where RAM is the primary constraint. It uses numpy vectorisation
and splits the search space into chunks to stay within a user-defined RAM limit.

Key parameters:

```yaml
fixed_depth:
  max_terms: 10                    # number of convergent terms to compute
  ram_limit_gb: 0.1                # split into chunks to stay under this
  chunking_strategy: "auto"        # determined by RAM estimate
```

Core algorithm:

  Pre-compute all a_n and b_n series for all coefficient combinations.

  Use numpy broadcasting to compute convergents for all combinations simultaneously.

  Vectorised recurrence:
    next_q = a_i * q + b_i * prev_q
    next_p = a_i * p + b_i * prev_p

  For each combination, compute key = floor(p/q * key_factor).

  Compare key to a hash table of pre-computed target constant keys.

  Return Match objects for all hits.

Constitutional requirements (flags):

  --dry-run      print search space size, RAM estimate, chunk breakdown, no compute.
  --resume       read a previous checkpoint file and continue from the next chunk.
  --coverage     report the fraction of the coefficient space actually enumerated.
  --integrity    generate a cryptographic manifest of all raw candidates before
                 any filtering.
  --max-candidates  stop after N raw candidates.

---

§4.2 — ADAPTIVE-DEPTH ENUMERATOR

This enumerator computes continued fraction values until the value stabilises within a
required precision, or until a non-convergence condition is detected. It is mandatory
for slow-converging or oscillating CFs, and for the refinement phase of all candidates.

Key parameters:

  burst_number (default 7)    — number of terms between convergence checks.
  min_iters (default 7)       — minimum terms before checking convergence.
  max_iters (default 20,000)  — upper bound on terms.

Core algorithm (gcf_calculation_to_precision):

  Compute convergents in bursts of burst_number terms.

  After each burst, compute value = p/q.

  Truncate to result_precision digits.

  If two consecutive truncated values are equal → converged, return key.

  If the distance between successive values does not decrease monotonically →
  raise NotConverging.

  After max_iters, compare the last two values digit-by-digit; return key with
  matched digit count.

Constitutional requirements (flags):

  --adaptive-burst          override default burst_number.
  --adaptive-min-iters      override default min_iters.
  --adaptive-max-iters      override default max_iters.
  --convergence-log         write detailed per-candidate convergence data to a
                            separate log file.

---

§4.3 — EFFICIENT ENUMERATOR

This enumerator uses a direct recurrence without numpy vectorisation. It caches one
dimension's series in RAM and iterates over the other. It is a middle ground between
fixed-depth and adaptive-depth: it computes to a fixed depth (typically 30 terms for
first pass, 1000 terms for refinement) but does so efficiently for large coefficient
spaces.

Key parameters:

  phase1_terms (default 30)               — number of terms in coarse sweep.
  phase1_precision_digits (default 10)    — key length for hash table.
  phase2_terms (default 1000)             — number of terms in refinement.
  phase2_precision_digits (default 100)   — number of digits for high-precision
                                            comparison.

Core algorithm:

  Iterate over the larger coefficient dimension, caching the pre-computed series
  for that dimension.

  For each coefficient combination, compute a_n and b_n arrays of length
  phase1_terms.

  Compute the CF value using the recurrence (without early stopping).

  Compute key = floor(value * 10^phase1_precision_digits).

  Compare to hash table of target constants.

  For matches, compute the CF value again with phase2_terms and high precision,
  then compare to the hash table's high-precision values.

Constitutional requirements (flags): same as fixed-depth, plus --phase1-terms,
--phase2-terms, --phase1-precision, --phase2-precision.

---

§4.4 — FR-PSLQ ENUMERATOR

This enumerator does not compare the CF value to a pre-computed hash table. Instead,
it first filters candidates using the Factorial Reduction (FR) heuristic, then refines
them, and finally uses PSLQ (integer relation algorithm) to reconstruct a closed-form
relation between the value and a set of target constants.

Phase 1 — FR test (check_for_fr):
The FR test measures whether the greatest common divisor (GCD) of the numerator and
denominator of the convergent grows super-exponentially relative to the polynomial
degree of a_n. The heuristic is:

  log(gcd(p, q)) / i + deg(a_n) * (-log(i) + 1)

This value is computed every burst_number (default 200) iterations. If after three
measurements the difference between consecutive values is decreasing and eventually
falls below CONVERGENCE_THRESHOLD (default 0.1), the candidate is classified as
having Factorial Reduction and passes to Phase 2. If the difference increases
(non-monotonic), the candidate is rejected early as NOT_FR.

Phase 2 — High-precision refinement:
Candidates that pass FR are refined using the adaptive-depth enumerator to produce
a high-precision value val with precision matched digits.

Phase 3 — PSLQ reconstruction:
For each refined candidate, the framework runs the PSLQ integer relation algorithm
to find coefficients (a, b, c, d) such that:

  (a + b * const) / (c + d * const) = val

Equivalently:

  a + b*const - c*val - d*const*val = 0

The algorithm uses mpmath.pslq with tolerance derived from the achieved precision
(usually 10^(2 - precision)). If a relation is found, the coefficients are reduced
to lowest terms and stored as a RefinedMatch.

Constitutional requirements (flags):

  --fr-burst                 override default burst_number (default 200).
  --fr-threshold             override convergence threshold (default 0.1).
  --fr-min-iters             override min_iters (default 1).
  --pslq-tolerance-exponent  override exponent in tolerance formula (default 2).
  --pslq-maxcoeff            set maxcoeff for PSLQ (default 1000).
  --pslq-maxsteps            set maxsteps (default 1000).

---

§4.5 — MASSEYSSERIES DOMAIN TYPE [NEW v0.6]

A MasseySeries is a compact representation of an infinite coefficient sequence
satisfying a linear recurrence.

Definition:
  MasseySeries = (shift_reg: List[int], initials: List[int])

Where:
  shift_reg is the coefficient vector of the linear recurrence characteristic
  polynomial. For shift_reg = [c_0, c_1, ..., c_k], the recurrence is:
    c_0 * x_n + c_1 * x_{n-1} + ... + c_k * x_{n-k} = 0
  initials are the starting values x_0, x_1, ..., x_{k-2}.
  (shift_reg length = recurrence order + 1; initials length = recurrence order - 1)

Example — pi1 a_n:
  shift_reg = [1, -2, 1]   → recurrence: x_n - 2*x_{n-1} + x_{n-2} = 0
                               → arithmetic sequence
  initials  = [1, 3]       → x_0=1, x_1=3 → sequence: 1, 3, 5, 7, 9, ...

Expansion algorithm (MasseySeries → List):
```python
def expand_massey(shift_reg, initials, n_terms):
    order = len(shift_reg) - 1
    seq = list(initials)
    while len(seq) < order:
        new_val = -sum(shift_reg[i+1] * seq[-(i+1)]
                       for i in range(min(len(seq), order-1))) // shift_reg[0]
        seq.append(new_val)
    for _ in range(n_terms - len(seq)):
        new_val = -sum(shift_reg[i+1] * seq[-(i+1)]
                       for i in range(1, order + 1)) // shift_reg[0]
        seq.append(new_val)
    return seq[:n_terms]
```

MasseySeries canonical serialization (for hashing):
```
massey_canonical = "shift_reg:" + json.dumps(shift_reg, separators=(',',':')) +
                   ";initials:" + json.dumps(initials, separators=(',',':'))
```
UTF-8 encoded. Used in finding_hash equivalent for KIC entries.

Constitutional requirements for MasseySeries domains:
  1. The shift_reg must be declared in the domain specification.
  2. The initials must be declared and their count must equal len(shift_reg) - 2.
  3. The expansion to n_terms is deterministic given shift_reg and initials.
  4. The registry stores BOTH the compact MasseySeries representation AND the
     expanded list for the first N terms used (N declared in the job spec).
  5. If the compact and expanded representations are inconsistent, the compact form
     governs and the discrepancy is logged as MASSEY_EXPANSION_INCONSISTENCY.

Registry schema addition for MasseySeries domains:
```yaml
candidate:
  a_massey:              # compact representation
    shift_reg: [1, -2, 1]
    initials: [1, 3]
  a_coefficients: [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]  # expanded (first N terms)
  b_massey:
    shift_reg: [1, -3, 3, -1]
    initials: [1, 4, 9]
  b_coefficients: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
  massey_verified: true  # both representations are consistent
```

Over-enumeration for MasseySeries domains (see §7.4 for full protocol):
For LFSR-defined coefficient sequences, "doubling the coefficient range" is not
defined. Three expansion strategies replace it:
  1. DEGREE_EXPANSION — increase the recurrence order by 1, testing all valid
     shift_reg extensions.
  2. INITIAL_PERTURBATION — vary each initial value by ±1 and re-run Phase 1.
  3. FAMILY_EXTENSION — for known families, test adjacent members not yet in KIC.
Strategy is declared in the job spec under massey_over_enum_strategy.
Constitutional requirement: At least one strategy must be applied before a
MasseySeries-sourced identity is promoted to SURVIVOR.

---

§4.6 — TWO-PHASE ENUMERATION PROTOCOL

Every enumeration run consists of two phases, regardless of which enumerator is used
for Phase 1.

Phase        Purpose                  Precision          Algorithm          Output
─────────────────────────────────────────────────────────────────────────────────────
Phase 1      Filter vast search       Low (default:      Fixed-depth /      List of
Coarse       space quickly            fixed-depth 10     efficient /        Match
Sweep                                 digits, efficient  FR test            objects
                                      10 digits, FR-PSLQ
                                      uses FR test)

Phase 2      Verify each Match        High (default:     Adaptive-depth     List of
Refinement   at high precision        100 digits)        only               RefinedMatch
                                                                            objects

For the FR-PSLQ enumerator, Phase 2 also includes PSLQ reconstruction; the output
is a list of RefinedMatch objects containing the PSLQ coefficients.

Phase 2 must never use fixed-depth or efficient enumerators. Only adaptive-depth
is acceptable.

Hash Collision Detection [NEW v0.6] — fires during Phase 1:
After the primary hash lookup (key = floor(p/q * key_factor) matches a target
constant):
  1. Compute a secondary key at 2× the precision of the primary key.
  2. If secondary keys for two candidates are identical → HASH_COLLISION detected.
  3. Collision resolution: promote both candidates to Phase 2. Do not deduplicate
     at Phase 1.
  4. Log collision event in the collision registry (separate from the Conjecture
     Registry):
```yaml
collision_event:
  collision_id: "COL-[UUID]"
  timestamp: [ISO 8601]
  job_hash: [enumeration_job_hash]
  candidate_a: [a_coefficients, b_coefficients]
  candidate_b: [a_coefficients, b_coefficients]
  primary_key: [shared key value]
  secondary_key_a: [secondary key]
  secondary_key_b: [secondary key]
  resolution: PROMOTED_BOTH | DEDUPLICATED
```
  5. If secondary keys also match → DEEP_COLLISION. Both candidates are logged
     and promoted; Phase 2 will resolve.
  6. The collision rate for a job is reported in the Conjecture Map under
     collision_summary.

Algebraic Number Target Guard [NEW v0.6] — fires before Phase 1 begins:
```
TARGET_CATEGORY_CHECK:
For each target constant in the job spec:
  TRANSCENDENTAL_NAMED (π, e, ζ(n), Catalan)             → APPROVED
  TRANSCENDENTAL_UNNAMED (computed value not matching
    known named constants)                                → FLAG: verify
                                                            category before
                                                            proceeding
  ALGEBRAIC (satisfies a polynomial with integer coeff.)  → BLOCKED
    Reason: PSLQ will find trivial relations for all
    candidates; results are meaningless
  RATIONAL                                                → BLOCKED
    Reason: same as algebraic; all CF convergents
    approach a rational via integer relations
  NEGATIVE_OR_SPECIAL (e.g., -1.0)                       → ATP_REQUIRED
                                                            (see §7.6)
```

---

§4.7 — RESOURCE MANAGEMENT & PROGRESS REPORTING

All enumerators must report:

  Total number of coefficient permutations in the search space.
  Number of chunks (if chunking is used).
  Estimated RAM usage (calculated via calculate_RAM_usage).
  Time elapsed and estimated time remaining.
  Number of candidates found so far.

Standard progress output format (example):
```
Passed 10,000 out of 1,000,000 (1.00%). Found so far 42 results.
Time left ~2h 13min of a total of 2h 15min
Currently at an = [1,2,3], bn = [4,5,6]
```

These metrics are recorded in the Enumeration Log (part of the Constitutional
Layer, see §8.1).

---

§4.8 — CACHING LAYER
[Renumbered from §4.5 in v0.5. Content unchanged. Old §4.5 displaced by §4.5
MasseySeries Domain Type (new in v0.6). This section retains all v0.5 content.]

To avoid recomputing series for identical coefficient vectors, the framework
provides a CachedSeries abstraction.

  Terms are computed lazily and stored in an internal list.

  Multiple iterators over the same CachedSeries share computed terms up to the
  maximum requested index.

  When the enumeration layer yields pairs of (an_iter, bn_iter, metadata), it
  reuses CachedSeries objects for coefficients that appear repeatedly.

Constitutional requirement: The caching strategy must be declared in the
enumeration job spec. Possible values: "none", "an_cached", "bn_cached",
"both_cached". Default is "auto" (caches the larger dimension).

---

§5 — McCULLOCH-PITTS NEURAL LOGIC LAYER

§5.1 — NEURAL PROPOSITIONAL LOGIC

A neuron is modelled as a binary threshold device:

  The neuron fires (output = 1) at time t if and only if the weighted sum of
  excitatory inputs arriving during the period of latent addition exceeds the
  neuron's threshold θ_i, and no inhibitory input is active at that time.

  All inputs are binary (0 or 1).

  The only significant delay is the synaptic delay of one time unit.

  The neuron is absolutely refractory immediately after firing; thereafter its
  threshold returns to normal.

Formally, for a neuron c_i with threshold θ_i, excitatory synapses from neurons
c_{i1},...,c_{ip} each contributing n_{ij} (the number of synapses, effectively a
weight), and inhibitory synapses from neurons c_{j1},...,c_{jq}:

  N_i(t) ≡ S[ ∧_{m=1..q} ¬N_jm(t)  ∧  ∨_{a∈κ_i} ∧_{s∈a} N_is(t) ]

where κ_i is the set of subclasses of the excitatory synapses whose total weight
exceeds θ_i. The S operator shifts time by one delay.

Constitutional requirement: Every enumeration job that uses the neural
representation must declare the threshold and synaptic weights for each coefficient
neuron (see §6.1).

---

§5.2 — TEMPORAL PROPOSITIONAL EXPRESSIONS (TPE)

A temporal propositional expression is defined recursively:

  p(z1) (where p is a predicate variable) is a TPE.

  If S1 and S2 are TPE containing the same free individual variable, then S S1,
  S1 ∨ S2, S1 ∧ S2, and S1 ∧ ¬S2 are TPE.

  Nothing else is a TPE.

The functor S shifts time: S(P)(t) ≡ P(t-1). It commutes with all logical
connectives.

A TPE describes the behaviour of a net without circles (order zero). The proof is
given in McCulloch-Pitts Theorem I: every net of order zero can be solved in terms
of TPE, and conversely every TPE is realizable by a net of order zero (Theorem II).

---

§5.3 — NETS WITHOUT CIRCLES (ORDER ZERO)

A net has order zero if it contains no directed cycles. For such nets:

  The solution is obtained by back-substitution from the output neurons to the
  peripheral afferents.

  The resulting expression is a TPE.

  The number of synaptic delays required equals the length of the longest path.

Corollary for RMF: A continued fraction enumeration over a finite coefficient range
(fixed depth) can be represented as a net of order zero. Each coefficient combination
is a distinct neuron; the firing of that neuron indicates that the combination passes
Phase 1.

---

§5.4 — NETS WITH CIRCLES (CYCLIC NETS)

A net is cyclic if it contains a directed cycle. Cyclic nets can maintain indefinite
activity — a circle can reverberate. The order of a net is the cardinality of a
minimal cyclic set (removing those neurons makes the net acyclic).

For a cyclic net, the solution is more complex. By repeated substitution and using
the fact that the time delay around the circle is some integer n, one can reduce the
system to:

  N_i(t) ≡ ∨_{α,β} S_α ( ∧_{j∈α} S^n N_j(t) ) ( ∧_{j∈β} ¬ S^n N_j(t) )

where S_α is a TPE of the peripheral afferents. This leads to a recursive definition
that can be expressed in terms of a function f that maps the state of the cyclic set
at time t to the state at time t+n.

Relevance to RMF: Cyclic nets correspond to adaptive-depth enumeration and
over-enumeration (re-running the search with expanded ranges). The circle's
reverberation models the iterative refinement process.

Representational clarification [v0.6]: Circles are a representational choice, not
a computational necessity. An acyclic net of sufficient depth is equivalent to a
cyclic net for any bounded enumeration job. The cyclic representation is preferred
for readability when the same refinement logic applies across multiple passes; the
acyclic representation is preferred when the depth is fixed and known in advance.
Both are constitutionally valid under the neural representation.

---

§5.5 — EQUIVALENCE THEOREMS

McCulloch and Pitts proved several equivalence theorems that are directly applicable
to RMF:

Theorem IV — Relative and absolute inhibition are equivalent.
A synapse that raises the threshold (relative inhibition) can be replaced by an
absolute inhibitory synapse (which completely blocks firing) by adding a suitable
circuit. In RMF: The rejection mechanisms (ZeroInAn, NotConverging,
ZeroDivisionError) can be modelled either as raising the threshold (soft rejection)
or as absolute inhibition (hard rejection). The equivalence theorem guarantees that
both models produce the same set of survivors, possibly with different time delays.

Theorem V — Extinction is equivalent to absolute inhibition.
Extinction (a neuron's threshold increases temporarily after firing) can be
simulated by adding a set of circles that feed back inhibition after a delay. In
RMF: The phenomenon where a candidate is rejected because it fails over-enumeration
can be modelled as extinction — the "neuron" for that candidate fires once, then is
inhibited for a period.

Theorem VI — Facilitation and temporal summation can be replaced by spatial
summation. Multiple impulses arriving at different times can be replaced by multiple
synapses arriving at the same time. In RMF: The FR heuristic's burst detection
(checking convergence every burst_number terms) can be replaced by a spatially
distributed set of detectors, each checking one term.

Theorem VII — Alterable synapses (learning) can be replaced by circles.
A synapse that becomes effective only after the postsynaptic neuron fires can be
replaced by a circle that reverberates after an initial trigger. In RMF: The
FR-PSLQ enumerator's process — first test for FR, then refine, then run PSLQ —
can be seen as a form of learning where the result of the FR test alters the
subsequent processing. This can be replaced by a cyclic net that, once the FR test
fires, enters a circle that repeatedly refines the candidate.

Constitutional requirement: Any use of these equivalences must be declared in the
enumeration job spec under neural_equivalence_applied. The registry entry must
record which equivalence was used. [Field name unified in v0.6: neural_equivalence_applied
throughout — in this section, in §6, and in §8.1 registry schema. All v0.5
references to equivalence_applied (without the neural_ prefix) are replaced.]

---

§5.6 — REALIZABILITY OF TPE BY NETS

Theorem II (McCulloch-Pitts): Every TPE is realizable by a net of order zero. The
construction is effective: build the net from the fundamental elements shown in
Figure 1a-d (delayer, disjunction, conjunction, conjoined negation).

Corollary for RMF: Every enumeration Phase 1 that terminates after a finite number
of time steps (i.e., fixed-depth enumerator) corresponds to a TPE. Therefore there
exists a neural net that "computes" the same set of survivors. The mapping is: each
coefficient pair becomes an input predicate p_i(z1); the threshold and synaptic
weights encode the coefficient ranges and the target constant; the output neuron
fires at time T iff the pair passes the coarse sweep.

Constitutional requirement: The neural representation is not required for
execution, but the framework must provide a tool (rmf_net_builder) that, given an
enumeration job, outputs the corresponding TPE and the neural net structure in a
standard format (GraphML). This requirement is CONSTITUTIONAL_RECOMMENDED for v0.6
and becomes CONSTITUTIONAL_REQUIRED from v0.7 onward. The specification for
rmf_net_builder (including GML canonicalization, see §6.1) is complete in v0.6;
only the implementation is deferred.

---

§5.7 — COMPUTABILITY AND TURING COMPLETENESS

McCulloch and Pitts show (in the final section of their paper) that any net, when
furnished with a tape and scanners, can compute exactly the Turing-computable
numbers. Conversely, any Turing-computable number can be computed by such a net.
Nets without circles (i.e., finite automata) compute a strict subset; nets with
circles can compute some, but not all, Turing-computable numbers.

Implication for RMF: The enumeration of continued fractions (search over a finite
coefficient space) is a finite-state process — it does not require a Turing machine.
Therefore it is realizable by a net without circles. This aligns with the
fixed-depth enumerator. The FR-PSLQ process, which involves iteration over
increasing precision and over-enumeration, may require circles if the precision is
not bounded a priori; but in practice it is bounded by a user-set limit (e.g.,
adaptive_max_iters), so it remains within the finite-state domain.

---

§5.8 — POLYNOMIAL SYMMETRY DETECTION [NEW v0.6]

Polynomial symmetry detection prevents false duplication when two distinct
coefficient pairs produce identical CF values. This deduplication operates at Phase 1.

Protocol:
  1. Before adding a Match object to the candidate list, compute a symmetry key:
     the CF value rounded to phase1_precision_digits, combined with the sorted
     canonical form of the a_n and b_n coefficient arrays.
  2. If two candidate pairs share a CF value (within epsilon) but differ in their
     coefficient arrays:
     a. Compute the CF values to 2× phase1_precision_digits.
     b. If values still match → POLYNOMIAL_SYMMETRIC_PAIR detected.
     c. Log the pair in the symmetry registry (separate from the collision
        registry):
```yaml
symmetry_event:
  symmetry_id: "SYM-[UUID]"
  timestamp: [ISO 8601]
  job_hash: [enumeration_job_hash]
  candidate_a: [a_coefficients, b_coefficients]
  candidate_b: [a_coefficients, b_coefficients]
  cf_value_at_primary_precision: [value]
  cf_value_at_double_precision: [value]
  classification: POLYNOMIAL_SYMMETRIC_PAIR | COINCIDENTAL_NEAR_MISS
```
  3. Both candidates are promoted to Phase 2. After Phase 2, if both survive, they
     are logged as separate SURVIVOR entries with a cross-reference
     (symmetric_pair_id) linking them.
  4. KIC entries: when a MasseySeries-defined identity is checked against the KIC
     (§7.3.1), polynomial symmetry detection prevents erroneously marking two
     distinct representations of the same value as the same identity. The
     MasseySeries canonical forms are compared first; CF value comparison is
     secondary.

Note on KIC duplicate detection [v0.6]: KIC-z2-02 (see §7.3.1) documents a case
where zeta_cf['zeta2_2'] and new_zeta2_findings['zeta2_0'] produce the same LHS
(4/(3·ζ(2))) through distinct representations. Both representations are recorded
under alt_representations in the KIC entry; neither is deleted.

Constitutional requirement: Polynomial symmetry detection is mandatory for
MasseySeries domains and recommended for all other domains. Results are appended
to the Conjecture Map under symmetry_summary.

---

§6 — FUSED ENUMERATION VIA NEURAL REPRESENTATION

§6.1 — MAPPING COEFFICIENTS TO NEURONS

For a domain with coefficient ranges:

  Let each coefficient combination (a_coef, b_coef) be represented by a distinct
  input neuron c_{(a,b)} that fires at time 0 if that combination is to be tested.

  Let the threshold neuron c_target have threshold θ_target and excitatory synapses
  from all input neurons. Its firing at time 1 indicates that the combination is
  considered a candidate (i.e., passes the hash table lookup for standard
  enumerators, or passes the FR test for FR-PSLQ).

  Inhibitory synapses are added from neurons that represent rejection conditions:
  ZeroInAn, NotConverging, ZeroDivisionError, etc. If any of those fire at the same
  time, the target neuron is inhibited.

The weights of excitatory synapses can be set to encode the numeric value of the CF
or the FR metric. This is done by pre-computing the value (as in the standard
enumerator) and then representing it as a binary number; each bit becomes a separate
excitatory line.

GML canonicalization [NEW v0.6]:
The GraphML file produced by rmf_net_builder must conform to the following
canonical format for deterministic hashing:
  1. Node IDs are sorted lexicographically (string sort on the node id attribute).
  2. Edge attributes are ordered: source, target, weight, type (in this order).
  3. All floating-point weights are serialized as 6-digit fixed-point strings
     (e.g., "1.000000", not "1" or "1.0").
  4. The GML file is UTF-8 encoded with LF line endings.
  5. Trailing whitespace stripped from all lines.
  6. The canonical GML hash is SHA-256 over the canonicalized byte sequence.
The canonical GML hash is stored in the registry as net_graph_hash.

Cross-Target Constraint Note [NEW v0.6]:
The KIC documents algebraic relationships between target constant families
(e.g., all pi_cf LHS values are rational multiples of 1/π; see §7.3.1).
During enumeration, if the job spec declares propagate_cross_target: true,
the framework will:
  1. After Phase 2, check whether the discovered CF value is an algebraic
     transformation of any KIC-verified identity in a related family.
  2. If a relationship is found, log the cross-target link in the registry under
     cross_target_relationship.
  3. This does not change the verification_status of the candidate — it adds
     context only.
Cross-target propagation is advisory only (see §14.12 for limitation).

Constitutional requirement: The mapping must be deterministic and reversible. A
job specification that includes --neural-representation must output a file
net_{job_hash}.gml containing the graph structure and thresholds, in the
canonical GML format defined above.

---

§6.2 — THRESHOLD LOGIC AS COEFFICIENT FILTER

The condition that the sum of excitatory weights exceeds the threshold is exactly
the same as the condition that the continued fraction value matches the target
constant within epsilon (for standard enumerators). Thus the threshold neuron plays
the role of the hash table lookup.

The equivalence is:

  key ∈ hash_table  ⟺  Σ w_b · N_b(0) > θ

where N_b(0) are the bits of the pre-computed value. The thresholds and weights are
derived from the target constant and the desired precision.

---

§6.3 — INHIBITION AS REJECTION MECHANISM

Each failure mode in the Failure Mode Taxonomy (§8.3) becomes an inhibitory synapse:

Failure mode      Inhibitory neuron  Condition
──────────────────────────────────────────────────────────────────────────────────
ZERO_IN_AN        c_zero_an          Fires if any term in the series becomes zero.
NOT_CONVERGING    c_not_conv         Fires if the distance between successive
                                     convergents does not decrease.
ZERO_DIVISION     c_zero_div         Fires if a division by zero occurs.
NO_FR             c_no_fr            Fires if the FR test's difference does not
                                     converge below threshold.

These inhibitory neurons are themselves excited by the same series computation
neurons. The net automatically implements the early rejection logic.

---

§6.4 — CYCLIC NETS FOR RECURSIVE ENUMERATION

Over-enumeration (doubling the coefficient ranges) is naturally represented by a
cyclic net: after the first sweep, the net feeds the surviving neurons back into
the input layer with doubled ranges, using a circle of delay equal to the time
needed to generate the new coefficients.

Formally, let R0 be the set of neurons that fired in the first sweep. A circle is
built such that for each c_{(a,b)} in R0, a new neuron c'_{(2a,2b)} is created
and connected to the same target neuron with the same weights. This circle can be
repeated any number of times, implementing multiple over-enumeration steps.

Representational note [v0.6]: This cyclic net construction is one valid
representation of over-enumeration. An acyclic net of depth 2 (first sweep layer
+ second sweep layer) is an equivalent representation for a single over-enumeration
step. The operator may choose either construction; both must produce the same
survivor set (see NBP-RMF-15).

Constitutional requirement: Cyclic nets must be bounded by a user-defined maximum
number of cycles (--max-cycles). Unbounded cycles are not permitted in
SOVEREIGN-tier runs (they violate operational boundedness).

---

§7 — VERIFICATION LAYER

§7.1 — NUMERIC RE-EVALUATION AT HIGHER PRECISION

Every candidate that survives Phase 2 is re-evaluated using the adaptive-depth
enumerator at double the precision of Phase 2 (or at a user-defined precision). If
the absolute error exceeds the original threshold, the candidate is flagged
NUMERICALLY_UNSTABLE.

Procedure:
  1. Retrieve the candidate's coefficients and the precision achieved in Phase 2.
  2. Set the adaptive-depth enumerator's result_precision to twice the Phase 2
     value (or to a user-supplied value via --verify-precision).
  3. Run the adaptive-depth algorithm to compute the CF value again.
  4. Compare the new value with the original Phase 2 value. If the absolute
     difference exceeds 10^(-new_precision), set verification_status to
     NUMERICALLY_UNSTABLE and log the discrepancy.

Constitutional requirement: The re-evaluation must be performed with the same
domain and coefficient ranges as the original enumeration. Any deviation (e.g.,
different burst number) must be declared in the job spec under
verification_overrides.

---

§7.2 — SYMBOLIC VERIFICATION (STUB)

If the continued fraction belongs to a class that has known closed forms, a symbolic
simplifier (e.g., sympy) may be invoked. If the symbolic expression matches the
target constant exactly (within algebraic manipulation), the candidate is promoted
to SYMBOLICALLY_VERIFIED.

Stub behaviour in v0.6: The symbolic module is not implemented. Any attempt to use
it results in a warning and the candidate retains its previous status. The stub is
declared in the limitations (§14.1).

Constitutional requirement: When the stub is replaced by a full implementation,
that implementation must be subject to CAL v0.3 governance and must include its own
falsification conditions (e.g., "the symbolic simplifier correctly identifies all
closed-form identities for CFs of degree ≤3").

---

§7.3 — KNOWN-IDENTITY DATABASE

A local SQLite database of previously discovered identities (from OEIS, published
literature, or earlier RMF runs) is queried. If the candidate matches an existing
identity (within parameter ranges), it is flagged KNOWN and not considered novel.

Database schema:

  identity_id       — SHA-256 of canonical representation.
  a_coefficients    — JSON list.
  b_coefficients    — JSON list.
  target_constant   — string.
  source            — OEIS, paper reference, or earlier RMF job hash.
  timestamp         — ISO 8601.
  seal              — STP seal of the entry when first added.

Constitutional requirement: The database must be stored in the framework's data
directory (SHARED/RMF/KNOWN_IDENTITIES/). It is read-only during verification;
writes happen only when a new conjecture is sealed (see §8.1). The KIC (§7.3.1)
provides the seed population.

---

§7.3.1 — KNOWN-IDENTITY CATALOG (KIC) [NEW v0.6]

The KIC is the seed population of the Known-Identity Database (§7.3). It is derived
directly from verified identities in the RMF codebase, formalized into the registry
schema with MasseySeries representations.

KIC v0.1 Population — 30 identities across 6 constant families.

FAMILY π — Rational multiples of 1/π:
All LHS values are rational combinations of 1/π. Cross-target constraint: a finding
about one constrains the others through the algebraic relationship 4/π = 1/pi_target.

KIC-π-01: LHS = 4/π
  a_massey: shift_reg=[1,-2,1], initials=[1,3]  → sequence: 1,3,5,7,9,...  (odd numbers)
  b_massey: shift_reg=[1,-3,3,-1], initials=[1,4,9]  → sequence: 1,4,9,16,...  (squares)
  source: pi_cf['pi1']; verified: numeric + OEIS cross-check
  status: KIC_VERIFIED
  notes: Standard Leibniz-type CF for 4/π; well-known identity

KIC-π-02: LHS = -8/π
  a_massey: shift_reg=[1,-2,1], initials=[-2,-6]  → sequence: -2,-6,-10,-14,...
  b_massey: shift_reg=[1,-3,3,-1], initials=[4,16,36]  → sequence: 4,16,36,64,...  (4n²)
  source: pi_cf['pi4']
  status: KIC_VERIFIED
  notes: LHS is rational multiple of KIC-π-01; cross-target constraint active

KIC-π-03: LHS = 1 + 4/(π-4)
  a_massey: shift_reg=[1,-2,1], initials=[-4,-7]
  b_massey: shift_reg=[1,-3,3,-1], initials=[-2,-9,-20]
  source: pi_cf['pi5']
  status: KIC_VERIFIED
  notes: Contains algebraic transformation of π; related to weird_stuff anomaly
         (see ATP §7.6)

KIC-π-04: LHS = 4/(3π-8)
  a_massey: shift_reg=[1,-2,1], initials=[3,6]
  b_massey: shift_reg=[1,-3,3,-1], initials=[-1,-6,-15]
  source: pi_cf['pi6']
  status: KIC_VERIFIED

KIC-π-05: LHS = 2/(π+2)
  a_massey: shift_reg=[1,-2,1], initials=[0,3]
  b_massey: shift_reg=[1,-3,3,-1], initials=[1,-2,-9]
  source: pi_cf['pi7']
  status: KIC_VERIFIED

KIC-π-06: LHS = 4/π  [VARIANT — different b_massey from KIC-π-01]
  a_massey: shift_reg=[1,-2,1], initials=[1,4]
  b_massey: shift_reg=[1,-3,3,-1], initials=[1,-2,-9]
  source: pi_cf['pi8']
  status: KIC_VERIFIED
  notes: Same LHS as KIC-π-01 but different a_n and b_n — distinct identity

KIC-π-07: LHS = 4/(2-π)
  a_massey: shift_reg=[1,-2,1], initials=[-3,-5]
  b_massey: shift_reg=[1,-3,3,-1], initials=[3,8,15]
  source: pi_cf['pi9']
  status: KIC_VERIFIED
  notes: LHS is negative; value is approximately -40.5; cross-target constraint:
         4/(2-π) = -4/(π-2)

FAMILY e — Euler's number:
Cross-target constraint: e1 and e2 share LHS = e/(e-2) ≈ 3.164; different
representations.

KIC-e-01: LHS = e/(e-2)
  a_massey: shift_reg=[1,0,0,-1,0,0,-1,0,0,1], initials=[3,1,3,1,1,1,3,3]
  b_massey: shift_reg=[1,-1], initials=[1]  → sequence: 1,1,1,1,...  (all ones)
  source: e_cf['e1']
  status: KIC_VERIFIED
  notes: High-order recurrence in a_n; unusual shift register length 10

KIC-e-02: LHS = e/(e-2)  [VARIANT]
  a_massey: shift_reg=[1,-2,1], initials=[4,5]  → sequence: 4,5,6,7,...
  b_massey: shift_reg=[1,-2,1], initials=[-1,-2]  → sequence: -1,-2,-3,-4,...
  source: e_cf['e2']
  status: KIC_VERIFIED
  notes: Simpler recurrence structure than KIC-e-01; same LHS

KIC-e-03: LHS = e
  a_massey: shift_reg=[1,-2,1], initials=[3,4]
  b_massey: shift_reg=[1,-2,1], initials=[-1,-2]
  source: e_cf['e3']
  status: KIC_VERIFIED

KIC-e-04: LHS = e-1
  a_massey: shift_reg=[1,0,0,-2,0,0,1], initials=[1,1,2,1,1]
  b_massey: shift_reg=[1,-1], initials=[1]
  source: e_cf['e4']
  status: KIC_VERIFIED

KIC-e-05: LHS = 3/(3-e)  [FAST CONVERGING]
  a_massey: shift_reg=[1,-3,3,-1], initials=[11,29]
  b_massey: shift_reg=[1,-3,3,-1], initials=[-10,-28]
  source: e_cf['e_fast']
  status: KIC_VERIFIED
  notes: Faster convergence than standard e identities; useful for Phase 2
         refinement benchmarking

KIC-e-06: LHS = (1+e)/(-1+e)
  a_massey: shift_reg=[1,-2,1], initials=[2,6]
  b_massey: shift_reg=[1,-1], initials=[1]
  source: e_cf['e_faster']
  status: KIC_VERIFIED

FAMILY ζ(2) — Pi²/6:
Cross-target constraint: all ζ(2) LHS values are rational multiples of
1/ζ(2) = 6/π².

KIC-z2-01: LHS = 5/ζ(2)
  a_massey: shift_reg=[1,-3,3,-1], initials=[3,25]
  b_massey: shift_reg=[1,-5,10,-10,5,-1], initials=[1,16,81,256,625]  → (n⁴)
  source: zeta_cf['zeta2']
  status: KIC_VERIFIED

KIC-z2-02: LHS = 4/(3·ζ(2))  [DUPLICATE FLAG]
  a_massey: shift_reg=[1,-3,3,-1], initials=[1,7,19]
  b_massey: shift_reg=[1,-5,10,-10,5,-1], initials=[-1,-24,-135,-448,-1125]
  source: zeta_cf['zeta2_2'] AND new_zeta2_findings['zeta2_0']
  status: KIC_VERIFIED — DUPLICATE_DETECTED
  notes: zeta2_2 in zeta_cf and zeta2_0 in new_zeta2_findings produce same LHS
         4/(3ζ(2)); a_massey matches; b_massey differs — these are DISTINCT
         representations of same target; deduplicated as one KIC entry with two
         representations recorded under alt_representations

KIC-z2-03: LHS = 4/ζ(2)
  a_massey: lambda-form: a(n) = n(7n+7)+2
  b_massey: lambda-form: b(n) = 8(n+1)⁴
  source: new_zeta2_findings['zeta2_1']
  status: KIC_VERIFIED
  notes: Lambda-form notation — not directly MasseySeries; requires polynomial
         extraction before LFSR fitting; carries MASSEY_PENDING flag

KIC-z2-04 through KIC-z2-08: [remaining new_zeta2_findings entries — see KIC
registry file]

FAMILY ζ(3) — Apéry's constant:

KIC-z3-01: LHS = 5/(2·ζ(3))
  source: zeta_cf['zeta3_2']
  status: KIC_VERIFIED

KIC-z3-02: LHS = 6/ζ(3)
  source: zeta_cf['zeta3_3']
  status: KIC_VERIFIED

KIC-z3-03: LHS = 8/(7·ζ(3))
  a_massey: lambda-form: a(n) = n(n(6n+9)+5)+1
  b_massey: lambda-form: b(n) = -(n+1)⁶
  source: new_zeta3_findings['zeta3_0']
  status: KIC_VERIFIED

KIC-z3-04: LHS = 12/(7·ζ(3))
  source: new_zeta3_findings['zeta3_1']
  status: KIC_VERIFIED

FAMILY Catalan — Catalan's constant G:
All LHS values involve G; some involve G and π simultaneously (multi-constant LHS).

KIC-C-01: LHS = 6/(8G - π·acosh(2))  [MULTI-CONSTANT]
  a_massey: lambda-form: a(n) = 10n²+7n+2
  b_massey: lambda-form: b(n) = -(2n+1)⁴ - (2n+1)³
  source: catalan['catalan']
  status: KIC_VERIFIED
  notes: LHS involves BOTH Catalan and π·acosh(2) — multi-constant target;
         see ATP §7.6 for schema handling; MASSEY_PENDING flag applies

KIC-C-02: LHS = 2/(2G-1)
  source: catalan['catalan2']
  status: KIC_VERIFIED

KIC-C-03: LHS = 6/(-18G+17)
  source: catalan['catalan6']
  status: KIC_VERIFIED

ANOMALOUS ENTRY — requires ATP classification:
weird_stuff['one']: LHS = -1.0
  a_massey: shift_reg=[1,-2,1], initials=[-4,-7]  ← IDENTICAL to KIC-π-03 a_massey
  b_massey: shift_reg=[1,-3,3,-1], initials=[-9,-20,-35]  ← shifted from KIC-π-03
  Classification: ATP_INVESTIGATION (see §7.6)
  Hypothesis: This may be a transformation of KIC-π-03 (pi5) where the b_n initial
    conditions are shifted by one step, producing a CF whose value is -1.0 rather
    than 1 + 4/(π-4) ≈ 4.3. The rational target triggers BLOCKED status under
    the Algebraic Target Guard. However, the relationship to pi5 may be
    mathematically significant — a structural proof that shifting b_n initials
    changes the value by a specific closed-form amount could yield a new identity
    about π. Investigation required before classification.
  Status: ATP_INVESTIGATION_PENDING — v0.6 empirical task.

Constitutional requirements for KIC:
  1. KIC entries are append-only. Existing entries are never deleted.
  2. A KIC entry may be updated (e.g., from KIC_VERIFIED to KIC_RETRACTED) with
     a new append-only record carrying the update reason and STP seal.
  3. The KIC YAML display is generated from the JSONL master file; JSONL governs.
  4. KIC entries carry STP seals.
  5. New identities discovered by RMF that pass full verification and are not
     already in the KIC are added to the KIC with status NEWLY_DISCOVERED.

---

§7.4 — OVER-ENUMERATION FALSIFICATION

Standard over-enumeration (for polynomial/range-based domains):
For any candidate that survives numeric checks, the search space is doubled in all
coefficient dimensions. The enumeration is re-run (Phase 1 and Phase 2) with the
expanded ranges.

  If the same numeric value persists (within the same tolerance), the candidate's
  over_enumeration_survived count is incremented.

  If the value diverges or the candidate is ruled out in the expanded space, the
  original candidate is moved to RULED_OUT with the new ranges where it failed.
  The failure_mode is set to DIVERGENT_OVER_ENUMERATION.

Constitutional requirement: The expansion factor can be changed from 2 to any
integer ≥2 via the --over-enum-factor flag. The factor must be recorded in the
registry entry.

MasseySeries Over-Enumeration Protocol [NEW v0.6]:
For domains where coefficient sequences are defined by MasseySeries, the standard
doubling of coefficient ranges is not applicable. Three strategies replace it:

Strategy 1 — DEGREE_EXPANSION:
Increase the order of the shift register by 1. For shift_reg = [c_0, c_1, ..., c_k],
generate all valid extensions [c_0, c_1, ..., c_k, c_new] where c_new ∈
[-max_coef, max_coef]. Re-run Phase 1 and Phase 2 for each extension. If the
original identity survives only for the original degree and not for any extension,
it is considered degree-isolated (stronger claim). If it survives for extensions,
additional family members are logged as new candidates.

Strategy 2 — INITIAL_PERTURBATION:
For each initial value v in initials, test v-1, v, v+1. For a k-initial
MasseySeries, this generates 3^k perturbation cases. Run Phase 1 on all. If no
adjacent perturbation produces a surviving candidate, the original is
perturbation-isolated.

Strategy 3 — FAMILY_EXTENSION:
Cross-reference the KIC for identities with the same shift_reg and different
initials. If the KIC contains related family members, verify that the new candidate
is distinct from all KIC members before claiming novelty.

Minimum requirement: At least Strategy 2 (INITIAL_PERTURBATION) must be completed
before a MasseySeries-sourced identity is promoted to SURVIVOR. Strategy 1 is
recommended. Strategy 3 is mandatory if the shift_reg matches any KIC entry's
shift_reg.

The strategy applied is declared in the registry under massey_over_enum_strategy
and is included in the STP seal scope.

---

§7.5 — PSLQ INTEGER RELATION RECONSTRUCTION

For candidates generated by the FR-PSLQ enumerator, the verification layer re-runs
PSLQ at even higher precision (e.g., 200 digits) with a stricter tolerance. If the
same relation is found, the candidate is promoted to SURVIVOR; otherwise, it is
flagged PSLQ_UNSTABLE.

The PSLQ problem is defined as:
Given a vector x = [1, const1, const2, ..., constN, val, const1*val, ...,
constN*val], find integer coefficients not all zero such that coeffs · x = 0.

The implementation uses mpmath.pslq with parameters:

  tol = 10 ** (2 - precision)
  maxcoeff = 1000
  maxsteps = 1000

When a relation is found, the coefficients are reduced to lowest terms using
get_reduced_fraction and stored in the registry under pslq_coefficients_numerator
and pslq_coefficients_denominator.

Constitutional requirement: If the PSLQ relation is later disproved by a third
party (e.g., a new counterexample), the registry entry must be updated with a
RETRACTED flag and a reference to the refutation. The STP seal of the retraction
is appended to the log.

---

§7.6 — ANOMALOUS TARGET PROTOCOL (ATP) [NEW v0.6]

The ATP fires when a target constant triggers the Algebraic Number Target Guard
(§4.6) or has category NEGATIVE_OR_SPECIAL.

Trigger conditions:
  — LHS evaluates to a negative number
  — LHS evaluates to a rational number
  — LHS involves a multi-constant algebraic combination with unclear transcendence
    status
  — LHS is zero or undefined

ATP procedure:
  1. LOG: Record the anomalous target in a dedicated ATP_LOG file with the full
     CFData.
  2. CLASSIFY:
     RATIONAL_TARGET          → BLOCK: PSLQ is trivially satisfied. Log as
                                 ATP_BLOCKED_RATIONAL.
     ALGEBRAIC_IRRATIONAL     → BLOCK: PSLQ will find polynomial relations. Log
                                 as ATP_BLOCKED_ALGEBRAIC.
     NEGATIVE_TRANSCENDENTAL  → INVESTIGATE: The CF may encode a genuine identity
                                 about the absolute value, or a transformation
                                 identity. Run Phase 1 with |LHS| as the target.
                                 If |LHS| matches a KIC constant, log as
                                 ATP_INVESTIGATE_TRANSFORMATION.
     MULTI_CONSTANT_ALGEBRAIC → INVESTIGATE: Verify transcendence status of the
                                 combination. If the combination is provably
                                 transcendental (e.g., Catalan + π·acosh(2) —
                                 both terms are conjectured transcendental),
                                 proceed with PSLQ using the multi-constant vector.
                                 Log target as MULTI_CONSTANT in the registry's
                                 target_constants field with the full algebraic
                                 expression (not just constant names).
  3. REPORT: The ATP conclusion is appended to the Conjecture Registry entry and
     sealed.

weird_stuff['one'] ATP resolution:
  LHS = -1.0 → RATIONAL_TARGET → ATP_BLOCKED_RATIONAL under standard protocol.
  HOWEVER: a_massey is identical to KIC-π-03 (pi5). This triggers
  ATP_INVESTIGATE_TRANSFORMATION.
  Hypothesis to investigate in v0.6: Does shifting the b_n initials of KIC-π-03
  by one step produce a CF value of exactly -1.0? If yes, this is a structural
  identity about the sensitivity of the CF value to initial condition perturbation
  — potentially a new NBP entry.
  Status: ATP_INVESTIGATION_PENDING — v0.6 empirical task.

Multi-constant target registry schema:
```yaml
candidate:
  target_constants:
    - name: "Catalan"
      symbol: "G"
      numeric_value: 0.915965594177219
    - name: "pi_acosh2"
      symbol: "π·acosh(2)"
      numeric_value: 3.62759872846
      expression: "pi * acosh(2)"
      transcendence_status: CONJECTURED_TRANSCENDENTAL
  lhs_expression: "6 / (8*G - π·acosh(2))"
  lhs_numeric_value: 6.39182...
  multi_constant: true
  pslq_vector: [1, G, π·acosh(2), lhs_value, G*lhs_value, π·acosh(2)*lhs_value]
```

---

§7.7 — SURVIVOR CERTIFICATION EXPIRATION [NEW v0.6]

SURVIVOR status is provisional. Every SURVIVOR entry carries a
certification_expiration date.

Default expiration: 730 days (2 years) from the date of Phase 2 completion.
Custom expiration: Operators may set a shorter expiration via
--survivor-expiry-days N. Minimum: 30 days. Maximum: 3650 days. Justification
for >730 days required.

Expiration behavior:
  At certification_expiration, the SURVIVOR entry transitions to SURVIVOR_STALE.
  SURVIVOR_STALE entries are flagged in the Conjecture Map under a dedicated
  STALE section.
  Re-verification protocol: Run Phase 2 again at double the original precision.
    If the identity holds at double precision → reset to SURVIVOR with a new
    730-day clock.
    If the identity fails at double precision → move to RULED_OUT with
    PRECISION_FAILED failure_mode.
    If Phase 2 cannot be re-run (missing resources) → SURVIVOR_STALE is declared
    permanently until re-verification.

Registry addition:
```yaml
verification_status: "SURVIVOR_STALE"
failure_mode: "PRECISION_FAILED"
certification_issued: [ISO 8601 date]
certification_expiration: [ISO 8601 date]
stale_since: [ISO 8601 date when expiration was hit]
re_verification_status: PENDING | COMPLETE | BLOCKED
```

PROVEN_EXTERNALLY status [NEW v0.6]:
When a SURVIVOR identity is subsequently proved rigorously by an external
mathematical source (peer-reviewed publication, formal proof system), the entry
may receive an additional status PROVEN_EXTERNALLY.

Procedure (§7.8 External Proof Receipt Protocol):
  1. The operator provides: publication reference, DOI or URL, proof type
     (formal/informal), and a hash of the accessed document.
  2. RMF appends a PROOF_RECEIPT entry to the registry (never modifying the
     original SURVIVOR entry).
  3. The PROOF_RECEIPT carries its own STP seal and references the original entry
     by entry_id.
  4. The framework never changes the original SURVIVOR entry's
     verification_status — provenance is immutable.
  5. The Conjecture Map gains an EXTERNALLY_PROVED section listing all entries
     with a linked PROOF_RECEIPT.

---

§7.8 — EXTERNAL PROOF RECEIPT PROTOCOL [NEW v0.6]

```yaml
proof_receipt:
  receipt_id: "PR-[UUID]"
  references_entry: [entry_id of original SURVIVOR]
  timestamp: [ISO 8601]
  proof_source:
    type: JOURNAL | PREPRINT | FORMAL_SYSTEM | TEXTBOOK
    title: [title of proof]
    authors: [LIST]
    doi_or_url: [string]
    access_date: [ISO 8601]
    document_hash: sha256 of the accessed proof document
  proof_type: FORMAL (proof assistant) | INFORMAL (human-readable) | COMPUTATIONAL
  operator: [identifier]
  stp_seal: [seal over canonical JSON of this entry]
  note: "This receipt does not modify the original SURVIVOR entry.
         Provenance is immutable."
```

---

§8 — CONSTITUTIONAL LAYER

§8.1 — CONJECTURE REGISTRY (APPEND-ONLY LOG)

Every candidate that enters Phase 2 generates a registry entry, regardless of its
final status. The registry is stored as JSON-Lines (JSONL) — one JSON object per
line — at SHARED/RMF/REGISTRY/registry.jsonl.

JSONL format [NEW v0.6]: YAML was replaced as the primary storage format because
YAML's implicit type coercion creates unpredictable canonical serializations. JSONL:
  — Is valid JSON on each line → no implicit type coercion
  — Is append-only by construction (append a new line = append a new entry)
  — Produces deterministic canonical serialization (json.dumps with
    sort_keys=True, separators=(',',':'))

The YAML schema documented below maps directly to JSON: booleans become JSON
true/false, null remains null, strings remain quoted strings.

YAML display layer: A display tool (rmf_registry_display) converts the JSONL
registry to a human-readable YAML view for inspection. This is display-only and
not used for hashing or sealing.

Constitutional requirement: All tools that write to the registry must use the JSONL
format. All tools that verify hashes must operate on the JSONL canonical
serialization directly, not on the YAML display output.

Field name unification [v0.6]: The field is neural_equivalence_applied throughout
— in §5.5, in §6, and in the registry schema below. All v0.5 references to
equivalence_applied (without the neural_ prefix) are replaced.

Registry entry schema (JSONL — displayed as YAML for readability):
```yaml
registry_entry:
  entry_id: "RMF-20260521-001"
  timestamp: 2026-05-21T10:00:00Z
  enumeration_job_hash: sha256(job_spec)
  enumerator_type: "fixed_depth" | "adaptive_depth" | "efficient" | "fr_pslq"
  candidate:
    a_massey:                       # NEW v0.6 — compact representation if available
      shift_reg: [1, -2, 1]
      initials: [1, 3]
    a_coefficients: [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]  # expanded (first N)
    b_massey:                       # NEW v0.6
      shift_reg: [1, -3, 3, -1]
      initials: [1, 4, 9]
    b_coefficients: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
    massey_verified: true           # NEW v0.6
    target_constants: ["π", "e"]
    numeric_value: 3.141592653589793
    absolute_error: 1.2e-15
  convergence_metadata:
    method: "adaptive" | "fixed"
    burst_number: 7
    min_iters: 7
    max_iters_reached: 52
    convergence_type: "monotonic" | "oscillating" | "divergent"
    stable_digits: 12
  fr_metadata:                      # if applicable
    fr_passed: true
    fr_burst: 200
    fr_convergence_threshold: 0.1
    fr_items_calculated: 1402
  pslq_metadata:                    # if applicable
    pslq_run: true
    pslq_coefficients_numerator: [a, b]
    pslq_coefficients_denominator: [c, d]
    pslq_precision_digits: 100
    pslq_tolerance: 1e-98
    pslq_success: true
  domain_metadata:
    domain_type: "Zeta3Domain1"
    convergence_prefilter_used: true
    convergence_condition: "bn_coefs[0] * 4 >= - (a_leading_coef**2)"
    an_degree: 3
    bn_degree: 6
    a_coefficient_ranges: [[0,5], [0,5], [0,5], [0,5]]
    b_coefficient_ranges: [[-10,-1]]
  neural_metadata:
    net_representation_used: true | false
    net_graph_hash: sha256 of .gml file (if used)
    threshold_logic: { threshold_value: integer, weights: [list] }
    inhibitory_neurons: [list of failure modes mapped to inhibitory synapses]
    neural_equivalence_applied: ["RELATIVE_TO_ABSOLUTE_INHIBITION",
                                 "EXTINCTION_TO_INHIBITION",
                                 "FACILITATION_TO_SPATIAL",
                                 "LEARNING_TO_CIRCLE"]
    cycles_used: integer  # if cyclic net used for over-enumeration
  massey_over_enum_strategy: "INITIAL_PERTURBATION" | "DEGREE_EXPANSION"
                               | "FAMILY_EXTENSION"  # NEW v0.6
  cross_target_relationship: [cross-target link if propagate_cross_target]  # NEW v0.6
  atp_classification: null | "ATP_BLOCKED_RATIONAL" | "ATP_INVESTIGATE_TRANSFORMATION"
                      | "ATP_BLOCKED_ALGEBRAIC"  # NEW v0.6
  verification_status: "SURVIVOR" | "SURVIVOR_STALE" | "NUMERICALLY_UNSTABLE"
                        | "SYMBOLICALLY_VERIFIED" | "KNOWN" | "RULED_OUT"
                        | "PSLQ_UNSTABLE" | "PROVEN_EXTERNALLY"  # expanded v0.6
  failure_mode: null | "ZERO_IN_AN" | "NOT_CONVERGING" | "DIVERGENT_OVER_ENUMERATION"
                | "NO_FR" | "PSLQ_NO_RELATION" | "NEURAL_REJECTION"
                | "CIRCLE_DEPTH_EXCEEDED" | "PRECISION_FAILED"  # expanded v0.6
  certification_issued: [ISO 8601 date]       # NEW v0.6
  certification_expiration: [ISO 8601 date]   # NEW v0.6
  over_enumeration_survived: 2
  seals:
    stp_seal: "sha256_hex_of_sealed_entry"
    operator_signature: "ed25519_hex"

Chain integrity: Each entry includes previous_register_hash. The hash of the
current entry is computed over the canonical JSONL serialization of the entry
(json.dumps, sort_keys=True, separators=(',',':'), UTF-8). The register is
immutable; entries are only appended.
```

---

§8.2 — CONJECTURE MAP (OUTPUT)

The final output is a Conjecture Map in Markdown format. It includes the following
sections:

```
RAMANUJAN-MCCULLOCH CONJECTURE MAP
Enumeration job: [job_hash]
Generated: [timestamp] by RMF v0.6
Search space: a ∈ [0..100], b ∈ [0..100], Phase 1 fixed-depth (10 terms),
              Phase 2 adaptive (100 digits)
Target constants: π, e

UNTESTABLE (coverage gap)
┌────────────────────────────────────────────────────────────┐
│ Claim                                │ Reason Untestable   │
├────────────────────────────────────────────────────────────┤
│ b coefficients beyond 100 not tested │ coverage gap        │
└────────────────────────────────────────────────────────────┘

SURVIVORS (tested, not refuted — not assertions of truth)
┌───────────────────────────────────────────────────────────────────┐
│ Identity                                    │ Tests Survived       │
├───────────────────────────────────────────────────────────────────┤
│ a=[1,2,3,5,8], b=[1,1,1,1,1] → π/2?        │ numeric 1e-12,       │
│                                             │ over-enumeration 2x │
└───────────────────────────────────────────────────────────────────┘

RULED OUT (refuted with cause)
┌────────────────────────────────────────────────────────────────────┐
│ Claim                       │ Ruled Out By                         │
├────────────────────────────────────────────────────────────────────┤
│ a=[0,0,0,...] → π           │ over-enumeration to 200 terms        │
│                             │ diverged to 3.15                     │
│ a=[1,1,1,...], b=[2,2,2,...]│ Phase 2 refinement: NotConverging    │
└────────────────────────────────────────────────────────────────────┘

EXTERNALLY PROVED [NEW v0.6]
┌───────────────────────────────────────────────────────────────────────┐
│ Identity            │ Proof Source          │ Receipt ID              │
├───────────────────────────────────────────────────────────────────────┤
│ [entry_id]          │ [title, DOI]          │ [PR-UUID]               │
└───────────────────────────────────────────────────────────────────────┘

STALE SURVIVORS (certification expired — re-verification required) [NEW v0.6]
┌───────────────────────────────────────────────────────────────────────┐
│ Identity            │ Certified Date        │ Expired Date            │
├───────────────────────────────────────────────────────────────────────┤
│ [entry_id]          │ [ISO 8601]            │ [ISO 8601]              │
└───────────────────────────────────────────────────────────────────────┘

COVERAGE STATEMENT
Coefficient space size (Phase 1): 100 × 100 = 10,000
Phase 1 enumerated: 10,000 (100%)
Phase 2 candidates: 127
Over-enumeration performed: a up to 200, b up to 200

ENUMERATION RUN QUALITY SCORE (ERQS) [NEW v0.6]
ERQS COMPUTATION:
  Coverage gap:            1 - (enumerated_combinations / total_search_space)
  Survivor rate:           survivors / total_phase2_candidates
  PSLQ stability rate:     stable_pslq_relations / pslq_attempts
  Over-enum survival rate: over_enum_survived / survivors_before_oe

ERQS = (1 - coverage_gap) × 0.30
     + survivor_rate × 0.20
     + pslq_stability_rate × 0.30
     + over_enum_survival_rate × 0.20

ERQS: [value in 0.0–1.0]
Interpretation:
  0.80–1.00: HIGH quality run — results reliable within declared search space
  0.60–0.79: MODERATE — coverage or PSLQ stability below target
  Below 0.60: LOW — significant gaps or instability; results are exploratory

CONVERGENCE STATISTICS
Convergent (monotonic): 42
Convergent (oscillating): 31
Non-convergent: 54
Degenerate (zero in a_n): 0

COLLISION SUMMARY [NEW v0.6]
Hash collisions detected: [N]
Deep collisions: [N]

SYMMETRY SUMMARY [NEW v0.6]
Polynomial symmetric pairs detected: [N]

NEURAL REPRESENTATION (if --neural-output)
Net graph: net_abc123.gml
Number of neurons: 10,342
Number of synapses: 124,000
TPE: [the temporal propositional expression]

PSLQ RESULTS (if FR-PSLQ mode)
Candidates refined: 127
PSLQ attempts: 127
Successful relations: 3
Failed PSLQ (no relation): 98
Unstable PSLQ (relation changed at higher precision): 26

SILHOUETTE
Of 10,000 candidates tested in Phase 1, 127 survived to Phase 2.
Of those, 3 survived all verification steps, 98 were ruled out,
and 26 were numerically unstable or known.
The silhouette is a map of the tested search space — not a proof.
```

Conjecture Map STP canonicalization procedure [NEW v0.6 — resolves F-RMF-05]:
The Conjecture Map Markdown is canonicalized for sealing as follows:
  1. Convert to UTF-8 bytes.
  2. Normalize all line endings to LF (\n).
  3. Strip trailing whitespace from every line.
  4. Remove any BOM.
  5. Strip trailing newlines from the entire document; append exactly one \n.
  6. Remove the INTEGRITY SEAL section itself (if present) before hashing —
     seal cannot include itself.
  7. Compute SHA-256 of the resulting byte sequence.
  8. Store result in the map's integrity_seal block under conjecture_map_hash.

The Conjecture Map as a whole is sealed as a single STP artifact.

---

§8.3 — FAILURE MODE TAXONOMY

Exception / Condition                 RMF Failure Mode      Logged in Registry
────────────────────────────────────────────────────────────────────────────────────
ZeroInAn                              REJECTED_DEGENERATE   failure_mode: "ZERO_IN_AN"
ZeroDivisionError in recurrence       REJECTED_DEGENERATE   failure_mode: "ZERO_DIVISION"
NotConverging after max iterations    REJECTED_NON_CONV     failure_mode: "NOT_CONVERGING"
Divergence in over-enumeration        REJECTED_DIVERGENT    failure_mode: "DIVERGENT_OVER_
                                                             ENUMERATION"
FR test fails (diff not decreasing)   REJECTED_NO_FR        failure_mode: "NO_FR"
PSLQ finds no integer relation        REJECTED_NO_PSLQ      failure_mode: "PSLQ_NO_RELATION"
PSLQ relation unstable at higher      PSLQ_UNSTABLE         verification_status:
  precision                                                  "PSLQ_UNSTABLE"
Numeric mismatch at higher precision  NUMERICALLY_UNSTABLE  verification_status:
                                                             "NUMERICALLY_UNSTABLE"
Generic inhibition in neural net      NEURAL_REJECTION      failure_mode: "NEURAL_REJECTION"
Cyclic net depth exceeds --max-cycles CIRCLE_DEPTH_EXCEEDED failure_mode: "CIRCLE_DEPTH_
                                                             EXCEEDED"
SURVIVOR_STALE fails re-verification  PRECISION_FAILED      failure_mode: "PRECISION_FAILED"
  at double precision                                        [NEW v0.6]

---

§8.4 — STP SEALING & OPERATOR IDENTITY

Every registry entry (including rejected ones) is sealed with an STP seal. The seal
covers the canonical JSONL serialisation of the entry (json.dumps, sort_keys=True,
separators=(',',':'), UTF-8). For SOVEREIGN-tier runs, the operator must provide
an Ed25519 signature over the entry hash.

The STP seal is generated using the stamp() function from the sovereign-trace
package (version FROZEN-2.0 required — see §14.13). The seal includes:

  The hash of the entry.
  A triple timestamp (Gregorian, Hebrew, Dreamspell).
  The operator's public key fingerprint.

STP version dependency [NEW v0.6]: STP FROZEN-2.0 is required for canonical seal
generation. Earlier versions have a Hebrew calendar defect (missing dehiyot
postponement rules) producing incorrect Hebrew timestamps in the triple seal. The
job spec must declare stp_version: "FROZEN-2.0". Any job specifying an earlier
version produces a STP_VERSION_WARNING and is blocked at SOVEREIGN tier.

Verification: Any party with the operator's public key can verify the seal using
verify_stamp().

---

§8.5 — FSVE SCORETENSOR INTEGRATION

Each registry entry receives an FSVE ScoreTensor. The tensor is computed as follows:

```yaml
fsve_score:
  E: 0.87    # based on numeric precision, over-enumeration depth, and convergence
             # stability
  A: 0.92    # all assumptions declared in job spec
  C: 0.65    # constraint stability: low because thresholds are [S] pending
             # calibration
  M: 0.95    # model coherence: the enumeration logic is internally consistent
  D: 0.88    # domain fit: the chosen domain is appropriate for the target constant
  Cq: 0.2   # consequence severity: low for mathematical conjectures
  validity_status: "VALID" | "DEGRADED" | "SUSPENDED"
```

The E-axis is boosted by:

  High numeric precision (stable_digits ≥ 50 adds +0.10).
  Over-enumeration survived (over_enumeration_survived ≥ 2 adds +0.10).
  Convergent type oscillating adds +0.05 (harder to detect).

FSVE E-axis ceiling [NEW v0.6]:
Boosts are capped:

  E_raw = base_E + boost_stable_digits + boost_over_enum + boost_oscillating
  E_capped = min(E_raw, 0.95)

The ceiling is 0.95, not 1.0. This is a constitutional constraint: An E-score of
1.0 would signal complete certainty. Mathematical conjectures that have not been
formally proved cannot hold at certainty 1.0 regardless of numerical precision.
The ceiling is a machine-enforceable approximation of the constitutional
non-assertion boundary.

Consumer guidance [NEW v0.6 — resolves F-RMF-28]:
Any downstream consumer of the FSVE ScoreTensor from an RMF registry entry must
display:
  "E-score reflects numerical verification strength, not mathematical proof.
   SURVIVOR status means tested-and-not-refuted, not proven. See RMF §9.3."
This guidance is not optional for SOVEREIGN-tier consumers.

The ScoreTensor is attached to the Conjecture Map and stored in the registry entry.

---

§8.6 — PRIORITY CLAIM PROTOCOL [NEW v0.6]

If a SURVIVOR identity is published independently by a third party before the
framework's registry entry is publicly disclosed, the STP seal provides a
cryptographic priority claim.

Priority claim package:
  1. The original registry entry (JSONL format).
  2. The STP seal verification record.
  3. The triple timestamp (Gregorian + Hebrew + Dreamspell) from the seal.
  4. A chain integrity proof (the append-only log entries showing the seal was
     generated at the claimed time and not retroactively inserted).

Priority dispute resolution:
  1. The operator exports the priority claim package using:
     rmf_priority_export --entry [entry_id]
  2. The package is submitted to the receiving party (journal, arXiv, or dispute
     body) as supplementary material.
  3. If the receiving party disputes the seal, an independent verifier with the
     operator's public key can verify independently.
  4. The framework does not adjudicate disputes — it provides the evidence
     package. Adjudication is external.

Constitutional requirement: The priority claim package must be self-contained —
all verification must be possible without access to the RMF system, using only
the seal, the public key, and the STP verification tool (sovereign-trace verify).

---

§9 — INTEGRATION WITH AION STACK

§9.1 — INTEGRATION WITH PDE v0.5 (PELLUCID DIAGNOSTIC ENGINE)
[Updated from PDE v0.4 in v0.5 to PDE v0.5 in v0.6]

PDE v0.5 scans any artifact — including the Conjecture Registry produced by
RMF — to identify gaps, weaknesses, and blind spots.

The Conjecture Registry JSONL file can be passed as an artifact to PDE.

PDE will apply its 12 diagnostic domains (Gaps, Vulnerabilities, Risks, Loopholes,
Weaknesses, Oversights, Failures, Blind Spots, Shortcomings, Breaches, Flaws,
Exposures) to the registry.

Typical findings from PDE on RMF output include:
  Gaps: missing over-enumeration ranges for certain coefficient families.
  Blind Spots: PSLQ tolerance not calibrated for high-degree relations.
  Oversights: FR threshold (CONVERGENCE_THRESHOLD = 0.1) not validated
  empirically.

Key differences in PDE v0.5 integration:
  — PDE v0.5 implements Cross-Domain Synthesis (§19) — the RMF Conjecture
    Registry can be scanned not only within domains but across domain boundaries.
    A finding in the Gaps domain (missing over-enumeration for MasseySeries) and
    a finding in the Vulnerabilities domain (hash collision) may compound to
    CRITICAL in cross-domain synthesis.
  — PDE v0.5's finding_hash mechanism is compatible with RMF's registry entry
    hashing. When PDE scans the RMF registry, its own findings are hashable and
    comparable across PDE versions.
  — PDE v0.5 requires pde_version in the audit trail. All PDE scans of RMF
    artifacts must declare "pde_version: 0.5" in the audit metadata.

PDE's findings are recorded in its own Findings Register and may trigger a re-run
of RMF with adjusted parameters.

Constitutional requirement: The RMF registry must be readable by PDE as a plain
text artifact. The registry's JSONL schema is published and versioned.

---

§9.2 — INTEGRATION WITH EAE v0.3 (ECHO-APOPHATIC ENGINE)

EAE treats each candidate conjecture as a claim to be negated.

For a candidate that survives RMF's verification, EAE can run an independent
falsification attempt: expand the search space further, run the FR-PSLQ enumerator
with a different PSLQ tolerance, or attempt symbolic counterexample search.

If EAE negates the claim (i.e., finds a contradiction or instability), the
candidate is moved to RULED_OUT in the registry, and the EAE elimination map is
attached as evidence.

The over-enumeration step in RMF §7.4 is already an EAE-style falsification test.
EAE integration adds an independent external layer.

Constitutional requirement: The EAE rulebase must include rules for continued
fraction convergence and PSLQ stability. These rules are maintained in
SHARED/EAE/rulebase.yaml.

---

§9.3 — INTEGRATION WITH FSVE v4.0 (FOUNDATIONAL SCORING AND VALIDATION ENGINE)

Every registry entry receives an FSVE ScoreTensor as described in §8.5.

FSVE's E-axis (Evidence Strength) is computed from numeric precision,
over-enumeration depth, and convergence stability, subject to the 0.95 ceiling
declared in §8.5.

FSVE's Cq (Consequence Severity) is set to 0.2 for mathematical conjectures (no
physical harm). This may be raised if the conjecture is later used in
safety-critical applications.

SURVIVOR ceiling interpretation guidance [NEW v0.6 — resolves F-RMF-28]:
The FSVE E-axis score in an RMF registry entry does not constitute an assertion
of mathematical truth. The E-score reflects the strength of numerical verification
evidence only. A SURVIVOR entry with E = 0.95 means: the identity has been
verified to high numeric precision, has survived over-enumeration, and no
counterexample has been found within the searched space. It does not mean: the
identity is mathematically true. Downstream systems consuming FSVE ScoreTensors
from RMF must propagate this interpretation and must display the consumer guidance
stated in §8.5. Systems that suppress or omit this guidance are in violation of
the constitutional non-assertion boundary.

The ScoreTensor is attached to the Conjecture Map and can be used by downstream
consumers to decide whether to trust the conjecture, with the interpretation above
applied.

---

§9.4 — INTEGRATION WITH STP v2.0 (SOVEREIGN TRACE PROTOCOL)
[Clarified in v0.6: version dependency and Hebrew calendar fix declared]

Every registry entry is sealed with an STP seal, as described in §8.4.

The seal covers the canonical JSONL of the entry, including all metadata
(coefficients, verification results, failure modes, domain metadata, neural
metadata).

The seal is generated using the stamp() function from the sovereign-trace package
(FROZEN-2.0 required).

The sealed registry can be verified independently by any party with access to the
public key of the operator.

The Conjecture Map as a whole can also be sealed as a single STP artifact.

STP version requirement [NEW v0.6]: The framework explicitly declares a dependency
on STP FROZEN-2.0. Older versions have a Hebrew calendar defect. See §8.4 and
§14.13 for full detail.

---

§9.5 — INTEGRATION WITH CAL v0.3 (CODE-AS-LANGUAGE)

All RMF code (enumerators, domain classes, utility functions, net builder) is
subject to CAL v0.3 governance.

Each Python file contains a PRAXIS footer with FTT pre-check annotations.

The abstraction bargain (CAL FTT-14) is declared: the framework discards
floating-point rounding errors, thread scheduling non-determinism, exact
convergence guarantees, and the continuous time of neural activity. These discarded
properties generate failure classes (numerical instability, non-deterministic PSLQ
results) documented in §14.

Complexity annotations (CAL FTT-07) are present for all O(D × V × A) loops.

CAL's error-control integrity checks (FTT-ECI-01 through FTT-ECI-10) are applied
to the registry write path: each entry has a checksum, the log is append-only, and
a syndrome check runs before each write.

---

§9.6 — INTEGRATION WITH THE HOUSE CONSTITUTION AND LAW ENFORCEMENT

The framework operates under the AION House Constitution v1.3.

Law 2 (Honesty & Boundaries): RMF never asserts a conjecture as true. The
Conjecture Map uses "SURVIVOR" (tested, not refuted) — never "PROVEN" or "TRUE".

Law 5 (AI Transparency): The Conjecture Registry is fully auditable. Every output
carries a cryptographic provenance chain.

Law 6 (Anti-Weaponisation): RMF does not generate conjectures designed to cause
harm. The PSLQ reconstruction is limited to mathematical constants; no engineering
or biological targets are permitted without explicit override.

---

§9.7 — INTEGRATION WITH SBUP BUILD PROTOCOL

RMF v0.6 is governed by SBUP v1.1.0.

The specification is a single, non-compressed Markdown document (this document is
the canonical, standalone version).

Every code change to the enumerators or domain classes requires a Pre-Action
Inventory and Code Change Inventory approved by the architect.

The --dry-run flag is a standing order for all enumerators and verification scripts.

---

§10 — SELF-APPLICATION ROADMAP

RMF v0.5 did not implement self-application. v0.6 specifies the acceptance criteria
for self-application (§10.1) and mandates the first real enumeration run before v0.7.
The full implementation remains a v0.6 operational milestone.

Self-application features — status as of v0.6:

Registry Scanner — A module that reads the Conjecture Registry (JSONL) and runs
PDE v0.5 against it as an artifact. The scanner will apply all 12 PDE domains to
the registry, looking for:
  — Missing over-enumeration ranges for certain coefficient families.
  — PSLQ tolerances that are too loose, leading to false positives.
  — FR threshold (CONVERGENCE_THRESHOLD = 0.1) that has not been empirically
    calibrated.
  — Domain convergence pre-filters that are too aggressive, filtering out valid
    but slow-converging CFs.
  — Neural net representations that violate the equivalence theorems (e.g.,
    missing inhibitory synapses).
  Status: SPECIFIED — not yet implemented.

Findings Register — The scanner will produce a PDE v0.5-compatible Findings
Register, listing each gap as a finding with severity, location (registry entry ID),
and falsification condition.
  Status: SPECIFIED — dependent on Registry Scanner implementation.

Automated Remediation — For findings that can be fixed automatically (e.g.,
increasing over-enumeration ranges, adjusting PSLQ tolerance based on empirical
data, adding missing inhibitory synapses), the framework will produce a suggested
remediation script.
  Status: SPECIFIED — dependent on Findings Register.

Self-Application Report — The final output will contain: the Findings Register from
scanning the registry; a resolution log showing which findings were fixed, deferred,
or accepted as risks; and a new NBP entry for the claim that "RMF v0.6's
self-application caught all structural gaps in v0.5."
  Status: SPECIFIED — dependent on Automated Remediation.

Stopping condition: Self-application stops after one complete cycle
(scan → fix → re-scan). Infinite regress is prevented by the explicit version
boundary.

Constitutional requirement: Before RMF v0.7 is released, the self-application
scanner must be run on a real or synthetic RMF Conjecture Registry. The results
must be included in the v0.7 specification as a new section (§0.5).

---

§10.1 — v0.6 SELF-APPLICATION ACCEPTANCE CRITERIA [NEW v0.6]

The self-application implementation in v0.6 is accepted if and only if:
  1. The Registry Scanner runs PDE v0.5 (not v0.4) on a real RMF Conjecture
     Registry JSONL.
  2. The scanner produces a Findings Register with at minimum: domain coverage
     across all 12 PDE domains, at least 1 finding per domain (or explicit
     DOMAIN_CLEAR notation).
  3. At least 3 findings are of MEDIUM or higher severity — a scanner that finds
     nothing suspicious has likely not run correctly.
  4. At least 1 finding triggers an Automated Remediation suggestion.
  5. The Self-Application Report is sealed with an STP seal and appended to the
     v0.6 specification as §0.5.
  6. NBP-RMF-17 provides the falsification condition.

FIRST ENUMERATION RUN TARGET [NEW v0.6 — operational priority]:
Per the ACH-AO finding: the primary strategic risk is that the framework continues
accumulating theoretical sophistication while no real enumeration job has ever
been run.

v0.6 mandatory empirical milestone: At least one real enumeration run must be
completed before v0.7 is written. The run must:
  1. Target at least one KIC-verified identity (for calibration).
  2. Produce at least one real Conjecture Registry entry.
  3. Validate or falsify at least one NBP entry (NBP-RMF-01 through NBP-RMF-10
     are the priority candidates).
  4. Report the ERQS for the run.
  5. Be sealed with STP and appended to the v0.7 changelog as FIRST_RUN_RESULT.

No further theoretical additions to the neural layer are permitted in v0.7 until
the first enumeration run is complete. This is an architect-declared constraint.

---

§11 — NBP ENTRIES (NASCENT BOUNDARY PROTOCOL)

All claims are tagged [S] (Strategic) until calibrated by empirical FCL data. No
claim is presented as proven. Each has a falsification condition that, if met,
triggers a revision of the framework. Claims marked [NEW v0.5] were introduced in
v0.5. Claims marked [NEW v0.6] are introduced in v0.6.

NBP-RMF-01 — Fixed-depth enumeration adequacy
Claim: Fixed-depth enumeration with max_terms=10 catches ≥95% of convergent
continued fractions that have closed forms within the searched coefficient ranges.
Falsification: A controlled test of 100 known convergent CFs (with known closed
forms) shows that ≥10% require more than 10 terms to converge within 1e-12
absolute error.

NBP-RMF-02 — Adaptive-depth burst number optimality
Claim: The default burst number burst_number=7 is optimal for detecting oscillating
convergence across a wide range of CF types.
Falsification: A systematic sweep of burst_number (5, 7, 9, 11) over 100
oscillating CFs (e.g., those with alternating signs) shows that another burst_number
yields significantly faster convergence detection (measured in iterations to stable
value) with a p-value <0.05.

NBP-RMF-03 — Two-phase protocol efficiency gain
Claim: The two-phase protocol (coarse sweep then refinement) reduces total
computation time by ≥80% compared to running the full adaptive-depth enumerator
on the entire search space.
Falsification: Benchmark on a representative search space (10,000 coefficient
combinations, 10 target constants) shows time reduction <50%.

NBP-RMF-04 — RAM estimate accuracy
Claim: The calculate_RAM_usage function estimates peak RAM within ±20% of actual
usage for the fixed-depth enumerator.
Falsification: Ten enumeration jobs of varying sizes (100 to 100,000 coefficient
combinations) show actual peak RAM exceeds estimate by >20% in ≥3 cases, or falls
below estimate by >20% in ≥3 cases.

NBP-RMF-05 — Over-enumeration falsification effectiveness
Claim: Over-enumeration to double the search space falsifies ≥90% of false
positive candidates that survive Phase 2.
Falsification: A controlled experiment with 100 injected false positives
(constructed to pass Phase 2 within the original ranges but diverge in expanded
ranges) shows that <90% are caught within 2× expansion.

NBP-RMF-06 — FR heuristic sensitivity and specificity
Claim: The FR heuristic with CONVERGENCE_THRESHOLD=0.1 correctly identifies ≥80%
of CFs that have closed forms (sensitivity) and has a false positive rate ≤20%
(specificity).
Falsification: A test set of 500 CFs (50 known closed-form, 450 random
non-closed-form) shows sensitivity <80% or false positive rate >20%.

NBP-RMF-07 — PSLQ tolerance sufficiency
Claim: The PSLQ tolerance formula 10^(2 - precision) is sufficient to avoid false
positive relations for precision ≥100 digits.
Falsification: A test set of 100 random values not related to the constants yields
a PSLQ relation in ≥5% of cases.

NBP-RMF-08 — Efficient enumerator equivalence
Claim: The EfficientGCFEnumerator with phase1_terms=30 and phase2_terms=1000
achieves the same discovery rate as the fixed-depth enumerator with max_terms=10
for well-behaved CFs.
Falsification: A test of 10,000 well-behaved coefficient pairs (e.g., those with
monotonic convergence) shows a statistically significant difference in discovery
rate (≥5% difference) at a significance level of 0.05.

NBP-RMF-09 — Abstract enumerator contract sufficiency
Claim: The abstract enumerator contract (AbstractGCFEnumerator) is sufficient to
support all existing enumerators (Fixed-Depth, Adaptive-Depth, Efficient, FR-PSLQ)
without requiring modifications to the base class.
Falsification: Adding a new enumerator that requires changes to the abstract base
class (not merely overriding methods) — for example, a new method that must be
called by the base class full_execution — is considered a falsification.

NBP-RMF-10 — Zeta3Domain1 convergence filter effectiveness
Claim: check_for_convergence in the Zeta3Domain1 filters out ≥90% of
non-convergent coefficient combinations without filtering out any convergent ones.
Falsification: A test of 10,000 random coefficient pairs (from the defined ranges)
shows a false-positive rate (filtering a convergent pair) >5%, or a true-positive
rate (filtering a non-convergent pair) <85%.

NBP-RMF-11 — Output format faithfulness
Claim: The LaTeX and Unicode output formats are sufficiently faithful to the
internal representation that a human reader can reconstruct the exact conjectures
without ambiguity.
Falsification: A blinded test of 50 generated conjectures (25 in LaTeX, 25 in
Unicode) shows that ≥5% cannot be uniquely reconstructed from the printed output.

NBP-RMF-12 — STP seal integrity
Claim: The STP seal applied to each registry entry provides cryptographic integrity
such that any alteration to the entry (including whitespace or comment changes)
breaks the seal and is detectable.
Falsification: A controlled test modifies 100 randomly selected registry entries in
a single character each (including whitespace) and finds that ≥5% of the modified
entries still verify against the original seal.

NBP-RMF-13 — Neural representation equivalence [NEW v0.5]
Claim: For any enumeration job that terminates (i.e., has finite coefficient ranges
and bounded precision), the set of survivors computed by the standard enumerator is
exactly the set of input neurons that fire in the corresponding McCulloch-Pitts net
constructed by §6.1–§6.3.
Falsification: Run 100 enumeration jobs (varying domains and parameter ranges) in
both standard and neural mode. If the survivors differ in ≥2% of the jobs, the
claim is falsified.

NBP-RMF-14 — Inhibition as rejection completeness [NEW v0.5]
Claim: Every failure mode in the Failure Mode Taxonomy (§8.3) can be modelled as
an inhibitory synapse in the neural representation without changing the set of
survivors.
Falsification: For each failure mode, construct a candidate that triggers that
failure mode in the standard enumerator. Show that in the neural representation,
the corresponding inhibitory neuron either (a) does not fire, or (b) fires but does
not prevent the output neuron from firing. A single counterexample falsifies the
claim for that failure mode.

NBP-RMF-15 — Cyclic net over-enumeration equivalence [NEW v0.5]
Claim: Over-enumeration by a factor of 2 using the cyclic net of §6.4 produces
exactly the same set of survivors as re-running the standard enumerator with double
the coefficient ranges.
Falsification: Run 100 enumeration jobs with over-enumeration factor 2 using both
methods. If the survivors differ in ≥5% of the jobs, the claim is falsified.

NBP-RMF-16 — Equivalence theorem applicability [NEW v0.5]
Claim: The McCulloch-Pitts equivalence theorems (relative/absolute inhibition,
extinction, facilitation, learning) as applied in §5.5 preserve the set of
survivors up to a bounded time shift.
Falsification: For each equivalence theorem, construct a concrete enumeration job
where applying the theorem changes the set of survivors (not just the time at which
they appear). A single counterexample falsifies that theorem's applicability to RMF.

NBP-RMF-17 — Self-Application Scanner Completeness [NEW v0.6]
Claim: The v0.6 Registry Scanner catches ≥80% of structural gaps in a synthetic
test registry designed to contain 10 known gap types.
Falsification: Build a synthetic registry with 10 deliberately injected gaps
(missing over-enumeration, missing MasseySeries canon, hash collision undetected,
etc.). Run the scanner. If it catches <8 of 10 gaps, the scanner is insufficient.

NBP-RMF-18 — JSONL Registry Canonical Hashing Stability [NEW v0.6]
Claim: The JSONL canonical serialization (json.dumps, sort_keys=True,
separators=(',',':'), UTF-8) produces identical byte sequences for the same logical
registry entry regardless of Python version, platform, or JSON library version used
(within CPython 3.10+).
Falsification: Generate the same registry entry on three different platforms
(Linux, macOS, Windows). If SHA-256 hashes differ, the canonicalization is
platform-dependent and the seal is broken.

NBP-RMF-19 — MasseySeries Over-Enumeration Coverage [NEW v0.6]
Claim: Strategy 2 (INITIAL_PERTURBATION with ±1 on each initial value) falsifies
≥70% of false positives that are artifacts of the specific initial condition choice
rather than genuine identities.
Falsification: Inject 50 synthetic CF identities that are numerical coincidences
only for the exact given initial conditions. Run INITIAL_PERTURBATION. If <35 are
caught, the strategy is insufficient.

NBP-RMF-20 — ERQS Predictive Power [NEW v0.6]
Claim: A run with ERQS ≥ 0.75 produces a survivor set that is ≥85% stable under
re-verification at double precision.
Falsification: Run 10 enumeration jobs. For those with ERQS ≥ 0.75, measure what
proportion of survivors pass double-precision re-verification. If <85%, ERQS is not
predictive of result quality.

NBP-RMF-21 — ATP Weird-Stuff Resolution [NEW v0.6]
Claim: The weird_stuff['one'] identity (LHS = -1.0, a_massey identical to pi5) has
a provable structural relationship to KIC-π-03 — specifically that shifting the b_n
initial conditions of pi5 by one step changes the CF value by a closed-form
expression involving π.
Falsification: Compute the CF value of weird_stuff['one'] to 50-digit precision and
compute the CF value of KIC-π-03 to 50-digit precision. If no closed-form
relationship (expressible as a rational linear combination of 1, 1/π, and integers)
connects them, the hypothesis is falsified.

---

§12 — FORGE CERTIFICATION RECORD

FORGE Gate Enforcement [NEW v0.6]:
Before any SOVEREIGN-tier enumeration job begins, the framework checks:
```python
def check_forge_gate():
    forge_status = load_forge_status()  # reads from SHARED/RMF/FORGE_STATUS
    if forge_status != "INSTALLED":
        raise FORGEGateError(
            f"SOVEREIGN-tier deployment blocked. FORGE status: {forge_status}. "
            f"FORGE review required before proceeding. See §12."
        )
```

The FORGE_STATUS file is written by the FORGE council process after the INSTALL
verdict is issued. It contains:
```yaml
forge_status: INSTALLED | PENDING | CONDITIONAL | FAILED
forge_version: "2.1"
council_verdict_date: [ISO 8601]
unresolved_findings: 0  # must be 0 for INSTALLED
council_chair: [identifier]
verdict_seal: [STP seal of this record]
```

QUICK and FULL tier runs are not blocked by the FORGE gate.
Only SOVEREIGN-tier runs require INSTALLED FORGE status.
This is a behavioral gate, not an honor system.

```
═══════════════════════════════════════════════════════════════════════════
FORGE CERTIFICATION RECORD — RAMANUJAN-MCCULLOCH FRAMEWORK v0.6
Tier: STANDARD FORGE (pending full adversarial review)
Artifact Type: Framework Specification
Watch Axes: A · M · C · E
Session: ALBEDO · May 21, 2026
─────────────────────────────────────────────────────────────────────────
FINDINGS RESOLVED: 29 (v0.6 changelog — see header table)

Council findings to be determined after full adversarial review.
Expected focus areas:
- Correctness of MasseySeries expansion and canonical serialization
- Completeness of KIC v0.1 population (30 identities)
- JSONL registry canonicalization across platforms (see NBP-RMF-18)
- ATP protocol coverage for all anomalous target categories
- First real enumeration run results (§10.1 milestone — pre-run at time of
  this specification)
- rmf_net_builder specification completeness (GML canonicalization, §6.1)

Council Verdict: PENDING
─────────────────────────────────────────────────────────────────────────
NEXT ACTION: Submit specification to FORGE v2.1 STANDARD council via the
Polymath Council process (5 roles: SA, EL, CP, CL, DT). After resolving
findings, tag as v0.6.1 or v0.7 accordingly.

Constitutional requirement: Before any SOVEREIGN-tier deployment of RMF code
(including the neural net builder), this specification must pass a full
FORGE v2.1 STANDARD review with zero unresolved CRITICAL or HIGH findings,
and the council must issue an INSTALL verdict.
═══════════════════════════════════════════════════════════════════════════
```

---

§13 — VERSION HISTORY

Version   Date          Changes
─────────────────────────────────────────────────────────────────────────────────
v0.2      2026-05-21    Initial specification after reverse-engineering
                        ParallelGCFEnumerator and RelativeGCFEnumerator. Two
                        enumerators (fixed-depth, adaptive-depth). Two-phase
                        protocol. Convergence monitoring. Failure mode taxonomy.

v0.3      2026-05-21    Added EfficientGCFEnumerator (direct recurrence with
                        caching). Added FR-PSLQ enumerator (Factorial Reduction
                        heuristic, PSLQ integer relation reconstruction). Extended
                        failure modes. Added FR and PSLQ metadata to registry.
                        Added NBP entries 06–08.

v0.4      2026-05-21    Added AbstractGCFEnumerator base class defining the
                        enumerator contract. Added pluggable coefficient domain
                        layer (CartesianProductPolyDomain, Zeta3Domain1 as
                        example). Added convergence pre-filter
                        (check_for_convergence). Extended registry with domain
                        metadata. Added LaTeX/Unicode output formatting (via
                        base class). Added NBP entries 09–12.

v0.5      2026-05-21    Major addition: McCulloch-Pitts Neural Logic Layer (§5).
                        New sections: Neural Propositional Logic, Temporal
                        Propositional Expressions, Nets Without/With Circles,
                        Equivalence Theorems, Realizability. Fused enumeration:
                        Mapping coefficients to neurons, threshold logic as
                        coefficient filter, inhibition as rejection, cyclic nets
                        for recursive enumeration (§6). Extended registry with
                        neural_metadata block. Extended Conjecture Map with neural
                        representation output. Added NBP entries 13–16. Added
                        neural-derived failure modes (NEURAL_REJECTION,
                        CIRCLE_DEPTH_EXCEEDED). Extended Declared Limitations with
                        neural-layer limitations (14.7–14.10). All content from
                        v0.4 carried forward explicitly (no compression, no
                        references).

v0.6      2026-05-21    29 PDE v0.5 + SAR v0.2 findings addressed. Major
                        additions: MasseySeries Domain Type (§4.5, P14); Caching
                        Layer renumbered to §4.8; Known-Identity Catalog KIC v0.1
                        — 30 identities, 6 families (§7.3.1); Anomalous Target
                        Protocol (§7.6); Survivor Certification Expiration (§7.7);
                        External Proof Receipt Protocol (§7.8); Priority Claim
                        Protocol (§8.6); FSVE E-axis ceiling at 0.95 (§8.5);
                        SURVIVOR ceiling guidance (§9.3); Hash Collision Detection
                        (§4.6); Algebraic Target Guard (§4.6); ERQS run quality
                        score (§8.2); Polynomial Symmetry Detection (§5.8); GML
                        canonicalization (§6.1); Cross-Target Constraint Note
                        (§6.1); JSONL registry format (§8.1); FORGE gate
                        enforcement (§12); PDE updated to v0.5 (§9.1); Conjecture
                        Map STP canonicalization (§8.2); Cyclic net
                        representational clarification (§5.4); neural_equivalence_
                        applied field unification (§5.5, §8.1); rmf_net_builder
                        downgraded to CONSTITUTIONAL_RECOMMENDED for v0.6 (§5.6);
                        §10 body updated to reflect v0.6 status; §10.1 acceptance
                        criteria and first-run mandate; NBP entries 17–21;
                        Declared Limitations 14.11–14.13; STP FROZEN-2.0
                        dependency declared (§8.4, §14.13). All v0.5 content
                        carried forward without compression.

---

§14 — DECLARED LIMITATIONS

The following limitations are declared openly. They are not gaps to be hidden; they
are architectural decisions with documented workarounds or future remediation plans.

14.1 — Symbolic verification is a stub
Limitation: The symbolic verification module (using SymPy to check closed forms) is
not implemented in v0.6. All verification is numeric.
Impact: Conjectures that are numerically correct but symbolically reducible to
trivial identities (e.g., π = π) may still be reported as novel.
Mitigation: The known-identity database (populated via KIC v0.1) can flag many such
cases. Symbolic verification is deferred to v0.7.

14.2 — Known-identity database is initially seeded with KIC v0.1 only
Limitation: The SQLite database now has 30 KIC-verified identities as seed
population. However, the full OEIS continued fraction entry set has not been
imported.
Impact: Enumeration runs targeting constants outside the six KIC families may
still report known identities as novel.
Mitigation: A seed script is provided to import OEIS continued fraction entries.
KIC v0.2 (planned for v0.7) will expand coverage.

14.3 — Self-application not yet implemented
Limitation: RMF cannot yet audit its own output or detect gaps in its own
verification layer. The acceptance criteria are specified (§10.1) but
implementation is incomplete.
Impact: The framework's calibration (NBP entries) remains [S] (Strategic)
indefinitely until self-application runs.
Mitigation: The v0.6 mandate requires self-application before v0.7 is released.
External auditing (PDE v0.5, EAE, FORGE) must be used until then.

14.4 — FR threshold and burst number are provisional
Limitation: The FR heuristic's CONVERGENCE_THRESHOLD = 0.1 and burst_number = 200
are chosen by analogy with published results, not empirically calibrated.
Impact: The FR test may have higher false positive or false negative rates than
claimed in NBP-RMF-06.
Mitigation: NBP-RMF-06 provides a falsification condition. When FCL data is
available (after the first real enumeration run), the thresholds will be
recalibrated.

14.5 — PSLQ tolerance formula is provisional
Limitation: The PSLQ tolerance 10^(2 - precision) is a heuristic. It may be too
loose (producing false positives) or too tight (missing genuine relations).
Impact: Some conjectures may be incorrectly classified as SURVIVOR or RULED_OUT.
Mitigation: NBP-RMF-07 provides a falsification condition. The verification layer
re-runs PSLQ at higher precision to catch false positives. Future versions will
allow user-defined tolerance.

14.6 — Domain convergence pre-filter may be over-aggressive
Limitation: The Zeta3Domain1's check_for_convergence condition
(bn_coefs[0] * 4 >= - (a_leading_coef**2)) is a sufficient condition for
convergence, not a necessary one. Some convergent CFs may be filtered out.
Impact: The search space is reduced, but some valid conjectures may be missed.
Mitigation: The filter can be disabled with --no-convergence-filter. The number of
filtered pairs is reported in the coverage statement.

14.7 — Neural representation is not yet optimised for large domains
Limitation: The mapping of coefficient combinations to neurons (§6.1) creates one
neuron per combination. For ranges of 1000×1000, the net would have 1,000,000
neurons — likely infeasible on current hardware.
Impact: The neural representation is primarily a theoretical tool for small to
medium search spaces.
Mitigation: The neural output is optional. For large spaces, use the standard
enumerators. A future version may implement sparse or modular neural
representations.

14.8 — The equivalence theorems are not automatically applied
Limitation: The framework does not automatically transform one enumeration strategy
into another using the equivalence theorems of §5.5. The operator must manually
choose which equivalence to apply (if any).
Impact: The full power of the McCulloch-Pitts framework is not yet exploited for
performance optimisation.
Mitigation: A tool (rmf_equivalence) was planned for v0.6 but is explicitly
deferred to v0.7 due to prioritisation of the MasseySeries layer and KIC
population. The theorems are fully documented in §5.5. The tool specification will
be written in v0.7. Limitation 14.8 remains open.

14.9 — Cyclic net over-enumeration may loop indefinitely if misconfigured
Limitation: If --max-cycles is not set, a cyclic net for over-enumeration could,
in principle, run forever.
Impact: Unbounded loops violate operational boundedness and could hang the process.
Mitigation: The framework enforces a default --max-cycles=5 for SOVEREIGN-tier
runs. The user may increase it, but must provide a justification in the job spec.

14.10 — No built-in support for real-time progress streaming in neural mode
Limitation: Progress output is printed to stdout at fixed intervals. There is no
machine-readable progress feed for CI/CD integration when using the neural
representation.
Impact: Automated pipelines cannot easily monitor enumeration progress.
Mitigation: A --progress-json flag will be added in v0.7 to output progress as
JSON lines to a separate file, regardless of enumeration mode. (Deferred from v0.6
due to prioritisation of MasseySeries and KIC work.)

14.11 — Lambda-form coefficient domains require LFSR extraction before MasseySeries
         storage [NEW v0.6]
Limitation: Several KIC entries (zeta2_1, zeta2_2, Catalan family) define a_n and
b_n as lambda functions (polynomial formulas) rather than MasseySeries recurrences.
The current framework cannot automatically extract the LFSR representation from a
polynomial formula.
Impact: These identities are stored with lambda-form notation in the KIC, not as
MasseySeries. The compact canonical representation is unavailable.
Mitigation: Apply the Berlekamp-Massey algorithm to the first N terms of each
lambda-form series to extract the shortest LFSR. Tool: rmf_massey_extract (planned
for v0.7). Until then, lambda-form entries carry a MASSEY_PENDING flag.

14.12 — Cross-target algebraic constraint propagation is advisory only [NEW v0.6]
Limitation: The KIC documents that all pi_cf LHS values are rational multiples of
1/π. The framework does not automatically propagate constraints from one target to
another during enumeration.
Impact: An enumeration discovering a new identity for 4/π and a separate run
targeting 8/π may not recognize that the two identities are algebraically equivalent
transformations of each other.
Mitigation: The KIC cross-target constraint note flags related families. Automatic
propagation is a v0.7 roadmap item.

14.13 — STP version dependency — FROZEN-2.0 required [NEW v0.6]
The STP seal uses sovereign-trace package FROZEN-2.0. Earlier versions have a
Hebrew calendar defect (missing dehiyot postponement rules) producing incorrect
Hebrew timestamps in the triple seal. Jobs run with earlier STP versions carry
incorrect timestamp components in one of the three calendars.
Mitigation: The job spec must declare stp_version: "FROZEN-2.0". Any job
specifying an earlier version produces a STP_VERSION_WARNING and is blocked at
SOVEREIGN tier.

---

§15 — APPENDICES

Appendix A — Worked Example: Heat Illusion Net (McCulloch-Pitts 1943,
              reconstructed in RMF)

The classic heat illusion example from the 1943 paper is reproduced here as a
demonstration of the neural representation.

Problem: A cold object held to the skin for a short time produces a sensation of
heat; held longer, only cold is felt.

Neural formulation:
  N1 – heat receptor.
  N2 – cold receptor.
  N3 – heat sensation neuron.
  N4 – cold sensation neuron.

The required temporal propositional expressions (from McCulloch-Pitts):

  N3(t) ≡ N1(t-1) ∨ ( N2(t-3) ∧ ¬N2(t-2) )
  N4(t) ≡ N2(t-2) ∧ N2(t-1)

Construction: Using the method of Theorem II, the net is built from delay lines
(Fig. 1a) and logical gates (Fig. 1b-d). The RMF neural representation of the same
problem would map each coefficient combination (here, each receptor firing pattern)
to a neuron, and the output neurons N3 and N4 correspond to the survivors.

This example illustrates the claim that the neural representation is isomorphic to
the standard enumeration — the set of input patterns that make N3 fire is exactly
the set of coefficient pairs that would survive Phase 1 of a standard enumerator
searching for that logical relation.

Validation status caveat [NEW v0.6]: This example is a pedagogical illustration of
the structural analogy between McCulloch-Pitts nets and CF enumeration. It is not
an empirical proof of isomorphism. The actual validation of the neural representation
requires: (1) running a fixed-depth enumeration on the KIC-verified identities,
(2) constructing the corresponding McCulloch-Pitts net using rmf_net_builder,
(3) verifying that the set of firing neurons exactly matches the survivor set.
This validation is scheduled as part of the first real enumeration run (§10.1
milestone). Until completed, the isomorphism claim carries NBP-RMF-14 status: [S].

---

Appendix B — TPE-to-Net Construction Algorithm (McCulloch-Pitts Theorem II)

Given a TPE S, the following recursive construction produces a net of order zero:

  If S is p(z1), use a single neuron whose afferent is the peripheral input p.

  If S is S S1, use a delay line of one synapse (Fig. 1a) from the net for S1.

  If S is S1 ∨ S2, combine the nets for S1 and S2 via a disjunction gate
  (Fig. 1b): a neuron with threshold 1 and excitatory synapses from the outputs
  of the two sub-nets.

  If S is S1 ∧ S2, combine via a conjunction gate (Fig. 1c): a neuron with
  threshold 2 (or the number of inputs) and excitatory synapses from the two
  sub-nets.

  If S is S1 ∧ ¬S2, combine via a conjoined negation gate (Fig. 1d): a neuron
  with threshold 1, an excitatory synapse from the output of S1, and an
  inhibitory synapse from the output of S2.

The net's time depth is the maximum nesting depth of S operators. This construction
is effective and yields a net with at most 2 * size(S) neurons.

Constitutional requirement: RMF's rmf_net_builder (CONSTITUTIONAL_RECOMMENDED for
v0.6; CONSTITUTIONAL_REQUIRED from v0.7) will implement this algorithm to convert
any TPE produced by the enumeration into a GML file conforming to the canonical
format specified in §6.1.

---

Appendix C — Glossary of RMF Terms

Term                           Definition
────────────────────────────────────────────────────────────────────────────────
Adaptive-depth enumerator      Enumerator that computes convergents in bursts
                               until the value stabilises or non-convergence is
                               detected.

Coefficient domain             A class that defines the shape of the continued
                               fraction (polynomials, ranges, iterators,
                               convergence filter).

Conjecture Map                 Output document listing survivors, ruled-out
                               candidates, coverage, ERQS, and (optionally)
                               neural representation.

Conjecture Registry            Append-only JSONL log of every candidate that
                               enters Phase 2, with full metadata and STP seals.

Cyclic net                     A McCulloch-Pitts net containing at least one
                               directed cycle.

Efficient enumerator           Enumerator that caches one dimension's series and
                               uses direct recurrence (no numpy).

ERQS                           Enumeration Run Quality Score — composite metric:
                               (1-coverage_gap)×0.30 + survivor_rate×0.20 +
                               pslq_stability_rate×0.30 +
                               over_enum_survival_rate×0.20.

Factorial Reduction (FR)       Heuristic that measures super-exponential GCD
                               growth to identify CFs likely to have closed forms.

Fixed-depth enumerator         Enumerator that computes a fixed number of
                               convergent terms using numpy vectorisation and
                               chunking.

FR-PSLQ enumerator             Enumerator that first tests for FR, then refines
                               survivors, then runs PSLQ to find integer
                               relations.

Inhibitory synapse             In the neural representation, a synapse that
                               absolutely prevents the postsynaptic neuron from
                               firing.

KIC                            Known-Identity Catalog — the seed population of
                               the Known-Identity Database (§7.3.1), containing
                               30 identities across 6 constant families in v0.1.

MasseySeries                   A compact representation of an infinite coefficient
                               sequence via LFSR: (shift_reg, initials) pair.

Neural representation          Mapping of an enumeration job to a McCulloch-Pitts
                               net, where coefficient combinations are input
                               neurons and survivors are output neurons.

Order of a net                 Cardinality of a minimal cyclic set (removing these
                               neurons makes the net acyclic).

Over-enumeration               Re-running the enumeration with doubled coefficient
                               ranges (for polynomial domains) or with MasseySeries
                               expansion strategies (§7.4).

PSLQ                           Integer relation algorithm that finds coefficients
                               (a,b,c,d) such that (a + b*const)/(c + d*const)
                               = val.

SURVIVOR                       A candidate that has passed all verification steps
                               — tested and not refuted. Not an assertion of
                               mathematical truth.

SURVIVOR_STALE                 A SURVIVOR entry whose certification_expiration
                               date has passed. Requires re-verification before
                               the status can be renewed.

Temporal Propositional         A logical expression with time shift operator S,
Expression (TPE)               used to describe the behaviour of a net without
                               circles.

Threshold neuron               In the neural representation, a neuron whose firing
                               indicates that a candidate passes Phase 1.

---

Appendix D — MasseySeries Quick Reference [NEW v0.6]
[Previously designated Appendix F in the v0.6 changelog document. Renumbered to
Appendix D: no Appendix D or E existed in v0.5; the next appendix after C is D.]

All KIC identities by constant family with MasseySeries compact form:

π family — all LHS are rational × (1/π):
  pi1:  a=[1,-2,1]/[1,3]       b=[1,-3,3,-1]/[1,4,9]        → LHS=4/π
  pi4:  a=[1,-2,1]/[-2,-6]     b=[1,-3,3,-1]/[4,16,36]      → LHS=-8/π
  pi5:  a=[1,-2,1]/[-4,-7]     b=[1,-3,3,-1]/[-2,-9,-20]    → LHS=1+4/(π-4)
  pi6:  a=[1,-2,1]/[3,6]       b=[1,-3,3,-1]/[-1,-6,-15]    → LHS=4/(3π-8)
  pi7:  a=[1,-2,1]/[0,3]       b=[1,-3,3,-1]/[1,-2,-9]      → LHS=2/(π+2)
  pi8:  a=[1,-2,1]/[1,4]       b=[1,-3,3,-1]/[1,-2,-9]      → LHS=4/π [variant]
  pi9:  a=[1,-2,1]/[-3,-5]     b=[1,-3,3,-1]/[3,8,15]       → LHS=4/(2-π)

e family:
  e1:   a=[1,0,0,-1,0,0,-1,0,0,1]/[3,1,3,1,1,1,3,3]  b=[1,-1]/[1]  → LHS=e/(e-2)
  e2:   a=[1,-2,1]/[4,5]       b=[1,-2,1]/[-1,-2]           → LHS=e/(e-2) [variant]
  e3:   a=[1,-2,1]/[3,4]       b=[1,-2,1]/[-1,-2]           → LHS=e
  e4:   a=[1,0,0,-2,0,0,1]/[1,1,2,1,1]  b=[1,-1]/[1]        → LHS=e-1
  e5:   a=[1,-3,3,-1]/[11,29]  b=[1,-3,3,-1]/[-10,-28]      → LHS=3/(3-e) [FAST]
  e6:   a=[1,-2,1]/[2,6]       b=[1,-1]/[1]                  → LHS=(1+e)/(e-1)

weird:  a=[1,-2,1]/[-4,-7]     b=[1,-3,3,-1]/[-9,-20,-35]   → LHS=-1.0 [ATP]

ζ(2) family — [see KIC §7.3.1 for full entries]
ζ(3) family — [see KIC §7.3.1 for full entries]
Catalan family — [lambda-form; MASSEY_PENDING]

---

§16 — INTEGRITY SEAL

Seal calculation procedure (from v0.5 — unchanged):
  1. Concatenate all sections in order.
  2. Normalise line endings to LF (\n).
  3. Strip trailing whitespace from every line.
  4. Remove the BOM if present.
  5. Strip trailing newlines from the entire document, then append exactly one \n.
  6. Compute SHA-256 of the resulting byte string.

STP version dependency [NEW v0.6]: STP FROZEN-2.0 is required for canonical seal
generation. See §8.4 and §14.13.

v0.6 Specific: The integrity seal must be computed after the first real enumeration
run results are appended (§10.1 milestone). A pre-run seal is PROVISIONAL until
that milestone.

```yaml
integrity_seal:
  specification_version: "0.6"
  hash_algorithm: "SHA-256"
  stp_version: "FROZEN-2.0"
  canonicalization: "json_sorted_utf8_lf_normalized"
  sha256_lock: "PENDING — to be computed after first real enumeration run appended"
  status: PROVISIONAL
  part1_hash: "sha256_of_part1_as_standalone"  # retained from v0.5 procedure
  concatenated_hash: "sha256_of_full_document"
```

The architect must compute the final hash after any corrections and replace the
placeholder. Any distribution of RMF v0.6 must include this hash and a statement
that the distributed file matches the canonical version.

---

END OF RAMANUJAN-MCCULLOCH FRAMEWORK v0.6 SPECIFICATION

Total sections: 16 (§§1–16), plus §10.1 sub-section.
All content from v0.5 carried forward without compression. No references to
"see v0.5" or "transfer intact." Every section is physically present.
29 PDE v0.5 + SAR v0.2 findings addressed.
Structural issues resolved: §4.5 MasseySeries inserted; §4.8 Caching Layer
renumbered (was v0.5 §4.5); §5.8 Polynomial Symmetry Detection added (new
section, no §5.2 collision); Appendix F renamed Appendix D; §9.3 SURVIVOR
ceiling guidance written in full; §10 body updated to reflect v0.6 status;
§13 v0.6 row added; §14.8 rmf_equivalence deferral to v0.7 declared explicitly.

"A framework does not assert truth. It maps the shape of the tested search space —
the survivors, the refuted, and the untestable — and seals every step with
cryptographic integrity. McCulloch and Pitts showed that every such map is a neural
net; every neural net is a map. The equivalence is not a curiosity — it is the
constitutional foundation. And the map must be run, not only specified."
