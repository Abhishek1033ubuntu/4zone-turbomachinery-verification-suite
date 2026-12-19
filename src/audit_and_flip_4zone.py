import numpy as np
import pandas as pd

FLIP_MODE = "proxy_audit"
REAL_AV_DATASHEET = {"alloy_name": "UNSET_ACCREDITED_CURVE", "source_ref": None, "rho_gcc": 8.2, "T_melt_K": 1620.0, "T_K": None, "E_GPa": None, "alpha_1e6": None, "sigma_y_MPa": None}
M1_PROXY = {"alloy_name": "M1_HiStrength_Ni_Upgrade", "source_ref": "proxy", "rho_gcc": 8.2, "T_melt_K": 1620.0, "T_K": [293.0, 773.0, 873.0, 920.0, 973.0], "E_GPa": [222.0, 204.0, 198.0, 195.0, 189.0], "alpha_1e6": [11.4, 12.3, 12.6, 12.8, 13.1], "sigma_y_MPa": [1260.0, 1185.0, 1145.0, 1120.0, 1075.0]}


def main():
    curve = REAL_AV_DATASHEET if FLIP_MODE == "strict_real" else M1_PROXY
    if FLIP_MODE == "strict_real" and (not curve.get("source_ref") or curve.get("T_K") is None):
        print("FLIP BLOCKED: missing source_ref or curve arrays.")
        return
    t = np.asarray(curve["T_K"], dtype=float)
    print(pd.DataFrame([{"curve": curve["alloy_name"], "T_min": t.min(), "T_max": t.max(), "homologous_920K": round(920.0 / curve["T_melt_K"], 3)}]).to_string(index=False))


if __name__ == "__main__":
    main()
