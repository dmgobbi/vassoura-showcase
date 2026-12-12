"""Build vassoura.com.br.

    python3 src-site/build.py            # build public/ and run the local checks

Environment: VASSOURA_DATA (inputs root, default /workspace), VASSOURA_OUT (output dir), VASSOURA_CI=1 (no raw media:
read src-site/media-lock.json).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main(argv):
    from vsite.sections import SECTIONS
    from vsite.model import PAGES
    from vsite.render import write_site
    from vsite.check import check
    from vsite.midia_externa import check_manifest
    check_manifest()
    for build in SECTIONS: build()
    from vsite.seo import seo_pass
    seo_pass(PAGES)
    print('pages:', len(PAGES))
    write_site()
    broken, _ = check(verbose='-q' not in argv)
    if broken: sys.exit('broken internal links')

if __name__ == '__main__': main(sys.argv[1:])
