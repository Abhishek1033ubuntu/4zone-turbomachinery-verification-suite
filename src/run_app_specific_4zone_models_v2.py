import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

APP_MODELS = {
    "Aviation_Compressor": {
        "fluid": "air_dry", "regime": "transient_high_T_creep", "status": "PROVISIONAL_SUITE_PROXY",
        "load_mult": 1.32, "base_stress_MPa": 720.0, "aero": 0.25, "cool": 0.10, "cap": 0.65,
        "d_cold": 0.0175, "rib": 0.38, "ped": 1.26, "ped_floor": 1.05, "scatter": 0.05, "s_kt": 0.025,
        "rho_load_ped": -0.60, "T_hot_K": 920.0, "E_T_GPa": 175.0, "alpha_T_1e6": 14.2,
        "sigma_y_T_MPa": 935.0, "rho_gcc": 8.2, "yield_guard": 0.85, "pass_floor": 99.0, "kt_cap": 1.20,
        "creep_warn_idx": 1.00, "hold_hours_ref": 2000.0, "hold_exp": 0.10,
    },
    "Industrial_Process": {
        "fluid": "CO2_process", "regime": "sustained_soak_relaxation", "status": "POC_SEED_T_PLACEHOLDER",
        "load_mult": 1.25, "base_stress_MPa": 610.0, "aero": 0.22, "cool": 0.08, "cap": 0.60,
        "d_cold": 0.0155, "rib": 0.22, "ped": 1.24, "ped_floor": 1.08, "scatter": 0.05, "s_kt": 0.025,
        "rho_load_ped": -0.60, "T_hot_K": 780.0, "E_T_GPa": 225.0, "alpha_T_1e6": 10.5,
        "sigma_y_T_MPa": 1150.0, "rho_gcc": 8.2, "yield_guard": 0.82, "pass_floor": 99.0, "kt_cap": 1.20,
        "creep_warn_idx": 1.00, "hold_hours_ref": 25000.0, "hold_exp": 0.14,
    },
    "Cryo_Supercritical": {
        "fluid": "sCO2_dense", "regime": "near_dome_density_dp", "status": "POC_SEED_T_PLACEHOLDER",
        "load_mult": 1.30, "base_stress_MPa": 680.0, "aero": 0.30, "cool": 0.14, "cap": 0.75,
        "d_cold": 0.0160, "rib": 0.24, "ped": 1.24, "ped_floor": 1.05, "scatter": 0.05, "s_kt": 0.025,
        "rho_load_ped": -0.60, "T_hot_K": 420.0, "E_T_GPa": 225.0, "alpha_T_1e6": 10.5,
        "sigma_y_T_MPa": 1150.0, "rho_gcc": 8.2, "yield_guard": 0.85, "pass_floor": 99.0, "kt_cap": 1.18,
        "creep_warn_idx": 0.80, "hold_hours_ref": 10000.0, "hold_exp": 0.08,
    },
    "Precision_Spindle": {
        "fluid": "air_purge", "regime": "low_T_runout_clearance", "status": "POC_SEED_T_PLACEHOLDER",
        "load_mult": 1.15, "base_stress_MPa": 420.0, "aero": 0.15, "cool": 0.05, "cap": 0.45,
        "d_cold": 0.0130, "rib": 0.20, "ped": 1.22, "ped_floor": 1.10, "scatter": 0.04, "s_kt": 0.020,
        "rho_load_ped": -0.60, "T_hot_K": 365.0, "E_T_GPa": 225.0, "alpha_T_1e6": 10.5,
        "sigma_y_T_MPa": 1150.0, "rho_gcc": 8.2, "yield_guard": 0.80, "pass_floor": 99.5, "kt_cap": 1.15,
        "creep_warn_idx": 0.60, "hold_hours_ref": 15000.0, "hold_exp": 0.05,
    },
}

KT_EFF_NOM = 1.05 * 1.03
N_MC = 5000


def main():
    rows = []
    for idx, (zone, m) in enumerate(APP_MODELS.items()):
        rng = np.random.default_rng(1100 + idx)
        s, s_kt, rho = m["scatter"], m["s_kt"], m["rho_load_ped"]
        cov = [[s ** 2, rho * s * s], [rho * s * s, s ** 2]]
        eps_l, eps_p = rng.multivariate_normal([0.0, 0.0], cov, size=N_MC).T
        load_m = m["load_mult"] * (1.0 + eps_l)
        ped_m = m["ped"] * (1.0 + eps_p)
        rib_m = np.clip(m["rib"] * rng.normal(1.0, s, size=N_MC), 0.0, 0.40)
        E_m = m["E_T_GPa"] * rng.normal(1.0, s, size=N_MC)
        a_m = m["alpha_T_1e6"] * rng.normal(1.0, s, size=N_MC)
        sy_m = np.maximum(m["sigma_y_T_MPa"] * rng.normal(1.0, s, size=N_MC), 1e-6)
        kt_m = KT_EFF_NOM * rng.normal(1.0, s_kt, size=N_MC)
        gap_leak_tax = max(0.0, (m["d_cold"] - 0.0125) / 0.010) * 0.25
        tot_loss = (m["aero"] + m["cool"] + gap_leak_tax) * rng.normal(1.0, s, size=N_MC)
        spec_stiff = (E_m / m["rho_gcc"]) / (200.0 / 8.2)
        stretch = 0.0065 * load_m / np.maximum(spec_stiff ** 0.5, 1e-6) + 0.0035 * load_m * (a_m / 13.0) / np.maximum(ped_m ** 0.25, 1e-6)
        gap_mc = m["d_cold"] - stretch
        bulk_s = m["base_stress_MPa"] * load_m * (1.0 - rib_m)
        peak_s = bulk_s * kt_m
        any_fail = (gap_mc <= 0.0) | ((bulk_s / sy_m) > m["yield_guard"]) | ((peak_s / sy_m) > m["yield_guard"]) | (kt_m > m["kt_cap"]) | (tot_loss > m["cap"]) | (ped_m < m["ped_floor"])
        union_pass = float((~any_fail).mean() * 100.0)
        p5_gap = float(np.percentile(gap_mc, 5))
        mean_loss = float(np.mean(tot_loss))
        creep_p95 = float(np.percentile((bulk_s / sy_m) * (max(1.0, m["T_hot_K"] / 600.0) ** 1.5) * (max(0.25, m["hold_hours_ref"] / 10000.0) ** m["hold_exp"]), 95))
        gate_ok = (union_pass >= m["pass_floor"]) and (p5_gap > 0.0) and (mean_loss <= m["cap"])
        creep_watch = creep_p95 > m["creep_warn_idx"]
        verdict = "ZONE_HOLD" if not gate_ok else ("HOLD_CREEP_REVIEW" if creep_watch else ("VERIFIED_OK" if m["status"] == "DATASHEET_VERIFIED" else "PROVISIONAL_OK"))
        rows.append({"zone": zone, "union_pass%": round(union_pass, 2), "p5_gap": round(p5_gap, 4), "creep_p95": round(creep_p95, 3), "verdict": verdict, "status": m["status"]})
    df = pd.DataFrame(rows)
    df.to_csv("app_specific_4zone_summary_v2.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
