"""Check this paper release and its NeuroTranslation compatibility copies."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile

HERE = Path(__file__).resolve().parents[1]
PDFS = [f'{title}-{edition}.pdf' for title in ('neurotranslation', 'brain2body')
        for edition in ('technical', 'simple')]
ZIPS = ['NeuroTranslation-Brain2Body-Papers.zip', 'NeuroTranslation-Brain2Body-Papers-Source.zip']


def check(mirror):
    targets = {f'papers/{name}': [f'papers/current/{name}', f'docs/papers/current/{name}'] for name in PDFS}
    targets.update({f'downloads/{name}': [f'papers/downloads/{name}'] for name in ZIPS})
    manifest = {}
    for line in (HERE / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if name in manifest or not re.fullmatch('[0-9a-f]{64}', digest):
            raise ValueError(f'Invalid checksum entry: {name}')
        manifest[name] = digest
    if manifest.keys() != targets.keys():
        raise ValueError('SHA256SUMS must cover the four PDFs and both ZIP downloads.')
    for name, copies in targets.items():
        for path in [HERE / name, *(mirror / copy for copy in copies)]:
            with path.open('rb') as f:
                digest = hashlib.file_digest(f, 'sha256').hexdigest()
            if digest != manifest[name]:
                raise ValueError(f'{path} differs from {name} in the publication manifest.')
    check_archives(manifest)
    print('Verified four canonical PDFs, both ZIPs, their contents and all ten compatibility copies.')


def check_archives(manifest):
    """The files inside both downloads agree with the canonical files beside them."""
    notice = (HERE / 'papers' / 'NOTICE.md').read_bytes()
    for name in ZIPS:
        with zipfile.ZipFile(HERE / 'downloads' / name) as archive:
            folder = name.removesuffix('.zip')
            members = set(archive.namelist())
            if archive.read(f'{folder}/NOTICE.md') != notice:
                raise ValueError(f'NOTICE.md in {name} differs from papers/NOTICE.md.')
            for pdf in PDFS:
                if f'{folder}/{pdf}' in members:
                    if hashlib.sha256(archive.read(f'{folder}/{pdf}')).hexdigest() != manifest[f'papers/{pdf}']:
                        raise ValueError(f'{pdf} in {name} differs from papers/{pdf}.')
                elif name == ZIPS[0]:
                    raise ValueError(f'{name} lacks {pdf}.')
            if f'{folder}/EDITION.json' in members:
                edition = json.loads(archive.read(f'{folder}/EDITION.json'))
                listed = {paper['file']: paper['sha256'] for paper in edition['papers']}
                if listed != {pdf: manifest[f'papers/{pdf}'] for pdf in PDFS}:
                    raise ValueError(f'EDITION.json in {name} lists other PDF checksums than SHA256SUMS.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mirror', type=Path, help='A NeuroTranslation checkout containing its paper files')
    try:
        check(parser.parse_args().mirror)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
