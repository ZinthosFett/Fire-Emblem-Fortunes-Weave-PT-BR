#!/usr/bin/env python3
"""Proteção de terminologia FEFW v22 — apenas detecção e bloqueio conservador.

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
# Fonte: GLOSSARIO.txt e POLITICA_CANONICA_FONTES_2026-11-15.md. O alvo é intencionalmente exato;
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




# Ordem imutável para evitar variações entre arquivos: o texto do jogo (EN),
# o glossário aprovado, a grafia oficial Nintendo, depois fontes comunitárias.
# As 22 regras não contextuais ficam EMBUTIDAS aqui; editar este módulo
# deliberadamente exige nova versão, nunca remendo automático no jogo.
# Windstorm, Salamander e Arc ficam fora da trava fixa por ambiguidade.
# Nada daqui é acrescentado aos prompts: cache do BAT19/20/21 é preservado.
CANONICAL_POLICY_VERSION = 'BAT22_FIXAS_2026-11-15_V1'
EXACT_OFFICIAL = frozenset(OFFICIAL_NINTENDO_NAMES)
CONTEXT_DEPENDENT = tuple(r['en'] for r in RULES if r.get('conditional'))
FIXED_RULES = tuple(r for r in RULES if not r.get('conditional'))
assert len(FIXED_RULES) == 22 and len(CONTEXT_DEPENDENT) == 3

RULE_HEADER = ['prioridade','termo_ingles','forma_canonica_ptbr','acao','classe',
               'origem','variantes_proibidas','modo','observacao']
AUDIT_HEADER = ['arquivo','indice','rotulo_msbt','termo_ingles','forma_canonica',
                'acao','classe','tipo','gravidade','ingles','pt_br','detalhe']

def _class_of(rule):
    return 'NOME_OFICIAL_NINTENDO' if rule.get('source_verified') else 'GLOSSARIO_APROVADO'

def rule_catalog():
    result=[]
    for ix,r in enumerate(FIXED_RULES, 1):
        official=r.get('source_verified')
        action='MANTER_NOME_EN' if r['en']==r['pt'] else 'TRADUZIR_SEMPRE_ASSIM'
        result.append({'prioridade': f'{ix:02d}', 'termo_ingles':r['en'],
             'forma_canonica_ptbr':r['pt'],'acao':action,
             'classe':_class_of(r),
             'origem':'Nintendo Brasil (politica BAT21)' if official else 'GLOSSARIO.txt aprovado',
             'variantes_proibidas':' | '.join(r['forbidden']), 'modo':'TRAVA_COM_AUDITORIA',
             'observacao':'Sem correcao automatica; verificar se o referente esta presente'})
    for ix,term in enumerate(CONTEXT_DEPENDENT, len(result)+1):
        result.append({'prioridade':f'{ix:02d}', 'termo_ingles':term,
            'forma_canonica_ptbr':'DEPENDE_DO_CONTEXTO',
            'acao':'NAO_TRAVAR', 'classe':'CONTEXTO_NARRATIVO',
            'origem':'GLOSSARIO.txt aprovado', 'variantes_proibidas':'',
            'modo':'ALERTA_CONTEXTO', 'observacao':'Nao bloquear traducao como palavra comum'})
    result.append({'prioridade':'26','termo_ingles':'paralogo (grafia PT-BR)',
      'forma_canonica_ptbr':'parálogo','acao':'GRAFIA_SEMPRE_ASSIM',
      'classe':'ORTOGRAFIA_PTBR','origem':'GLOSSARIO.txt aprovado',
      'variantes_proibidas':'paralogo', 'modo':'TRAVA_COM_AUDITORIA',
      'observacao':'So quando a palavra aparece em portugues; nao exige presenca no EN'})
    return result

def _normalize_without_case(s):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC',s)
                  .replace('’',"'").replace('‘',"'").replace('ʼ',"'"))

def exact_form(text, phrase):
    # Nomes possuem grafia obrigatoria (inclusive letras maiusculas).
    if not isinstance(text,str) or not isinstance(phrase,str):
        return False
    s=_normalize_without_case(text)
    p=_normalize_without_case(phrase)
    return bool(re.search(r'(?<!\w)'+re.escape(p)+r'(?!\w)',s))

def is_exact_source(en, phrase):
    if not isinstance(en,str):return False
    # Permite controle de formatação na string e pontuação, mas não
    # identifica partes de uma frase como um rótulo isolado.
    cleaned=_normalize_without_case(re.sub(r'<[^<>]{1,60}>','',en))
    cleaned=cleaned.strip(' \t\r\n.?!:;…“”"\'()[]')
    return cleaned==_normalize_without_case(phrase)

def _relevant_rules(en):
    for r in FIXED_RULES:
        # Apenas ocorrências com grafia do nome em EN; não confundir nome
        # de personagem com palavra comum minúscula (ex.: Cai / cai).
        if not exact_form(en,r['en']):continue
        if r['en']=='Moonstone' and contains(en,'Dark Moonstone'):continue
        if r['en']=='Arc' and contains(en,'Supreme Arc'):continue
        yield r

_base_check_change = globals()['check_change']

def check_change(en,before,after):
    blocks,alerts=_base_check_change(en,before,after)
    if not isinstance(en,str) or not isinstance(before,str) or not isinstance(after,str):
        return blocks,alerts
    for r in _relevant_rules(en):
        if exact_form(before,r['pt']) and not exact_form(after,r['pt']):
            blocks.append(f'{r["en"]}: grafia canônica exata {r["pt"]!r} alterada')
        if is_exact_source(en,r['en']) and not exact_form(after,r['pt']):
            # Bloquear apenas se a nova proposta não for idêntica ao estado
            # anterior; evita escrever um nome errado novo sem mexer no já feito.
            if after != before:
                blocks.append(f'{r["en"]}: nome isolado precisa ser {r["pt"]!r}')
            else:
                alerts.append(f'{r["en"]}: rótulo isolado já estava divergente')
    return list(dict.fromkeys(blocks)),list(dict.fromkeys(alerts))

def _looks_like_name_misspelling(text,canonical):
    if not isinstance(text,str) or not isinstance(canonical,str):return False
    # Até 1 inserção, deleção ou troca, sem assumir identidade. As palavras
    # precisam estar capitalizadas: a ferramenta só sinaliza para leitura.
    def distance_le1(a,b):
        a,b=a.casefold(),b.casefold()
        if abs(len(a)-len(b))>1:return False
        if a==b:return True
        if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))<=1
        if len(a)>len(b):a,b=b,a
        i=j=0;diff=0
        while i<len(a) and j<len(b):
            if a[i]!=b[j]:
                diff+=1
                if diff>1:return False
                j+=1
            else:i+=1;j+=1
        return True
    for token in re.findall(r"(?<!\w)[A-ZÀ-Ý][\wÀ-ÿ'-]{2,}(?!\w)",text):
        if distance_le1(token,canonical):return True
    return False

def audit_one(en,pt,arquivo,indice,rotulo):
    records=[]
    for r in _relevant_rules(en):
        action='MANTER_NOME_EN' if r['en']==r['pt'] else 'TRADUZIR_SEMPRE_ASSIM'
        correct=exact_form(pt,r['pt'])
        case_variant=not correct and contains(pt,r['pt'])
        forbidden=tuple(b for b in r['forbidden'] if contains(pt,b))
        if forbidden:
            tipo='VARIANTE_PROIBIDA'; gravity='ALTA'; reason=', '.join(forbidden)
        elif correct:
            tipo='OK_GRAFIA';gravity='OK';reason='Grafia canônica presente'
        elif case_variant:
            tipo='GRAFIA_CAPITALIZACAO';gravity='REVISAR';reason='Termo detectado, mas com capitalização divergente'
        elif is_exact_source(en,r['en']):
            tipo='ROTULO_EXATO_DIVERGENTE';gravity='ALTA';reason='String inglesa é o nome isolado; revisar tradução'
        elif r.get('source_verified') and _looks_like_name_misspelling(pt,r['pt']):
            tipo='POSSIVEL_GRAFIA_DIVERGENTE';gravity='REVISAR';reason='Possível erro de grafia do nome; hipótese, nunca corrigir automaticamente'
        else:
            tipo='FORMA_AUSENTE_EM_FRASE';gravity='CONTEXTUAL';reason='O nome pode ter sido omitido/parafraseado legitimamente; conferir'
        records.append({'arquivo':arquivo,'indice':indice,'rotulo_msbt':rotulo,
                        'termo_ingles':r['en'],'forma_canonica':r['pt'],
                        'acao':action,'classe':_class_of(r),'tipo':tipo,'gravidade':gravity,
                        'ingles':en,'pt_br':pt,'detalhe':reason})
    if contains(pt,'paralogo'):
        records.append({'arquivo':arquivo,'indice':indice,'rotulo_msbt':rotulo,
            'termo_ingles':'paralogo','forma_canonica':'parálogo','acao':'GRAFIA_SEMPRE_ASSIM',
            'classe':'ORTOGRAFIA_PTBR','tipo':'GRAFIA_PARALOGO','gravidade':'ALTA',
            'ingles':en,'pt_br':pt,'detalhe':'Grafia PT-BR aprovada usa acento'})
    return records

def _write_if_changed(path, data):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists() and path.read_bytes()==data:return False
    tmp=path.with_name(path.name+'.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)
    return True

def write_csv(path, rows, headers=HEADER):
    # Auditorias repetidas sem alterações não trocam timestamps nem geram
    # backups extras. Mesmo formato CSV UTF-8 com BOM do BAT21.
    import io,codecs
    b=io.StringIO(newline='')
    writer=csv.DictWriter(b,fieldnames=headers,extrasaction='ignore')
    writer.writeheader();writer.writerows(rows)
    _write_if_changed(path,codecs.BOM_UTF8+b.getvalue().encode('utf8'))

def audit_completed(root, fail_invalid=True):
    # NUNCA escreve em saida/, cache/ ou em arquivos .estado.json.
    import revisar_codex_cenas_low_agrupado_v22 as engine
    import hashlib
    from collections import Counter
    verify_glossary((root/'GLOSSARIO.txt').read_text(encoding='utf-8-sig'))
    en_dir=root/'ingles'; out_dir=root/'saida'/'romfs'/'Msg'/'USen'
    report_dir=root/'relatorios';target=report_dir/'TERMINOLOGIA_BAT22'
    if not en_dir.is_dir() or not out_dir.is_dir() or not report_dir.is_dir():
        raise FileNotFoundError('Faltam ingles/, saida/romfs/Msg/USen/ ou relatorios/. Nada foi alterado.')
    original=engine.pair_files(en_dir); finished=engine.pair_files(out_dir)
    observations=[];issues_all=[];problems=[];count=0;messages=0
    for filename,path in sorted(finished.items()):
        statefile=report_dir/(filename+'.estado.json')
        csvfile=report_dir/(filename+'.csv')
        if filename not in original or not statefile.is_file() or not csvfile.is_file():
            problems.append(filename+': sem original EN ou checkpoint/CSV completo')
            continue
        try:
            state=json.loads(statefile.read_text(encoding='utf-8'))
            raw_out=path.read_bytes()
            if state.get('simulacao'):
                raise ValueError('checkpoint de simulação, não é revisão concluída')
            if state.get('hash_saida')!=hashlib.sha256(raw_out).hexdigest():
                raise ValueError('hash de saida nao corresponde ao checkpoint')
            en_raw=engine.z_decompress(original[filename].read_bytes())
            pt_raw=engine.z_decompress(raw_out)
            a=engine.decode_messages(en_raw);b=engine.decode_messages(pt_raw)
            if len(a)!=len(b):raise ValueError('quantidades EN/PT diferentes')
            labels=engine.decode_labels(en_raw)
            count+=1;messages+=len(a)
            for idx,(en_b,pt_b) in enumerate(zip(a,b)):
                if engine.is_binary(en_b) or engine.is_binary(pt_b):continue
                en=engine.to_text(en_b);pt=engine.to_text(pt_b)
                for observation in audit_one(en,pt,filename,idx,labels[idx] or ''):
                    observations.append(observation)
                    if observation['gravidade']!='OK':issues_all.append(observation)
        except Exception as exc:
            problems.append(filename+': '+str(exc))
    if problems and fail_invalid:
        # Falha estrutural: não gera lista incompleta que passe por verificada.
        raise RuntimeError('AUDITORIA INTERROMPIDA; checkpoints/arquivos inconsistentes: '+
                          '; '.join(problems[:8])+ (' ...' if len(problems)>8 else ''))
    from collections import Counter
    write_csv(target/'CATALOGO_REGRAS_CANONICAS.csv',rule_catalog(),RULE_HEADER)
    write_csv(target/'OCORRENCIAS_VERIFICADAS.csv',observations,AUDIT_HEADER)
    write_csv(target/'PENDENCIAS_NOMES_FIXOS.csv',issues_all,AUDIT_HEADER)
    write_csv(target/'PROBLEMAS_INTEGRIDADE.csv', [{'arquivo':p} for p in problems],['arquivo'])
    stat=Counter(v['tipo'] for v in observations)
    by_term=Counter(v['termo_ingles'] for v in issues_all)
    summary={'politica':CANONICAL_POLICY_VERSION,'arquivos_concluidos_auditados':count,
          'entradas_examinadas':messages,'termos_fixos':len(FIXED_RULES),
          'termos_contextuais_nao_travados':list(CONTEXT_DEPENDENT),
          'ocorrencias_com_termos_fixos':len(observations),'alertas_para_revisar':len(issues_all),
          'tipos':dict(stat),'alertas_por_termo':dict(by_term),
          'problemas_estruturais':problems,
          'observacao':'Auditoria sem IA e sem correcao automatica. Ausencia em frase nao prova erro.'}
    _write_if_changed(target/'RESUMO.json',json.dumps(summary,ensure_ascii=False,indent=2).encode('utf-8'))
    print(f'AUDITORIA BAT22 SEM CODEX: {count} arquivos, {messages} entradas, '
          f'{len(observations)} ocorrencias monitoradas, {len(issues_all)} alertas.',flush=True)
    print('  Tipos:',dict(stat),flush=True)
    print('  NENHUM arquivo .msbt.zst, cache, checkpoint ou GLOSSARIO foi modificado.',flush=True)
    print('  CSVs em:',target,flush=True)
    return summary

def print_catalog():
    print('BAT22 - lista fechada e ordenada de regras:',flush=True)
    for r in rule_catalog():
        print(f" {r['prioridade']}. {r['termo_ingles']} -> {r['forma_canonica_ptbr']} "
              f"({r['acao']})",flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description='BAT22: auditoria sem tokens de nomes canônicos aprovados')
    ap.add_argument('--raiz',default=str(ROOT))
    ap.add_argument('--listar',action='store_true')
    arg=ap.parse_args()
    try:
        if arg.listar:print_catalog()
        else:audit_completed(Path(arg.raiz).resolve())
    except Exception as ex:
        ap.exit(1,'ERRO BAT22: '+str(ex)+'\n')
