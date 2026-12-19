import numpy as np
import pandas as pd

BASE_AV = {
    "load_mult": 1.32, "base_stress_MPa": 720.0, "aero": 0.25, "cool": 0.10, "cap": 0.65,
    "d_cold": 0.0175, "ped": 1.26, "ped_floor": 1.05, "scatter": 0.05, "s_kt": 0.025,
    "rho_load_ped": -0.60, "T_hot_K": 920.0, "E_T_GPa": 175.0, "alpha_T_1e6": 14.2,
    "sigma_y_T_MPa": 935.0, "rho_gcc": 8.2, "yield_guard": 0.85, "kt_cap": 1.20,
    "hold_hours_ref": 2000.0, "hold_exp": 0.10,
}

KT_EFF_NOM = 1.05 * 1.03
N_MC = 5000


def main():
    ribs = [0.35, 0.36, 0.37, 0.38, 0.39, 0.40]
    rows = []
    for idx, rib in enumerate(ribs):
        rng = np.random.default_rng(500 + idx)
        s, s_kt, rho = BASE_AV["scatter"], BASE_AV["s_kt"], BASE_AV["rho_load_ped"]
        cov = [[s ** 2, rho * s * s], [rho * s * s, s ** 2]]
        eps_l, eps_p = rng.multivariate_normal([0.0, 0.0], cov, size=N_MC).T
        load_m = BASE_AV["load_mult"] * (1.0 + eps_l)
        ped_m = BASE_AV["ped"] * (1.0 + eps_p)
        rib_m = np.clip(rib * rng.normal(1.0, s, size=N_MC), 0.0, 0.45)
        E_m = BASE_AV["E_T_GPa"] * rng.normal(1.0, s, size=N_MC)
        a_m = BASE_AV["alpha_T_1e6"] * rng.normal(1.0, s, size=N_MC)
        sy_m = np.maximum(BASE_AV["sigma_y_T_MPa"] * rng.normal(1.0, s, size=N_MC), 1e-6)
        kt_m = KT_EFF_NOM * rng.normal(1.0, s_kt, size=N_MC)
        gap_leak_tax = max(0.0, (BASE_AV["d_cold"] - 0.0125) / 0.010) * 0.25
        tot_loss = (BASE_AV["aero"] + BASE_AV["cool"] + gap_leak_tax) * rng.normal(1.0, s, size=N_MC)
        spec_stiff = (E_m / BASE_AV["rho_gcc"]) / (200.0 / 8.2)
        stretch = (
            0.0065 * load_m / np.maximum(spec_stiff ** 0.5, 1e-6)
            + 0.0035 * load_m * (a_m / 13.0) / np.maximum(ped_m ** 0.25, 1e-6)
        )
        gap_mc = BASE_AV["d_cold"] - stretch
        bulk_s = BASE_AV["base_stress_MPa"] * load_m * (1.0 - rib_m)
        peak_s = bulk_s * kt_m
        any_fail = (
            (gap_mc <= 0.0)
            | ((bulk_s / sy_m) > BASE_AV["yield_guard"])
            | ((peak_s / sy_m) > BASE_AV["yield_guard"])
            | (kt_m > BASE_AV["kt_cap"])
            | (tot_loss > BASE_AV["cap"])
            | (ped_m < BASE_AV["ped_floor"])
        )
        union_pass = float((~any_fail).mean() * 100.0)
        creep_p95 = float(np.percentile(
            (bulk_s / sy_m)
            * (max(1.0, BASE_AV["T_hot_K"] / 600.0) ** 1.5)
            * (max(0.25, BASE_AV["hold_hours_ref"] / 10000.0) ** BASE_AV["hold_exp"]),
            95,
        ))
        rows.append({
            "rib": rib,
            "union_pass%": round(union_pass, 2),
            "p5_gap": round(float(np.percentile(gap_mc, 5)), 4),
            "creep_p95_idx": round(creep_p95, 3),
        })
    df = pd.DataFrame(rows)
    df.to_csv("aviation_rib_sweep_935mpa.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
