import numpy as np
import pandas as pd

CANDIDATE_CURVES = [
    {"name": "M0_Current_Proxy", "origin": "PROVISIONAL_SUITE_PROXY", "T_hot_K": 920.0, "T_melt_K": 1620.0, "rho_gcc": 8.2, "rib": 0.38, "scale_rho": False, "T_K": [293.0, 773.0, 873.0, 920.0, 973.0], "E_GPa": [212.0, 189.0, 180.0, 175.0, 167.0], "alpha_1e6": [11.8, 13.2, 13.9, 14.2, 14.7], "sigma_y_MPa": [1140.0, 1020.0, 965.0, 935.0, 880.0], "C_const": 20.0, "P_ref_kK": 24.8, "sigma_ref_MPa": 450.0, "slope_kK_dec": 3.8},
    {"name": "M1_HiStrength_Ni_Upgrade", "origin": "PROVISIONAL_SUITE_PROXY", "T_hot_K": 920.0, "T_melt_K": 1620.0, "rho_gcc": 8.2, "rib": 0.35, "scale_rho": False, "T_K": [293.0, 773.0, 873.0, 920.0, 973.0], "E_GPa": [222.0, 204.0, 198.0, 195.0, 189.0], "alpha_1e6": [11.4, 12.3, 12.6, 12.8, 13.1], "sigma_y_MPa": [1260.0, 1185.0, 1145.0, 1120.0, 1075.0], "C_const": 20.0, "P_ref_kK": 25.6, "sigma_ref_MPa": 500.0, "slope_kK_dec": 3.6},
    {"name": "M2_DuctCooled_850K_Upgrade", "origin": "UPGRADE_PROXY_UNVERIFIED", "T_hot_K": 850.0, "T_melt_K": 1620.0, "rho_gcc": 8.2, "rib": 0.32, "scale_rho": False, "T_K": [293.0, 723.0, 850.0, 920.0, 973.0], "E_GPa": [218.0, 198.0, 188.0, 182.0, 176.0], "alpha_1e6": [11.5, 12.5, 13.0, 13.4, 13.7], "sigma_y_MPa": [1200.0, 1090.0, 1020.0, 975.0, 935.0], "C_const": 20.0, "P_ref_kK": 25.0, "sigma_ref_MPa": 475.0, "slope_kK_dec": 3.7},
    {"name": "M3_GammaTiAl_RhoScaled_Screen", "origin": "COMPARATOR_UNVERIFIED", "T_hot_K": 900.0, "T_melt_K": 1730.0, "rho_gcc": 4.0, "rib": 0.30, "scale_rho": True, "T_K": [293.0, 773.0, 873.0, 900.0, 973.0], "E_GPa": [178.0, 167.0, 163.0, 162.0, 158.0], "alpha_1e6": [10.1, 10.8, 11.1, 11.2, 11.5], "sigma_y_MPa": [790.0, 720.0, 690.0, 680.0, 645.0], "C_const": 20.0, "P_ref_kK": 23.6, "sigma_ref_MPa": 320.0, "slope_kK_dec": 4.0},
]


def main():
    rows = []
    for c in CANDIDATE_CURVES:
        t_hot = c["T_hot_K"]
        rows.append({
            "candidate": c["name"], "T_hot_K": t_hot, "T/Tm": round(t_hot / c["T_melt_K"], 3),
            "E_GPa": float(np.interp(t_hot, c["T_K"], c["E_GPa"])),
            "alpha_1e6": float(np.interp(t_hot, c["T_K"], c["alpha_1e6"])),
            "sy_MPa": float(np.interp(t_hot, c["T_K"], c["sigma_y_MPa"])),
            "origin": c["origin"],
        })
    df = pd.DataFrame(rows)
    df.to_csv("aviation_parity_audit.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
