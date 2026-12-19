"""4-zone turbomachinery verification suite package.

Provides standalone Google Colab scripts for correlated Monte Carlo ROM checks,
application-specific regime gating, Larson-Miller parameter screening, curve-parity
audits, and artifact bundling across:
- Aviation_Compressor (M1_HiStrength_Ni_Upgrade baseline)
- Industrial_Process (POC_Seed_CO2_Base)
- Cryo_Supercritical (POC_Seed_sCO2_Base)
- Precision_Spindle (POC_Seed_Purge_Base)

All outputs remain provisional in-silico verification artifacts until accredited
alloy datasheets and source/certificate IDs are supplied.
"""

__author__ = "Abhishek Singh"
__orcid__ = "0009-0004-6913-096X"
__license__ = "MIT"
__version__ = "1.0.0-provisional"
__status__ = "PROVISIONAL_ONLY"

ZONES = (
    "Aviation_Compressor",
    "Industrial_Process",
    "Cryo_Supercritical",
    "Precision_Spindle",
)

PROVENANCE_TAGS = (
    "PROVISIONAL_SUITE_PROXY",
    "POC_SEED_T_PLACEHOLDER",
    "LMP_PROXY_UNVERIFIED",
    "COMPARATOR_UNVERIFIED",
    "DATASHEET_VERIFIED",
)

__all__ = [
    "__author__",
    "__orcid__",
    "__license__",
    "__version__",
    "__status__",
    "ZONES",
    "PROVENANCE_TAGS",
]
