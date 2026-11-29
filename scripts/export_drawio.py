"""Optional authoritative exports using a locally installed Draw.io Desktop CLI."""
import argparse, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--exe',default='drawio');args=parser.parse_args()
for p in sorted((ROOT/'samples').glob('*/*/architecture.drawio')):
    for fmt in ('png','svg'):
        subprocess.run([args.exe,'--export','--format',fmt,'--output',str(p.with_suffix('.'+fmt)),str(p)],check=True)
