import numpy as np
import pandas as pd

BASE_AV = {
    "load_mult": 1.32, "base_stress_MPa": 720.0, "aero": 0.25, "cool": 0.10, "cap": 0.65,
    "d_cold": 0.0175, "ped": 1.26, "ped_floor": 1.05, "scatter": 0.05, "s_kt": 0.025,
    "rho_load_ped": -0.60, "hold_hours_target": 2000.0, "yield_guard": 0.85, "kt_cap": 1.20, "pass_floor": 99.0,
}

CANDIDATES = [
    {"name": "M0_Current_Proxy", "T_hot_K": 920.0, "E_T_GPa": 175.0, "alpha_T_1e6": 14.2, "sigma_y_T_MPa": 935.0, "rho_gcc": 8.2, "rib": 0.38, "scale_stress_by_rho": False, "C_const": 20.0, "P_ref_kK": 24.8, "sigma_ref_MPa": 450.0, "slope_kK_dec": 3.8},
    {"name": "M1_HiStrength_Ni_Upgrade", "T_hot_K": 920.0, "E_T_GPa": 195.0, "alpha_T_1e6": 12.8, "sigma_y_T_MPa": 1120.0, "rho_gcc": 8.2, "rib": 0.35, "scale_stress_by_rho": False, "C_const": 20.0, "P_ref_kK": 25.6, "sigma_ref_MPa": 500.0, "slope_kK_dec": 3.6},
    {"name": "M2_DuctCooled_850K_Upgrade", "T_hot_K": 850.0, "E_T_GPa": 188.0, "alpha_T_1e6": 13.0, "sigma_y_T_MPa": 1020.0, "rho_gcc": 8.2, "rib": 0.32, "scale_stress_by_rho": False, "C_const": 20.0, "P_ref_kK": 25.0, "sigma_ref_MPa": 475.0, "slope_kK_dec": 3.7},
    {"name": "M3_GammaTiAl_RhoScaled_Screen", "T_hot_K": 900.0, "E_T_GPa": 162.0, "alpha_T_1e6": 11.2, "sigma_y_T_MPa": 680.0, "rho_gcc": 4.0, "rib": 0.30, "scale_stress_by_rho": True, "C_const": 20.0, "P_ref_kK": 23.6, "sigma_ref_MPa": 320.0, "slope_kK_dec": 4.0},
]

KT_EFF_NOM = 1.05 * 1.03
N_MC = 5000
RHO_REF = 8.2


def main():
    rows = []
    for i, c in enumerate(CANDIDATES):
        rng = np.random.default_rng(700 + i)
        s, s_kt, rho = BASE_AV["scatter"], BASE_AV["s_kt"], BASE_AV["rho_load_ped"]
        cov = [[s ** 2, rho * s * s], [rho * s * s, s ** 2]]
        eps_l, eps_p = rng.multivariate_normal([0.0, 0.0], cov, size=N_MC).T
        load_m = BASE_AV["load_mult"] * (1.0 + eps_l)
        ped_m = BASE_AV["ped"] * (1.0 + eps_p)
        rib_m = np.clip(c["rib"] * rng.normal(1.0, s, size=N_MC), 0.0, 0.40)
        E_m = c["E_T_GPa"] * rng.normal(1.0, s, size=N_MC)
        a_m = c["alpha_T_1e6"] * rng.normal(1.0, s, size=N_MC)
        sy_m = np.maximum(c["sigma_y_T_MPa"] * rng.normal(1.0, s, size=N_MC), 1e-6)
        kt_m = KT_EFF_NOM * rng.normal(1.0, s_kt, size=N_MC)
        spec_stiff = (E_m / c["rho_gcc"]) / (200.0 / RHO_REF)
        stretch = 0.0065 * load_m / np.maximum(spec_stiff ** 0.5, 1e-6) + 0.0035 * load_m * (a_m / 13.0) / np.maximum(ped_m ** 0.25, 1e-6)
        gap_mc = BASE_AV["d_cold"] - stretch
        rho_scale = (c["rho_gcc"] / RHO_REF) if c["scale_stress_by_rho"] else 1.0
        bulk_s = (BASE_AV["base_stress_MPa"] * rho_scale) * load_m * (1.0 - rib_m)
        lmp_req = c["T_hot_K"] * (c["C_const"] + np.log10(BASE_AV["hold_hours_target"])) / 1000.0
        lmp_allow = c["P_ref_kK"] - c["slope_kK_dec"] * np.log10(np.maximum(bulk_s / c["sigma_ref_MPa"], 1e-3))
        lmp_margin = float(np.percentile(lmp_allow, 5)) - lmp_req
        rows.append({"candidate": c["name"], "p5_gap": round(float(np.percentile(gap_mc, 5)), 4), "lmp_margin_kK": round(lmp_margin, 2), "lmp_origin": "LMP_PROXY_UNVERIFIED"})
    df = pd.DataFrame(rows)
    df.to_csv("aviation_lmp_check.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
