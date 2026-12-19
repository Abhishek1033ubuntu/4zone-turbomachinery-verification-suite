import glob
import zipfile
from pathlib import Path

try:
    from google.colab import files
except ImportError:
    files = None


def main():
    matched = sorted(set(glob.glob("*.png") + glob.glob("*.csv")))
    zip_name = "4zone_colab_artifacts_2026-12-19.zip"
    with zipfile.ZipFile(zip_name, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in matched:
            if Path(f).is_file() and f != zip_name:
                zf.write(f, arcname=Path(f).name)
    print(f"Packed {len(matched)} files into {zip_name}")
    if files is not None:
        files.download(zip_name)


if __name__ == "__main__":
    main()
