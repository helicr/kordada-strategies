#!/usr/bin/env python3
"""Valida indice.yaml (esquema v2): vocabulario cerrado de venues, ids únicos, total."""
import sys, yaml
MODOS={'api','api_demo','api_real','manual','no','por_confirmar'}
INSTR={'spot_cripto','xstock_convert','real','cfd','-'}
d=yaml.safe_load(open('indice.yaml'))
ids=[s['id'] for s in d['estrategias']]
assert len(ids)==len(set(ids)), 'ids duplicados'
assert d['total']==len(ids), f"total {d['total']} != {len(ids)}"
for s in d['estrategias']:
    assert 'kraken_spot' not in s, f"{s['id']}: campo v1 kraken_spot"
    for venue,v in s['venues'].items():
        assert v['modo'] in MODOS, f"{s['id']}/{venue}: modo {v['modo']!r}"
        assert v['instrumento'] in INSTR, f"{s['id']}/{venue}: instrumento {v['instrumento']!r}"
print(f"OK: {len(ids)} estrategias, esquema v2 válido")
