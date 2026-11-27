"""Offline structural validation and optional local-only bilingual extraction."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile
import fe_gender_patcher as msbt


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--zip', required=True, type=Path)
    ap.add_argument('--english', required=True, type=Path)
    ap.add_argument('--jsonl', type=Path, help='Local only; contains game text')
    args = ap.parse_args()
    total = 0
    pending = args.jsonl.with_suffix(args.jsonl.suffix + '.tmp') if args.jsonl else None
    f = pending.open('x', encoding='utf-8') if pending else None
    try:
        with zipfile.ZipFile(args.zip) as z:
            if z.testzip() is not None:
                raise ValueError('ZIP CRC failure')
            names = [n for n in z.namelist() if n.startswith('romfs/Msg/USen/') and n.endswith('.msbt.zst')]
            if not names or len(set(names)) != len(names):
                raise ValueError('Missing or duplicate MSBT files')
            for n in sorted(names):
                name = PurePosixPath(n).name
                if n != 'romfs/Msg/USen/' + name:
                    raise ValueError('Unexpected path: ' + n)
                pt = z.read(n)
                er = msbt.zstd_decode((args.english / name).read_bytes())
                pr = msbt.zstd_decode(pt)
                em, pm = msbt.decode_messages(er), msbt.decode_messages(pr)
                el, pl = msbt.decode_labels(er), msbt.decode_labels(pr)
                if len(em) != len(pm) or el != pl:
                    raise ValueError('Message/label mismatch: ' + name)
                if [s for s in msbt.sections(er) if s[0] != b'TXT2'] != [s for s in msbt.sections(pr) if s[0] != b'TXT2']:
                    raise ValueError('Non-text section mismatch: ' + name)
                if msbt.frame_size(pt) != len(pr) or pt[4] & 4:
                    raise ValueError('Zstandard frame mismatch: ' + name)
                total += len(em)
                if f:
                    for i, (e, p) in enumerate(zip(em, pm)):
                        row = dict(file=name, index=i, label=el[i], en_hex=e.hex(), pt_hex=p.hex(),
                                   en_diagnostic=e.decode('utf-8', 'replace'), pt_diagnostic=p.decode('utf-8', 'replace'),
                                   sha_en=hashlib.sha256(e).hexdigest(), sha_pt=hashlib.sha256(p).hexdigest())
                        f.write(json.dumps(row, ensure_ascii=False) + '\n')
        if f:
            f.close()
            if args.jsonl.exists():
                raise FileExistsError(args.jsonl)
            pending.rename(args.jsonl)
        print(f'OK: {len(names)} files; {total} entries. Structural checks only.')
    finally:
        if f and not f.closed:
            f.close()
        if pending and pending.exists():
            pending.unlink()


if __name__ == '__main__':
    main()
