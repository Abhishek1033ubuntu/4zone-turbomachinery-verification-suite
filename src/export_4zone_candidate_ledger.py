import pandas as pd

LEDGER_ROWS = [
    {
        "zone": "Aviation_Compressor",
        "candidate": "M1_HiStrength_Ni_Upgrade",
        "regime": "transient_high_T_LMP",
        "union_pass%": 99.96,
        "p5_gap": 0.0032,
        "aux_check": "lmp_margin_kK",
        "aux_val": 3.6900,
        "verdict": "PROVISIONAL_OK",
        "data_status": "PROVISIONAL_SUITE_PROXY",
        "lmp_status": "LMP_PROXY_UNVERIFIED",
    },
    {
        "zone": "Industrial_Process",
        "candidate": "POC_Seed_CO2_Base",
        "regime": "sustained_soak_LMP",
        "union_pass%": 99.56,
        "p5_gap": 0.0034,
        "aux_check": "lmp_margin_kK",
        "aux_val": 5.6900,
        "verdict": "PROVISIONAL_OK",
        "data_status": "POC_SEED_T_PLACEHOLDER",
        "lmp_status": "LMP_PROXY_UNVERIFIED",
    },
    {
        "zone": "Cryo_Supercritical",
        "candidate": "POC_Seed_sCO2_Base",
        "regime": "near_dome_density_dp",
        "union_pass%": 99.92,
        "p5_gap": 0.0035,
        "aux_check": "dp_p95_ratio",
        "aux_val": 0.0141,
        "verdict": "PROVISIONAL_OK",
        "data_status": "POC_SEED_T_PLACEHOLDER",
        "lmp_status": "NOT_APPLICABLE",
    },
    {
        "zone": "Precision_Spindle",
        "candidate": "POC_Seed_Purge_Base",
        "regime": "low_T_runout_clearance",
        "union_pass%": 99.16,
        "p5_gap": 0.0021,
        "aux_check": "ped_floor_p05",
        "aux_val": 1.0370,
        "verdict": "PROVISIONAL_OK",
        "data_status": "POC_SEED_T_PLACEHOLDER",
        "lmp_status": "NOT_APPLICABLE",
    },
]


def main():
    df = pd.DataFrame(LEDGER_ROWS)
    df.to_csv("4zone_candidate_ledger.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
