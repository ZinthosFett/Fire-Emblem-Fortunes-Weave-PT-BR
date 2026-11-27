#!/usr/bin/env python3
"""Proteção de terminologia FEFW v20 — apenas detecção e bloqueio conservador.

NUNCA reescreve .msbt.zst. NUNCA chama Codex. Regras manuais extraídas do
GLOSSARIO.txt aprovado, validadas antes de qualquer execução.
"""
from __future__ import annotations
import argparse
import csv
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Fonte: GLOSSARIO.txt fornecido com o projeto. O alvo é intencionalmente exato;
# comentários/descrições da glosa NÃO são considerados parte do nome.
RULES = [
    {'en': 'Answerer', 'pt': 'Answerer', 'forbidden': ['Respondente']},
    {'en': "Answerer's Cry", 'pt': 'Grito do Answerer', 'forbidden': []},
    {'en': 'Obsidian', 'pt': 'Obsidian', 'forbidden': []},
    {'en': 'Moonstone', 'pt': 'Moonstone', 'forbidden': []},
    {'en': 'Dark Moonstone', 'pt': 'Dark Moonstone', 'forbidden': []},
    {'en': 'Corundum', 'pt': 'Corundum', 'forbidden': ['Corindo']},
    {'en': 'Mikaela Redblade', 'pt': 'Mikaela Redblade', 'forbidden': ['Lâmina Rubra']},
    {'en': 'Supreme Arc', 'pt': 'Supreme Arc', 'forbidden': []},
    {'en': 'Rains of Palma', 'pt': 'Rains of Palma', 'forbidden': ['Chuvas de Palma']},
    {'en': 'Ribeira Winds', 'pt': 'Ribeira Winds', 'forbidden': []},
    {'en': "Kalla's Bow", 'pt': 'Arco de Kalla', 'forbidden': []},
    {'en': 'Bloodletting', 'pt': 'Sangria', 'forbidden': []},
    {'en': 'Thoron Gauntlet', 'pt': 'Manopla Thoron', 'forbidden': []},
    {'en': "Smyrnos's Channels", 'pt': "Smyrnos's Channels", 'forbidden': []},
    # Estes termos exigem interpretação de contexto; jamais se força a tradução
    # de nomes comuns e nunca se bloqueia uma solução baseada apenas na grafia.
    {'en': 'Windstorm', 'pt': 'Windstorm', 'forbidden': [], 'conditional': True},
    {'en': 'Salamander', 'pt': 'Salamander', 'forbidden': [], 'conditional': True},
    {'en': 'Arc', 'pt': 'Arc', 'forbidden': [], 'conditional': True},
]


# TRAVAS ADICIONAIS, FONTES OFICIAIS NINTENDO BRASIL (17/09/2026).
# A regra protege apenas regressões: EN contém nome exato, PT anterior já
# preservava o mesmo nome, e uma nova proposta tentaria removê-lo.
# NUNCA corrige traduções antigas automaticamente; não introduz variantes.
# O dicionário fica FORA dos prompts para preservar o cache do BAT19/BAT20.
# Datas e URLs registradas em POLITICA_CANONICA_FONTES_2026-11-15.md.
OFFICIAL_NINTENDO_NAMES = [
    'Cai', 'Dietrich', 'Theodora', 'Leda', 'Balor', 'Fortuna', 'Dagsion', 'Dagda',
]
RULES.extend({'en': n, 'pt': n, 'forbidden': [], 'source_verified': True}
             for n in OFFICIAL_NINTENDO_NAMES)

HEADER = ['arquivo', 'indice', 'rotulo_msbt', 'termo_ingles', 'forma_canonica',
          'tipo', 'gravidade', 'ingles', 'pt_br', 'detalhe']


def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = s.replace('’', "'").replace('‘', "'").replace('ʼ', "'")
    # Quebras de linha tipográficas do jogo NÃO podem dividir um nome canônico.
    return re.sub(r'\s+', ' ', s).strip().casefold()


def contains(text, phrase):
    if not isinstance(text, str) or not isinstance(phrase, str) or not phrase:
        return False
    target = norm(text)
    pat = r'(?<!\w)' + re.escape(norm(phrase)) + r'(?!\w)'
    return bool(re.search(pat, target))


def verify_glossary(glossary):
    """Abortar se o glossário não contiver os pares aprovados.

    A trava não tem autoridade para sobrescrever mudanças posteriores do
    glossário; o usuário deve revisar a atualização antes de retomar Codex.
    """
    raw = norm(glossary)
    absent = []
    for r in RULES:
        if r.get('source_verified'):
            continue  # Nomes confirmados externamente; não alterar GLOSSARIO.txt.
        # 'Arc' e 'Supreme Arc' dividem uma única linha deliberadamente.
        if r['en'] in ('Arc', 'Supreme Arc'):
            expect = norm('Arc / Supreme Arc = Arc / Supreme Arc')
        else:
            expect = norm(f"{r['en']} = {r['pt']}")
        if expect not in raw:
            absent.append(f"{r['en']} -> {r['pt']}")
    if absent:
        raise ValueError('GLOSSARIO.txt diverge da trava BAT20; nenhuma chamada ao Codex foi feita. '
                         'Revise as regras antes de continuar: ' + '; '.join(absent))
    return len(RULES)


def issues(en, pt, *, arquivo='', indice=0, rotulo=''):
    """Auditoria informativa EN vs PT; não sugere correção automática."""
    if not isinstance(en, str) or not isinstance(pt, str):
        return []
    result = []
    for r in RULES:
        if not contains(en, r['en']):
            continue
        # Ao encontrar 'Dark Moonstone', também é permitido encontrar o termo
        # 'Moonstone'; não tratar isso como dois problemas distintos.
        if r['en'] == 'Moonstone' and contains(en, 'Dark Moonstone'):
            continue
        if r['en'] == 'Arc' and contains(en, 'Supreme Arc'):
            continue
        if r.get('conditional'):
            continue
        info = {'arquivo': arquivo, 'indice': indice, 'rotulo_msbt': rotulo,
                'termo_ingles': r['en'], 'forma_canonica': r['pt'],
                'ingles': en, 'pt_br': pt}
        for bad in r['forbidden']:
            if contains(pt, bad):
                result.append(dict(info, tipo='VARIANTE_PROIBIDA', gravidade='REVISAR',
                                   detalhe=f'Variante vetada pelo glossário encontrada: {bad}'))
        if not contains(pt, r['pt']):
            result.append(dict(info, tipo='FORMA_CANONICA_AUSENTE', gravidade='REVISAR_CONTEXTO',
                               detalhe='O referente pode ter sido omitido/parafraseado; não substituir sem contexto'))
    if contains(pt, 'paralogo'):
        result.append({'arquivo':arquivo,'indice':indice,'rotulo_msbt':rotulo,
                       'termo_ingles':'parálogo','forma_canonica':'parálogo',
                       'tipo':'GRAFIA_PARALOGO','gravidade':'REVISAR',
                       'ingles':en,'pt_br':pt,'detalhe':'No glossário, a grafia aprovada é parálogo'})
    return result


def check_change(en, before, after):
    """Retorna (bloqueios, alertas). Nunca modifica nem corrige strings.

    Bloqueia SOMENTE regressão documentável ou variante nova explicitamente
    proibida. Ausências preexistentes e paráfrases ambíguas são alertas.
    """
    blockers, alerts = [], []
    if not isinstance(en, str) or not isinstance(before, str) or not isinstance(after, str):
        return blockers, alerts
    for r in RULES:
        if not contains(en, r['en']):
            continue
        if r['en'] == 'Moonstone' and contains(en, 'Dark Moonstone'):
            continue
        if r['en'] == 'Arc' and contains(en, 'Supreme Arc'):
            continue
        if r.get('conditional'):
            continue
        old_ok, new_ok = contains(before, r['pt']), contains(after, r['pt'])
        if old_ok and not new_ok:
            blockers.append(f'{r["en"]}: a correção retiraria a forma canônica {r["pt"]!r}')
        for bad in r['forbidden']:
            if contains(after, bad) and not contains(before, bad):
                blockers.append(f'{r["en"]}: introduziria a variante proibida {bad!r}')
        if not new_ok and not old_ok:
            alerts.append(f'{r["en"]}: forma canônica ausente antes e depois; revisar contexto')
    if contains(after,'paralogo') and not contains(before,'paralogo'):
        blockers.append("Introduziria a grafia 'paralogo' (correto: 'parálogo')")
    return list(dict.fromkeys(blockers)), list(dict.fromkeys(alerts))


def write_csv(path, rows, headers=HEADER):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp = path.with_suffix(path.suffix+'.tmp')
    with tmp.open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=headers,extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)


def offline_audit(root):
    """Somente lê EN e saída, grava relatórios novos fora de saida/ e cache/."""
    import revisar_codex_cenas_low_agrupado_v21 as engine
    verify_glossary((root/'GLOSSARIO.txt').read_text(encoding='utf-8-sig'))
    en_dir=root/'ingles'
    out_dir=root/'saida'/'romfs'/'Msg'/'USen'
    if not out_dir.is_dir() or not en_dir.is_dir():
        raise FileNotFoundError('Faltam as pastas C:\\FEFW\\ingles e/ou C:\\FEFW\\saida\\romfs\\Msg\\USen')
    en_files=engine.pair_files(en_dir)
    reviewed=engine.pair_files(out_dir)
    alerts=[]; exact_index=defaultdict(list)
    pairs=0
    for name in sorted(reviewed):
        if name not in en_files:
            raise ValueError(f'Falta o arquivo ingles original: {name}')
        a=engine.z_decompress(en_files[name].read_bytes())
        b=engine.z_decompress(reviewed[name].read_bytes())
        originals=engine.decode_messages(a); translations=engine.decode_messages(b)
        if len(originals)!=len(translations):
            raise ValueError(f'Quantidade de mensagens divergente em {name}')
        labels=engine.decode_labels(a)
        pairs+=1
        for idx,(aa,bb) in enumerate(zip(originals,translations)):
            if engine.is_binary(aa) or engine.is_binary(bb):
                continue
            en=engine.to_text(aa); pt=engine.to_text(bb)
            alerts.extend(issues(en,pt,arquivo=name,indice=idx,rotulo=labels[idx] or ''))
            # Apenas pista para revisão: mesma linha inglesa com mais de uma
            # versão PT; não pressupõe erro, nem define 'nome próprio'.
            if 8<=len(en)<=90 and len(en.split())>=2:
                exact_index[norm(en)].append((name,idx,en,pt))
    divergent=[]
    for key,occ in exact_index.items():
        spellings={norm(x[3]) for x in occ}
        if len(spellings)<2 or len(occ)<2:
            continue
        # Evita elevar frases narrativas longas ao status de nome canônico.
        for name,idx,en,pt in occ:
            divergent.append({'arquivo':name,'indice':idx,'ingles':en,'pt_br':pt,
                              'ocorrencias':len(occ),'variantes_pt':len(spellings),
                              'observacao':'Mesma frase EN com PT diferente; variação pode ser legítima'})
    report=root/'relatorios'/'TERMINOLOGIA_BAT21'
    write_csv(report/'ALERTAS_GLOSSARIO.csv',alerts)
    write_csv(report/'FRASES_REPETIDAS_VARIANTES.csv',divergent,
              ['arquivo','indice','ingles','pt_br','ocorrencias','variantes_pt','observacao'])
    print('AUDITORIA OFFLINE BAT21 (SEM CODEX):',flush=True)
    print(f'  Arquivos de saída examinados: {pairs}',flush=True)
    print(f'  Alertas sobre glossário (não são erros confirmados): {len(alerts)}',flush=True)
    print(f'  Linhas repetidas EN com diferentes versões PT: {len(divergent)}',flush=True)
    print(f'  CSVs: {report}',flush=True)
    print('  NENHUM arquivo da tradução, cache ou estado foi alterado.',flush=True)
    return len(alerts),len(divergent)


if __name__=='__main__':
    p=argparse.ArgumentParser(description='Auditoria de nomes FEFW sem IA e sem regravar a tradução')
    p.add_argument('--raiz',default=str(ROOT))
    args=p.parse_args()
    try:
        offline_audit(Path(args.raiz).resolve())
    except Exception as ex:
        p.exit(1, f'ERRO: {ex}\n')
