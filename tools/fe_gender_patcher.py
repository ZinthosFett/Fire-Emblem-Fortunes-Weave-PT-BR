#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FEFW gender selector patcher v1 - experimental/offline, no Codex or network.

Safety properties:
 - source MSBT and message SHA256 guards, and LBL1 guards;
 - patches only explicitly approved entries in a manifest;
 - rejects embedded controls in input entries to be patched;
 - validates binary selectors and TXT2, all non-TXT2 sections, message count,
   unchanged messages, expected changed indices, Zstd checksum/declared size;
 - never overwrites the original project ZIP, and produces a rollback copy.

Format is based on 290 existing selectors in the supplied FEFW project:
 0E 08 00 00 00 | uint16le(payload_size) |
 uint16le(male_size) + male_utf8 | uint16le(female_size) + female_utf8
These are inferred labels for two variants from existing pairs, not proof of
runtime semantics of every text renderer. Actual game test remains essential.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter
from pathlib import Path
from trava_terminologia_v21 import check_change as check_terminologia, verify_glossary, RULES

ROOT_IN_ZIP = 'FEFW/saida/romfs/Msg/USen/'
GENDER_PREFIX = b'\x0e\x08\x00\x00\x00'
VERSION = '1.0-experimental'
MAX_ALTERNATIVE_BYTES = 600  # conservative for a selector
MARKER_RE = re.compile(r'<[A-Z][A-Z0-9_]*>')
PLACEHOLDER_RE = re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+)?(?:\.\d+)?[diouxXfFeEgGaAcsp]')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fail(msg: str):
    raise ValueError(msg)


def zstd_decode(data: bytes) -> bytes:
    try:
        import zstandard
        return zstandard.ZstdDecompressor().decompress(data)
    except ImportError:
        p = subprocess.run(['zstd', '-d', '-q', '-c'], input=data, capture_output=True)
        if p.returncode:
            fail('Falha Zstandard: ' + p.stderr.decode('utf-8', 'replace'))
        return p.stdout


def zstd_encode(data: bytes) -> bytes:
    try:
        import zstandard
        result = zstandard.ZstdCompressor(level=19, write_content_size=True, write_checksum=False).compress(data)
    except ImportError:
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp) / 'unpacked.msbt', Path(tmp) / 'packed.msbt.zst'
            src.write_bytes(data)
            p = subprocess.run(['zstd','-19','-q','-f',str(src),'-o',str(dst)],capture_output=True)
            if p.returncode:
                fail('Instale zstandard (py -m pip install zstandard) ou zstd CLI: ' + p.stderr.decode(errors='replace'))
            result=dst.read_bytes()
        # zstd CLI generally writes a frame checksum by default. Remove the
        # checksum bit and its trailing 4 bytes, keeping the same compressed
        # blocks and content-size field. Verify by full decode below.
        if len(result) < 12 or result[:4] != b'\x28\xb5\x2f\xfd':
            fail('Cabeçalho ZSTD não reconhecido')
        if result[4] & 4:
            result= result[:4] + bytes([result[4] & ~4]) + result[5:-4]
    if not result.startswith(b'\x28\xb5\x2f\xfd') or result[4] & 4:
        fail('Saída ZSTD não é quadro único esperado sem checksum')
    if frame_size(result) != len(data):
        fail('ZSTD não anuncia tamanho descompactado correto')
    if zstd_decode(result) != data:
        fail('Round-trip ZSTD falhou')
    return result


def frame_size(frame: bytes) -> int | None:
    if len(frame) < 7 or frame[:4] != b'\x28\xb5\x2f\xfd':
        return None
    fhd = frame[4]
    if fhd & 0x18:  # reserved/unused format bits
        return None
    fcs_flag, single = fhd >> 6, bool(fhd & 0x20)
    pos=5+(0 if single else 1)+(0,1,2,4)[fhd & 3]
    sizes=(1 if single else 0,2,4,8)
    n=sizes[fcs_flag]
    if not n or pos+n>len(frame):return None
    sz=int.from_bytes(frame[pos:pos+n],'little')
    return sz+ (256 if fcs_flag==1 else 0)


def sections(raw: bytes):
    if len(raw) < 32 or raw[:8]!=b'MsgStdBn' or raw[8:10]!=b'\xff\xfe':
        fail('Cabeçalho MSBT MsgStdBn little-endian ausente')
    if struct.unpack_from('<I',raw,0x12)[0]!=len(raw):
        fail('Tamanho total do MSBT incorreto')
    pos=32; out=[]
    while pos<len(raw):
        if pos+16>len(raw):fail('Seção truncada')
        header=raw[pos:pos+16]
        n=struct.unpack_from('<I',header,4)[0]
        end=pos+16+n
        aligned=(end+15)&~15
        if end>len(raw) or aligned>len(raw):fail('Seção com tamanho/posição inválidos')
        out.append((header[:4],header,raw[pos+16:end],raw[end:aligned]))
        pos=aligned
    if [x[0] for x in out].count(b'TXT2')!=1:fail('TXT2 ausente ou duplicado')
    return out


def decode_messages(raw: bytes) -> list[bytes]:
    p=next(x[2] for x in sections(raw) if x[0]==b'TXT2')
    if len(p)<4:fail('TXT2 truncado')
    n=struct.unpack_from('<I',p,0)[0]
    if n==0:return []
    if len(p)<4+4*n:fail('TXT2 offsets truncados')
    offs=struct.unpack_from('<'+'I'*n,p,4)
    if offs[0]!=4+4*n or any(a>b for a,b in zip(offs,offs[1:])) or offs[-1]>len(p):
        fail('TXT2 offsets inválidos')
    return [p[offs[i]:(offs[i+1] if i+1<n else len(p))] for i in range(n)]


def decode_labels(raw: bytes) -> list[str | None]:
    p=next((x[2] for x in sections(raw) if x[0]==b'LBL1'),None)
    n=len(decode_messages(raw))
    if p is None:return [None]*n
    if len(p)<4:fail('LBL1 truncado')
    buckets=struct.unpack_from('<I',p,0)[0]
    if len(p)<4+8*buckets:fail('LBL1 buckets truncados')
    labels=[None]*n
    for i in range(buckets):
        count,off=struct.unpack_from('<II',p,4+i*8)
        for _ in range(count):
            if off>=len(p):fail('LBL1 entrada fora dos limites')
            length=p[off]
            if off+1+length+4>len(p):fail('LBL1 nome truncado')
            label=p[off+1:off+1+length].decode('utf8')
            index=struct.unpack_from('<I',p,off+1+length)[0]
            if index>=n or labels[index] is not None:fail('LBL1 índice inválido/repetido')
            labels[index]=label
            off+=1+length+4
    return labels


def rebuild_msbt(original: bytes, messages: list[bytes]) -> bytes:
    orig_sections=sections(original)
    if len(messages)!=len(decode_messages(original)):
        fail('Quantidade de mensagens alterada')
    out=bytearray(original[:32])
    for tag,h,p,padding in orig_sections:
        if tag==b'TXT2':
            off=[];pos=4+4*len(messages)
            for m in messages:
                off.append(pos);pos+=len(m)
            p=struct.pack('<I',len(messages))
            if off:p+=struct.pack('<'+'I'*len(off),*off)
            p+=b''.join(messages)
            h=bytearray(h);struct.pack_into('<I',h,4,len(p));h=bytes(h)
            padding=b'\x00'* (-(16+len(p))%16)
        out.extend(h+p+padding)
    struct.pack_into('<I',out,0x12,len(out))
    built=bytes(out)
    if decode_messages(built)!=messages:fail('Round-trip TXT2 falhou')
    if decode_labels(built)!=decode_labels(original):fail('LBL1 alterado')
    old_non=[x for x in orig_sections if x[0]!=b'TXT2']
    new_non=[x for x in sections(built) if x[0]!=b'TXT2']
    if old_non!=new_non:fail('Seção não textual MSBT modificada')
    return built


def gender_tag(male: str,female: str)->bytes:
    for variant,label in [(male,'masculina'),(female,'feminina')]:
        if not isinstance(variant,str) or not variant.strip():fail('Variante '+label+' vazia')
        if any(ord(ch)<32 or ch in '<>%\\' for ch in variant):
            fail('Variante '+label+' contém controle, quebra ou token especial')
        if len(variant.encode('utf8'))>MAX_ALTERNATIVE_BYTES:
            fail('Variante '+label+' excede tamanho conservador')
    a,b=male.encode('utf8'),female.encode('utf8')
    body=struct.pack('<H',len(a))+a+struct.pack('<H',len(b))+b
    if len(body)>65535:fail('Payload do controle excede uint16')
    return GENDER_PREFIX+struct.pack('<H',len(body))+body


def parse_gender_tags(message: bytes):
    out=[]; cursor=0
    while (start:=message.find(GENDER_PREFIX,cursor))>=0:
        if start+7>len(message):fail('Controle de gênero incompleto')
        n=struct.unpack_from('<H',message,start+5)[0]
        end=start+7+n
        if end>len(message):fail('Controle de gênero truncado')
        p=message[start+7:end]
        if len(p)<4:fail('Alternativas de gênero truncadas')
        n0=struct.unpack_from('<H',p,0)[0]
        if n0+4>len(p):fail('Tamanho da variante masculina incorreto')
        a=p[2:2+n0]
        n1=struct.unpack_from('<H',p,2+n0)[0]
        b=p[4+n0:4+n0+n1]
        if 4+n0+n1!=len(p):fail('Tamanho da variante feminina incorreto')
        out.append({'inicio':start,'fim':end,'masculino':a.decode('utf8'),'feminino':b.decode('utf8'),'payload':n})
        cursor=end
    return out


def preview_gender_message(message: bytes, feminine: bool) -> str:
    """Expands ONLY the 0E08000000 form. Diagnostic, not a game renderer."""
    tags=parse_gender_tags(message)
    buff=[]; at=0
    for tag in tags:
        buff.append(message[at:tag['inicio']])
        buff.append(tag['feminino' if feminine else 'masculino'].encode('utf8'))
        at=tag['fim']
    buff.append(message[at:])
    return b''.join(buff).rstrip(b'\x00').decode('utf8')


def source_path(name: str)->str:
    if '/' in name or '\\' in name or not name.endswith('.msbt.zst'):
        fail('Nome de arquivo MSBT inválido: '+name)
    return ROOT_IN_ZIP+name


def load_manifest(path: Path)->dict:
    d=json.loads(path.read_text('utf8'))
    if d.get('schema_version')!='FEFW_GENERO_V1' or not isinstance(d.get('patches'),list):
        fail('Manifesto incompatível')
    if d.get('status')!='EXPERIMENTAL_NAO_TESTADO_NO_JOGO':
        fail('Manifesto de teste deve ter status EXPERIMENTAL_NAO_TESTADO_NO_JOGO')
    seen=set()
    for e in d['patches']:
        key=(e['arquivo'],int(e['indice']))
        if key in seen:fail('Duplicidade arquivo+índice: '+str(key))
        seen.add(key)
        if e.get('aprovado_para_teste') is not True:fail('Patch não aprovado para teste: '+str(key))
        if not e.get('motivo'):fail('Justificativa ausente: '+str(key))
        gender_tag(e['masculino'],e['feminino'])
    return d


def validate_patch_case(e,orig: bytes,raw_en: bytes | None,origlabels:list,english_labels:list):
    index=int(e['indice'])
    if index>=len(origlabels) or index<0:fail('Índice fora do MSBT')
    if origlabels[index]!=e['rotulo_lbl1'] or (raw_en is not None and english_labels[index]!=e['rotulo_lbl1']):
        fail('Rótulo LBL1 inesperado em '+e['arquivo']+'::'+str(index))
    if sha(orig)!=e['sha256_mensagem_pt_original']:
        fail('Hash da mensagem não confere '+e['arquivo']+'::'+str(index))
    if b'\x0e' in orig or b'\x0f' in orig or b'\x00' in orig[:-1] or b'\r' in orig:
        fail('Entrada já contém controles binários; patch manual bloqueado')
    if not orig.endswith(b'\x00') or orig[:-1].find(b'\x00')!=-1:fail('Terminador inválido')
    if orig[:-1].decode('utf8')!=e['pt_original']:
        fail('Texto PT original diferente do manifesto')
    if raw_en is not None:
        enmsg=decode_messages(raw_en)[index]
        if sha(enmsg)!=e['sha256_mensagem_en_original']:
            fail('Hash de inglês inesperado')
    old=e['trecho_exato_pt'].encode('utf8')
    if not old or orig.count(old)!=1:fail('Trecho exato não encontrado uma única vez')
    if e['masculino']!=e['trecho_exato_pt']:
        fail('Variante masculina deve corresponder ao trecho atual, para minimizar alterações')
    if any(tok not in e['masculino'] for tok in MARKER_RE.findall(e['trecho_exato_pt'])):
        fail('Marcador de texto perdido')
    if MARKER_RE.findall(e['trecho_exato_pt']) != MARKER_RE.findall(e['feminino']) or PLACEHOLDER_RE.findall(e['trecho_exato_pt']) != PLACEHOLDER_RE.findall(e['feminino']):
        fail('Marcadores ou placeholders mudariam na variante feminina')
    return orig.replace(old,gender_tag(e['masculino'],e['feminino']),1)


def build(source:Path, manifest_path:Path, output:Path):
    manifest=load_manifest(manifest_path)
    if len(RULES)!=25:fail('A trava local não contém as 25 regras do BAT21')
    if not source.exists():fail('ZIP fonte não encontrado')
    if source.resolve()==output.resolve():fail('Saída coincide com fonte')
    output.mkdir(parents=True,exist_ok=True)
    grouped={}
    for e in manifest['patches']:
        grouped.setdefault(e['arquivo'],[]).append(e)
    validations={}; rows=[]
    with zipfile.ZipFile(source) as z:
        if 'FEFW/GLOSSARIO.txt' not in z.namelist():fail('Glossário ausente no ZIP fonte')
        verify_glossary(z.read('FEFW/GLOSSARIO.txt').decode('utf-8-sig'))
        all_names=set(z.namelist())
        for name, entries in sorted(grouped.items()):
            path=source_path(name)
            if path not in all_names:fail('Fonte ausente: '+path)
            orig_zst=z.read(path)
            assert len({e['sha256_zst_fonte'] for e in entries})==1
            if sha(orig_zst)!=entries[0]['sha256_zst_fonte']:
                fail('Hash de arquivo fonte divergente: '+name)
            orig=zstd_decode(orig_zst)
            original_messages=decode_messages(orig)
            labels=decode_labels(orig)
            en_path='FEFW/ingles/'+name
            if en_path not in all_names:fail('Arquivo inglês ausente: '+en_path)
            en=zstd_decode(z.read(en_path));en_labs=decode_labels(en)
            if len(decode_messages(en))!=len(original_messages):fail('Contagem inglês/PT divergente')
            changed=list(original_messages);indices=[]
            for e in entries:
                idx=int(e['indice'])
                changed[idx]=validate_patch_case(e,original_messages[idx],en,labels,en_labs)
                indices.append(idx)
            rebuilt=rebuild_msbt(orig,changed)
            rebuilt_msgs=decode_messages(rebuilt)
            differences=[i for i,(a,b) in enumerate(zip(original_messages,rebuilt_msgs)) if a!=b]
            if differences!=sorted(indices):fail('Mudanças fora da lista aprovada: '+name)
            old_ctrl=sum(len(parse_gender_tags(m)) for m in original_messages)
            new_ctrl=sum(len(parse_gender_tags(m)) for m in rebuilt_msgs)
            if new_ctrl!=old_ctrl+len(entries):fail('Quantidade de seletores inesperada')
            for e in entries:
                idx=int(e['indice'])
                tags=parse_gender_tags(rebuilt_msgs[idx])
                if len(tags)!=1 or tags[0]['masculino']!=e['masculino'] or tags[0]['feminino']!=e['feminino']:
                    fail('Conteúdo do seletor inserido divergente: '+e['arquivo']+'::'+str(idx))
            compressed=zstd_encode(rebuilt)
            if frame_size(compressed)!=len(rebuilt) or compressed[4]&4:
                fail('Compressão não passou pela auditoria ZSTD')
            target=output/'MOD_TESTE_APENAS'/'romfs'/'Msg'/'USen'/name
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(compressed)
            backup=output/'BACKUP_DA_BASE'/'romfs'/'Msg'/'USen'/name
            backup.parent.mkdir(parents=True,exist_ok=True);backup.write_bytes(orig_zst)
            validations[name]={
                'arquivo':name,'indices_alterados':differences,'quantidade_mensagens':len(changed),
                'controles_genero_antes':old_ctrl,'controles_genero_depois':new_ctrl,
                'secoes_nao_textuais_idênticas':True,'labels_preservados':True,
                'sha256_zst_original':sha(orig_zst),'sha256_msbt_original':sha(orig),
                'sha256_zst_modificado':sha(compressed),'sha256_msbt_modificado':sha(rebuilt),
                'tamanho_descompactado_explicito':len(rebuilt),'zstd_checksum_adicional':False,
                'zstd_roundtrip':True,'teste_no_jogo':'NÃO EXECUTADO'
            }
            for e in entries:
                idx=int(e['indice'])
                preview_m=preview_gender_message(changed[idx],feminine=False)
                preview_f=preview_gender_message(changed[idx],feminine=True)
                if preview_m!=e['pt_original'] or preview_f==e['pt_original']:
                    fail('Prévia das variantes divergiu: '+e['arquivo']+'::'+str(idx))
                english=decode_messages(en)[idx].rstrip(b'\x00').decode('utf8','replace')
                bm,am=check_terminologia(english,e['pt_original'],preview_m)
                bf,af=check_terminologia(english,e['pt_original'],preview_f)
                if bm or bf:fail('Bloqueio terminológico '+e['arquivo']+'::'+str(idx)+': '+repr(bm+bf))
                rows.append({'id':f'{name}::{idx}','arquivo':name,'indice':idx,'lbl1':labels[idx],
                             'ingles':decode_messages(en)[idx].rstrip(b'\x00').decode('utf8','replace'),
                             'pt_original':e['pt_original'],'trecho_masculino':e['masculino'],
                             'trecho_feminino':e['feminino'],'previa_masculina_completa':preview_m,
                             'previa_feminina_completa':preview_f,'alertas_terminologia':'; '.join(dict.fromkeys(am+af)),'motivo':e['motivo'],
                             'sha256_antes':sha(original_messages[idx]),'sha256_depois':sha(changed[idx]),
                             'status':'EXPERIMENTAL - jogo não testado'})
    report={'schema_version':'FEFW_GENERO_V1','modo':'EXPERIMENTAL',
            'executor':'Ferramenta Python local; propostas manuais ChatGPT GPT-6; não Codex CLI',
            'zip_fonte':source.name,'sha256_zip_fonte':sha(source.read_bytes()),
            'total_arquivos_modificados':len(grouped),'total_indices_modificados':len(rows),
            'gameplay_test':'NÃO REALIZADO; TESTAR NAS DUAS VARIANTES DE ESHMEL',
            'arquivos':validations}
    (output/'AUDITORIA_BINARIA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
    with (output/'DECISOES_APLICADAS.csv').open('w',newline='',encoding='utf-8-sig') as fd:
        writer=csv.DictWriter(fd,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    (output/'MANIFESTO_UTILIZADO.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),'utf8')
    verify(source,manifest_path,output,verbose=False)
    print(f'OK: {len(rows)} patches em {len(grouped)} MSBT(s). Arquivos na pasta: {output}')
    return report


def verify(source:Path, manifest_path:Path, output:Path, verbose:bool=True):
    manifest=load_manifest(manifest_path)
    report=json.loads((output/'AUDITORIA_BINARIA.json').read_text('utf8'))
    with zipfile.ZipFile(source) as z:
        for name,r in report['arquivos'].items():
            original_zst=z.read(source_path(name))
            original=zstd_decode(original_zst)
            new_zst=(output/'MOD_TESTE_APENAS'/'romfs'/'Msg'/'USen'/name).read_bytes()
            backup=(output/'BACKUP_DA_BASE'/'romfs'/'Msg'/'USen'/name).read_bytes()
            if backup!=original_zst:fail('Backup diferente da fonte: '+name)
            new=zstd_decode(new_zst)
            if frame_size(new_zst)!=len(new) or new_zst[4]&4:fail('ZSTD não conforme: '+name)
            a,b=decode_messages(original),decode_messages(new)
            changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
            if len(a)!=len(b) or changed!=r['indices_alterados']:
                fail('Contagem ou índices divergentes em '+name)
            if decode_labels(original)!=decode_labels(new):fail('LBL1 divergiu em '+name)
            if [s for s in sections(original) if s[0]!=b'TXT2'] != [s for s in sections(new) if s[0]!=b'TXT2']:
                fail('Seções não textuais divergiram em '+name)
            cnt0=sum(len(parse_gender_tags(m)) for m in a)
            cnt1=sum(len(parse_gender_tags(m)) for m in b)
            if cnt1-cnt0!=len(changed):fail('Quantidade de seletores falhou: '+name)
            if sha(new_zst)!=r['sha256_zst_modificado'] or sha(new)!=r['sha256_msbt_modificado']:
                fail('Hash de saída divergente: '+name)
    if verbose:print(f'VERIFICADO: {len(report["arquivos"])} MSBT, {report["total_indices_modificados"]} inserções; sem teste dentro do jogo.')
    return True


def scan(source:Path, output:Path):
    rows=[]; files=Counter(); totals=Counter(); count_files=0
    with zipfile.ZipFile(source) as z:
        names=[n for n in z.namelist() if n.startswith(ROOT_IN_ZIP) and n.endswith('.msbt.zst')]
        for p in names:
            name=p.rsplit('/',1)[-1]
            msgs=decode_messages(zstd_decode(z.read(p)))
            labs=decode_labels(zstd_decode(z.read(p)))
            count_files+=1
            for i,msg in enumerate(msgs):
                tags=parse_gender_tags(msg)
                for t in tags:
                    files[name]+=1
                    totals[(t['masculino'],t['feminino'])]+=1
                    rows.append({'arquivo':name,'indice':i,'rotulo_lbl1':labs[i],
                                 'posicao_bytes':t['inicio'],'masculino':t['masculino'],
                                 'feminino':t['feminino'],'payload_bytes':t['payload']})
    output.mkdir(parents=True,exist_ok=True)
    with (output/'SELETORES_EXISTENTES.csv').open('w',newline='',encoding='utf-8-sig') as fd:
        w=csv.DictWriter(fd,fieldnames=['arquivo','indice','rotulo_lbl1','posicao_bytes','masculino','feminino','payload_bytes'])
        w.writeheader();w.writerows(rows)
    meta={'arquivos_msbt':count_files,'controles_localizados':len(rows),'arquivos_com_controle':len(files),
          'status':'variante binária inferida pelo conteúdo; testar no jogo para confirmar ordem'}
    (output/'RESUMO_SELETORES.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),'utf8')
    print('SCAN:',meta)
    return meta


def cli():
    parser=argparse.ArgumentParser(description='FEFW patcher seguro de variantes masculino/feminino, para teste isolado')
    sub=parser.add_subparsers(dest='action',required=True)
    for name in ('scan','build','verify'):
        p=sub.add_parser(name)
        p.add_argument('--source',required=True,type=Path,help='FEFW Pendentes de revisão manual.zip atualizado')
        p.add_argument('--output',required=True,type=Path,help='Pasta de saída, nunca o ZIP fonte')
        if name in ('build','verify'):
            p.add_argument('--manifest',required=True,type=Path)
        if name=='build':
            p.add_argument('--aceito-teste-experimental',action='store_true',required=True,
                           help='Exige reconhecimento explícito de que jogo NÃO foi testado')
    args=parser.parse_args()
    if args.action=='scan':scan(args.source,args.output)
    elif args.action=='build':
        if not args.aceito_teste_experimental:fail('Use --aceito-teste-experimental')
        build(args.source,args.manifest,args.output)
    else:verify(args.source,args.manifest,args.output)


if __name__=='__main__':
    try:cli()
    except Exception as error:
        print('ERRO DE SEGURANÇA / VALIDAÇÃO:',error,file=sys.stderr)
        sys.exit(2)
