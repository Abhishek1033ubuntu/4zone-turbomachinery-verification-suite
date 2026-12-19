# 4zone-turbomachinery-verification-suite

![Status: Provisional In-Silico POC](https://img.shields.io/badge/Status-PROVISIONAL__ONLY-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-green?logo=orcid)
![Python: 3.x](https://img.shields.io/badge/Python-3.x%20(Google%20Colab)-3776AB?logo=python&logoColor=white)
![Built with Google Gemini](https://img.shields.io/badge/AI%20Collaboration-Google%20Gemini%20Agentic%20AI-4285F4?logo=google)
![Monte Carlo: n=5000](https://img.shields.io/badge/Monte%20Carlo-n%3D5000%20(rho%3D--0.60)-informational)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25426281-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25426281)  

**Application-specific in-silico Reduced-Order Model (ROM), Larson-Miller Parameter (LMP), and curve-parity verification suite for non-touch low-clearance turbomachinery rotor-stator rub and whirl instability mitigation (`HYP-FIN-NARROW-01` + `HYP-FIN-DUCT-01`).**

---

## ⚠️ Provenance & Verification Boundary

All outputs in this repository (`v1.0.0-provisional`) are **in-silico screening and architectural verification artifacts**. Zero zones have flipped to `DATASHEET_VERIFIED`. Promotion requires pasting accredited alloy property curves (`T_K`, `E_GPa`, `alpha_1e6`, `sigma_y_MPa`, `rho_gcc`) and heat-lot/certificate `source_ref` IDs into `strict_real` mode inside `src/audit_and_flip_4zone.py`.

---

## 1. Original Case Study & Problem Statement

High-speed turbomachinery stages rely on tight rotor-stator tip clearances to control leakage losses and preserve aerodynamic efficiency. However, thermal expansion, centrifugal growth, and pedestal flexibility erode running clearances—triggering rub, whirl instability, and yield/creep margin collapse.

Two structural deficiencies blocked qualification in the initial baseline (`sim_4zone_t_derated_correlated.py`):

* **One-Model-Fits-All Gating:** Reusing identical yield guards, creep proxies, and provenance rules across four thermally and mechanically distinct regimes masked sector-specific failure modes.
* **Aviation Compressor Drop-In Collapse:** Under draft temperature-derated inputs (`920 K`, `E = 175 GPa`, `alpha = 14.2 × 10<sup>-6</sup> / K`, `sigma_y = 860 MPa`), the `Aviation_Compressor` union pass rate collapsed from **99.82%** to **22.88%**, minimum clearance (`p5_gap`) flipped negative (**-0.0009 m**), and the heuristic creep screening index rose from **1.158** to **1.549** (`ZONE_HOLD`). Single-lever geometry tuning alone (`d_cold`, `rib`, `ped`) could not simultaneously clear all gates without material-level mitigation.

---

## 2. How We Bifurcated the Challenge into 4 Application Zones

Rather than forcing four incompatible operating environments through a single uniform gate set, the suite splits the problem into **four application-specific regimes**, activating Larson-Miller creep-rupture screening only where thermally relevant:

| Zone | Candidate / Seed | Fluid & Operating Regime | Governing Physics Check | LMP Applicability |
| :--- | :--- | :--- | :--- | :--- |
| **Aviation_Compressor** | `M1_HiStrength_Ni_Upgrade` | Dry air, `920 K` (`647°C`), transient high-T creep | Correlated ROM + yield + clearance + LMP | **ACTIVE** (`2,000 hr`, swept `1k–25k hr`) |
| **Industrial_Process** | `POC_Seed_CO2_Base` | Process CO<sub>2</sub>, `780 K` (`507°C`), sustained soak & stress relaxation | Correlated ROM + soak yield + LMP | **ACTIVE** (`25,000 hr` continuous) |
| **Cryo_Supercritical** | `POC_Seed_sCO2_Base` | Dense-phase sCO<sub>2</sub>, `420 K` (`147°C`), near-dome density/dP | Correlated ROM + pressure-drop (`dp_p95_ratio <= 0.07`) | **NOT_APPLICABLE** (low-T) |
| **Precision_Spindle** | `POC_Seed_Purge_Base` | Purge air, `365 K` (`92°C`), low-T runout & micro-clearance | Correlated ROM + pedestal floor (`ped_floor_p05`) | **NOT_APPLICABLE** (low-T) |

---

## 3. Developed Sector Solutions & Visual Walkthrough

### Zone 1: Aviation Compressor (`M1_HiStrength_Ni_Upgrade`)
![Aviation Compressor M1 Solution Schematic](assets/schematics/aviation_compressor_m1_solution.png)

* **Mitigation:** High-strength Ni-superalloy upgrade (`E = 195 GPa`, `sigma_y = 1120 MPa`, `rho = 8.2 g/cm<sup>3</sup>`, `alpha = 12.8 × 10<sup>-6</sup> / K`), cold clearance `d_cold = 0.0175 m`, structural rib share `rib = 0.35`, and pedestal factor `ped = 1.26`.
* **Performance:** **99.92%** union pass (parity audit), `p5_gap = +0.0032 m`, LMP margin **+3.69 × 10<sup>3</sup> K·hr-equiv** at `2,000 hr` (remaining positive at **+2.68** up to `25,000 hr`).
* **Status:** `PROVISIONAL_OK` (`PROVISIONAL_SUITE_PROXY` / `LMP_PROXY_UNVERIFIED`).

### Zone 2: Industrial Process Compressor (`POC_Seed_CO2_Base`)
![Industrial Process CO2 Solution Schematic](assets/schematics/industrial_process_co2_solution.png)

* **Mitigation:** Heat-resistant alloy steel (`E = 225 GPa`, `sigma_y = 1150 MPa`, `rho = 8.2 g/cm<sup>3</sup>`), `d_cold = 0.0155 m`, `rib = 0.22`, and `ped = 1.24` (`ped_floor = 1.08`).
* **Performance:** **99.56%** union pass, `p5_gap = +0.0034 m`, LMP margin **+5.69 × 10<sup>3</sup> K·hr-equiv** across a `25,000 hr` continuous soak hold.
* **Status:** `PROVISIONAL_OK` (`POC_SEED_T_PLACEHOLDER` / `LMP_PROXY_UNVERIFIED`).

### Zone 3: Cryo Supercritical Compressor (`POC_Seed_sCO2_Base`)
![Cryo Supercritical sCO2 Solution Schematic](assets/schematics/cryo_supercritical_sco2_solution.png)

* **Mitigation:** Dense-phase sCO<sub>2</sub> stage with low-leakage seals, `d_cold = 0.0160 m`, `rib = 0.24`, and `ped = 1.24` (`ped_floor = 1.05`).
* **Performance:** **99.92%** union pass, `p5_gap = +0.0035 m`, pressure-drop ratio `dp_p95_ratio = 0.0141` (well inside the `0.07` cap).
* **Status:** `PROVISIONAL_OK` (`POC_SEED_T_PLACEHOLDER` / LMP `NOT_APPLICABLE`).

### Zone 4: Precision Spindle (`POC_Seed_Purge_Base`)
![Precision Spindle Purge Solution Schematic](assets/schematics/precision_spindle_purge_solution.png)

* **Mitigation:** Precision ground stainless steel rotor with aerodynamic air-bearing sleeve and non-contact purge seals, `d_cold = 0.0130 m`, `rib = 0.20`, and `ped = 1.22` (`ped_floor = 1.10`).
* **Performance:** **99.16%** union pass, `p5_gap = +0.0021 m`, pedestal floor ratio `ped_floor_p05 = 1.037`.
* **Status:** `PROVISIONAL_OK` (`POC_SEED_T_PLACEHOLDER` / LMP `NOT_APPLICABLE`).

---

## 4. Development & Mitigation Steps (9-Stage Audit Trail)

1. **Drop-In Stress Test:** Evaluated `AVIATION_DROPIN` (`920 K`, `sigma_y = 860 MPa`) against the seed baseline; union pass dropped to **22.88%** with `p5_gap = -0.0009 m` (`ZONE_HOLD`).
2. **3-Lever Geometry Isolation:** Swept `d_cold`, `rib`, and `ped` independently and in a bounded grid. Only `d_cold` restored `p5_gap > 0`; `rib` reduced yield failures (`f_yrp%` down to `2.12%` at `0.40`), but no geometry-only point reached the **99.0%** floor.
3. **Minimum Yield Strength Solver:** Solved required `sigma_y(920 K)` across `(d_cold, rib)` envelopes. At `d_cold = 0.0175 m`, required `sigma_y` spanned **885 MPa** (`rib = 0.40`) to **1090 MPa** (`rib = 0.25`).
4. **Curve Threshold Guard:** Introduced `strict_real` vs. `suite_proxy_demo` curve validation. Testing `SubAtomic_Screen_Candidate_A` (`935 MPa`) yielded **98.94%** union pass (`0.06%` below floor) and kept `ZONE_HOLD`.
5. **Rib Sweep at 935 MPa:** Swept `rib` from `0.35` to `0.40`. `rib = 0.36` hit **99.00%**, and `rib = 0.38` reached **99.60%** (`creep_p95_idx = 1.183`).
6. **Application-Specific Model Split:** Separated yield guards, pass floors, and warning thresholds across all four zones, adding explicit `CREEP_WATCH -> HOLD_CREEP_REVIEW` enforcement so high-creep regimes cannot silently pass as `PROVISIONAL_OK`.
7. **Material-Upgrade Screening (`M0`–`M3`):** Compared `M0_Current_Proxy` (`920 K`), `M1_HiStrength_Ni_Upgrade` (`920 K`), `M2_DuctCooled_850K_Upgrade` (`850 K`), and `M3_GammaTiAl_RhoScaled_Screen` (`900 K`, `rho = 4.0 g/cm<sup>3</sup>`). `M1` reached **100.00%** union pass, while heuristic creep proxies stayed above `1.0` for `M0–M2`.
8. **Larson-Miller Parameter (LMP) Replacement & Hold Sweep:** Replaced the `(T/600)<sup>1.5</sup>` heuristic with `LMP = T × (C + log<sub>10</sub>(t<sub>r</sub>))` on `Aviation_Compressor` and `Industrial_Process`. Sweeping `M1` across `1,000–25,000 hr` confirmed positive margin throughout (`+3.97` down to `+2.68`).
9. **Full Curve-Parity & Thermodynamics Audit:** Audited all four candidate curves (`T_K`, `E(T)`, `alpha(T)`, `sigma_y(T)`, homologous ratio `T/T<sub>m</sub>` between `0.520` and `0.568`) with `audit_issues = NONE`. Sensitivity testing confirmed `M3` collapses to **0.26%** union pass without `rho / 8.2` centrifugal stress scaling, so `M3` remains quarantined as `COMPARATOR_UNVERIFIED`.

---

## 5. Current 4-Zone Verification Ledger

| Zone | Active Candidate / Seed | Union Pass % | p5_gap (m) | Auxiliary Check | Aux Value | Verdict | Provenance |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| `Aviation_Compressor` | `M1_HiStrength_Ni_Upgrade` | 99.96% | 0.0032 | `lmp_margin_kK` | +3.6900 | `PROVISIONAL_OK` | `PROVISIONAL_SUITE_PROXY` / `LMP_PROXY_UNVERIFIED` |
| `Industrial_Process` | `POC_Seed_CO2_Base` | 99.56% | 0.0034 | `lmp_margin_kK` | +5.6900 | `PROVISIONAL_OK` | `POC_SEED_T_PLACEHOLDER` / `LMP_PROXY_UNVERIFIED` |
| `Cryo_Supercritical` | `POC_Seed_sCO2_Base` | 99.92% | 0.0035 | `dp_p95_ratio` | 0.0141 | `PROVISIONAL_OK` | `POC_SEED_T_PLACEHOLDER` / `NOT_APPLICABLE` |
| `Precision_Spindle` | `POC_Seed_Purge_Base` | 99.16% | 0.0021 | `ped_floor_p05` | 1.0370 | `PROVISIONAL_OK` | `POC_SEED_T_PLACEHOLDER` / `NOT_APPLICABLE` |

---

## 6. Repository Structure

```text
4zone-turbomachinery-verification-suite/
├── README.md
├── DEVELOPMENT_REPORT.md
├── CITATION.cff
├── References.md
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── verify_aviation_curve_with_preset.py
│   ├── sweep_aviation_rib_935mpa.py
│   ├── export_4zone_candidate_ledger.py
│   ├── run_app_specific_4zone_models_v2.py
│   ├── screen_aviation_material_upgrades.py
│   ├── check_aviation_larson_miller.py
│   ├── audit_and_flip_4zone.py
│   ├── audit_aviation_parity.py
│   └── bundle_4zone_artifacts.py
├── assets/
│   └── schematics/
│       ├── aviation_compressor_m1_solution.png
│       ├── industrial_process_co2_solution.png
│       ├── cryo_supercritical_sco2_solution.png
│       └── precision_spindle_purge_solution.png
└── artifacts/
    ├── 4zone_colab_artifacts_2026-12-19.zip
    ├── csv/
    │   ├── aviation_rib_sweep_935mpa.csv
    │   ├── 4zone_candidate_ledger.csv
    │   ├── app_specific_4zone_summary_v2.csv
    │   ├── aviation_material_upgrades.csv
    │   ├── aviation_lmp_check.csv
    │   ├── aviation_m1_hold_sweep.csv
    │   ├── 4zone_app_specific_lmp_summary.csv
    │   └── aviation_parity_audit.csv
    └── figures/
        ├── aviation_curve_threshold_check.png
        ├── aviation_rib_sweep_935mpa.png
        ├── 4zone_candidate_ledger.png
        ├── app_specific_4zone_profiles_v2.png
        ├── aviation_material_upgrades.png
        ├── aviation_lmp_check.png
        ├── aviation_m1_hold_sweep.png
        ├── 4zone_app_specific_lmp.png
        └── aviation_flip_physics_m3_audit.png

```

---

## 7. International References & Comparable Case Studies

The engineering regimes, tip-clearance dynamics, dense-phase sCO2 aerodynamics, and creep-rupture methodology modeled in this suite align with established international turbomachinery research:

* **Transonic Axial Compressor Tip-Clearance & Leakage Vortex Dynamics:** Suder, K. L., & Celestina, M. L. (1994), *Experimental and Computational Investigation of the Tip Clearance Flow in a Transonic Axial Compressor Rotor*, NASA Technical Memorandum 106711, NASA Lewis Research Center. [NASA NTRS PDF](https://ntrs.nasa.gov/api/citations/19950025317/downloads/19950025317.pdf)
* **Rotordynamic Destabilizing Forces & Swirl Brakes / Ribs:** Rotor Force Test Facility (Caltech / NASA), experimental studies on tip-leakage restriction and anti-swirl ribs reducing destabilizing tangential whirl forces under circular orbit excitation. [NASA NTRS PDF](https://ntrs.nasa.gov/api/citations/19950017208/downloads/19950017208.pdf?attachment=true)
* **Non-Uniform Tip Clearance & Stability Margin (NASA Stage 35):** Numerical investigations of axial nonlinear nonuniform blade tip clearance controlling tip-leakage vortex (TLV) intensity and stall margin in transonic compressors. [PMC Article PMC10850596](https://pmc.ncbi.nlm.nih.gov/articles/PMC10850596/)
* **Tip-Gap Size & Flow-Rate PIV Characterization:** *On the Effects of Tip Clearance and Operating Condition on the Flow in an Axial Turbomachine Rotor Passage*, *ASME Journal of Turbomachinery* (2019), DOI: `10.1115/1.4044496`. [Document PDF](https://nasa.github.io/JHU-PIV-data/static/documents/Effects%20of%20tip%20clearance%20and%20operating%20condition_Yuanchao_J_Turbo_2019.pdf)
* **Supercritical CO2 Compressor Operation Near the Critical Dome:** Cich, S., Moore, J., Kulhanek, C., & Mortzheim, J. (2020), *Development and Testing of a Supercritical CO2 Compressor Operating Near the Dome*, Proceedings of the 49th Turbomachinery Symposium; and Marion, J., et al. (2022), *The STEP 10 MWe sCO2 Pilot Demonstration Status Update*, ASME Turbo Expo `GT2022-83588`. [sCO2 Symposium Tutorial PDF](https://sco2symposium.com/proceedings2024/turbomachinery-tutorial.pdf)
* **Near-Dome Phase Change in Centrifugal sCO2 Compressors:** Persico, G., Gaetani, P., Romei, A., Toni, L., Bellobuono, E. F., & Valente, R. (2021), *Implications of Phase Change on the Aerodynamics of Centrifugal Compressors for Supercritical Carbon Dioxide Applications*, *ASME Journal of Engineering for Gas Turbines and Power*, 143(4), 041007. [ASME Digital Collection](https://asmedigitalcollection.asme.org/gasturbinespower/article/143/4/041007/1096914/Implications-of-Phase-Change-on-the-Aerodynamics)
* **Larson-Miller Parameter (LMP) Creep-Rupture Benchmarking (Ni-Based Superalloys):** Comparative LMP creep-rupture master-curve evaluations for advanced powder-metallurgy Ni-based turbine/compressor disc alloys (ME3, RR1000). [ResearchGate Figure / Publication](https://www.researchgate.net/figure/The-Larson-Miller-parameter-plot-comparing-creep-properties-with-literature-data-8-23_fig6_377284531)

---

## 8. Author, AI Collaboration & Support

* **Lead Author / Principal Investigator:** Abhishek Singh
* **Location:** Rewa, Madhya Pradesh, India
* **Contact:** `abhishek1033@gmail.com` | `abhishek.s@live.in`
* **ORCID:** [0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)
* **GitHub:** [Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)
* **AI Collaboration Attribution:** This verification suite, Monte Carlo workflow structuring, Larson-Miller screening script suite, and schematic generation were developed in human-in-the-loop collaboration with **Google Gemini Agentic AI**.
* **Support Open Science:** [PayPal](https://www.paypal.me/Abhishek1033ubuntu)
* **License:** MIT License — Copyright (c) 2026 Abhishek Singh | UIDAI: 9414 9122 9013

