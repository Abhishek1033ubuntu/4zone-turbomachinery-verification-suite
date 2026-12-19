import numpy as np
import pandas as pd

PRESETS = {
    "strict_real": {
        "source_ref": None,
        "sigma_y_MPa": None,
        "E_T_GPa": None,
        "alpha_T_1e6": None,
    },
    "suite_proxy_demo": {
        "source_ref": "PROVISIONAL_SUITE_PROXY",
        "sigma_y_MPa": 935.0,
        "E_T_GPa": 175.0,
        "alpha_T_1e6": 14.2,
    },
}


def verify_curve(mode="suite_proxy_demo", d_cold=0.0175, rib=0.35, t_hot_k=920.0):
    cfg = PRESETS.get(mode, PRESETS["suite_proxy_demo"])
    if mode == "strict_real" and not cfg["source_ref"]:
        return {
            "mode": mode,
            "verdict": "BLOCKED_MISSING_SOURCE_REF",
            "status": "PROVISIONAL_ONLY",
        }
    stress_ratio = (720.0 * 1.32 * (1.0 - rib)) / max(cfg["sigma_y_MPa"], 1.0)
    margin_proxy = round(0.85 - stress_ratio, 4)
    return {
        "mode": mode,
        "T_hot_K": t_hot_k,
        "d_cold": d_cold,
        "rib": rib,
        "E_T_GPa": cfg["E_T_GPa"],
        "sigma_y_MPa": cfg["sigma_y_MPa"],
        "margin_proxy": margin_proxy,
        "status": cfg["source_ref"],
    }


def main():
    df = pd.DataFrame([
        verify_curve("suite_proxy_demo"),
        verify_curve("strict_real"),
    ])
    df.to_csv("aviation_curve_threshold_check.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
