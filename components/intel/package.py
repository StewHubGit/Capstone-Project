"""Bundle the current analysis and prior Intel work, without environment caches."""
from pathlib import Path
import hashlib
import zipfile

ROOT=Path(__file__).resolve().parent.parent


def main():
    archive=ROOT/'Intel_Project1_Support/Archives/Intel_Project1_Analysis_2026-10-19.zip'
    archive.parent.mkdir(parents=True,exist_ok=True)
    current=ROOT/'Project1_Intel'
    paths=[p for p in current.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    for folder in ['SamStewart/Intel-research','outputs/intel_proforma']:
        paths += [p for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    paths += [ROOT/name for name in ['README.md','INTC_model_handoff.md','intel_proforma.py','intel_sensitivity.py','intel_oat_sensitivity.py','proforma.py','Lab_09_Pro_Forma.md',
                                    'Lab_10_Intel_OAT.md','Lab_10_Intel_Sensitivity.md','Lab_11_Intel_Sensitivity.md','Lab_12_Intel_Valuation_Review.md']]
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(set(paths)):
            source=path
            if not source.exists():source=ROOT/'Coursework_Intel'/path.name
            bundle.write(source,path.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(archive) as bundle:
        if bundle.testzip() is not None:raise ValueError('Archive CRC check failed')
        count=len(bundle.namelist())
    print(f'{archive.name}: {count} files, {archive.stat().st_size:,} bytes; CRC check PASS')
    print('SHA256: '+hashlib.sha256(archive.read_bytes()).hexdigest())


if __name__=='__main__':main()
