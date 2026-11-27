# Verifica ANTES da revisao se o ZIP base corresponde exatamente a ptbr/.
# Nao usa Codex ou API; nao reprocessa nenhum arquivo.
from pathlib import Path
import argparse, sys, zipfile

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--base-zip', required=True)
    ap.add_argument('--ptbr',default='ptbr')
    args=ap.parse_args()
    zp=Path(args.base_zip)
    folder=Path(args.ptbr)
    if not zp.is_file():
        raise FileNotFoundError('ZIP base nao encontrado: '+str(zp.resolve()))
    if not folder.is_dir():
        raise FileNotFoundError('Pasta ptbr nao encontrada: '+str(folder.resolve()))
    files=sorted(folder.glob('*.msbt.zst'))
    if not files:
        raise ValueError('Nenhum MSBT encontrado em ptbr/')
    with zipfile.ZipFile(zp) as z:
        member=set(z.namelist())
        errors=[]
        for file in files:
            name='romfs/Msg/USen/'+file.name
            if name not in member: errors.append('Nao encontrado no ZIP: '+name)
            elif z.read(name)!=file.read_bytes(): errors.append('Conteudo diferente: '+file.name)
    if errors:
        for e in errors[:10]: print('ERRO:',e,file=sys.stderr)
        raise ValueError(f'{len(errors)} arquivos nao coincidem com a base')
    print(f'OK: {len(files)} MSBT da pasta ptbr coincidem com o ZIP base ({zp.name}).',flush=True)
if __name__=='__main__':
    try:main()
    except Exception as e:
        print('ERRO NA VALIDACAO:',e,file=sys.stderr);sys.exit(1)
