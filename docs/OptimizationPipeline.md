# Optimization Execution Pipeline

This document details the step-by-step lifecycle of the optimization calculations pipeline managed by `SimulationService`.

---

## 🛠️ Step-by-Step Execution Sequence

The pipeline executes sequentially, with each stage consuming output from the preceding stage. If a stage fails or produces empty sets due to strict physical constraints, the run terminates immediately, rolling back changes.

```text
[Step 01]  Validation
              │
              ▼
[Step 02]  Calculate Product Volume
              │
              ▼
[Step 03]  Generate Package Candidates (20 - 100 variations)
              │
              ▼
[Step 04]  Evaluate Package Geometries (Fill ratio, surface area, costs)
              │
              ▼
[Step 05]  Optimize Carton Pack layouts (Max 25kg constraint check)
              │
              ▼
[Step 06]  Optimize Pallet Stack heights (Max 1800mm constraint check)
              │
              ▼
[Step 07]  Optimize Container Loading allocations (20GP vs 40GP vs 40HC)
              │
              ▼
[Step 08]  Generate Scenarios (Combine packages, cartons, containers)
              │
              ▼
[Step 09]  Compute Scenario Costs
              │
              ▼
[Step 10]  Score and Rank Scenarios (Weighted Sum Index)
              │
              ▼
[Step 11]  Sort and Save Best Scenario Recommendation
```

---

## 🔄 Transactional Scope & Safety

1. **Transactional Session Isolation:** The pipeline runs inside a single, isolated database transaction block. The session is committed only after the final recommended scenario is resolved and persisted.
2. **Short-Circuit Terminations:** If a constraint is violated at an early stage (e.g. all carton packaging choices exceed the 25kg limit), calculation terminates early to prevent wasting CPU cycles on later layout stages.
3. **Audit Trails:** Logs warnings to the file system using Uvicorn/Loguru wrappers on each constraint threshold check (e.g. `logger.warning("Invalid Density")`).
