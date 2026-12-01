"""Export MATIOS Network native diagrams using the official Draw.io renderer."""
import argparse
from build_network import ROOT, LANGUAGES, THEMES
from export_drawio import export

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--exe',default='drawio')
    parser.add_argument('--language',choices=LANGUAGES)
    parser.add_argument('--theme',choices=THEMES)
    args=parser.parse_args()
    paths=sorted(p for language in LANGUAGES for p in (ROOT/f'samples/{language}/network').glob('*/*/architecture.drawio')
                 if (not args.language or language==args.language) and (not args.theme or p.parent.name==args.theme))
    export(args.exe,paths,png_scale=3)
