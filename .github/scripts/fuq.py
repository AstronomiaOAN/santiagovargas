#!/usr/bin/env python3
"""Descarga los datos públicos del Observatorio Geomagnético de Fúquene (FUQ, IGAC)
y los guarda en un JSON compacto que lee investigacion.html (assets/fuq.js).

La API del IGAC no permite lecturas desde otros sitios (no envía Access-Control-Allow-Origin),
así que este script corre en GitHub Actions y publica el resultado en la rama datos-fuq.

Uso: python3 fuq.py salida.json
"""
import datetime as dt
import json
import sys
import time
import urllib.request

API = 'https://monitor-fuq.igac.gov.co/api/v1/data/latest?'
LEMI = 'LEMI025_97_0001'    # variómetro: H, E, Z
GSM = 'GSM19_3079549_0001'  # magnetómetro: F


def get(query, tries=3):
    for n in range(tries):
        try:
            req = urllib.request.Request(API + query, headers={'User-Agent': 'astronomiaoan.co/santiagovargas (datos FUQ)'})
            with urllib.request.urlopen(req, timeout=40) as r:
                body = json.load(r)
            if body.get('status') != 'success':
                raise ValueError(body)
            return sorted(body['data'], key=lambda d: d['timestamp'])
        except Exception as e:  # noqa: BLE001
            if n == tries - 1:
                raise
            print(f'reintento {query}: {e}', file=sys.stderr)
            time.sleep(5 * (n + 1))


def ts(s):
    return int(dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc).timestamp())


def r(v, d=2):
    return None if v is None else round(float(v), d)


def main(out):
    lemi = get(f'limit=1442&step=1&sensor_id={LEMI}&agregado=minuto')
    gsm = get(f'limit=1442&step=1&sensor_id={GSM}&agregado=minuto')
    k = get('indice=k&limit=56')
    dh = get('indice=dh&limit=1008&step=10')
    ak = get('indice=ak&limit=30')
    dhdt = get('indice=dhdt&limit=168')
    if len(lemi) < 60 or not k:
        raise SystemExit('Muy pocos datos: no se publica nada')

    t0 = ts(lemi[0]['timestamp'])
    off = lambda s: (ts(s) - t0) // 60
    data = {
        'actualizado': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'fuente': 'Instituto Geográfico Agustín Codazzi (IGAC) · Observatorio Geomagnético de Fúquene (FUQ)',
        'mag': {
            't0': t0, 'paso': 60,
            'hez': [[off(d['timestamp']), r(d['x']), r(d['y']), r(d['z'])] for d in lemi if d['x'] is not None],
            'f': [[off(d['timestamp']), r(d['f'])] for d in gsm if d['f'] is not None],
        },
        'k': [[ts(d['timestamp']), d['k'], 1 if d.get('preliminar') else 0] for d in k if d.get('k') is not None],
        'dh': [[ts(d['timestamp']), r(d['dh'], 1), r(d.get('dh_min'), 1)] for d in dh if d.get('dh') is not None],
        'ak': [[ts(d['timestamp']), r(d['ak'], 1), 1 if d.get('preliminar') else 0] for d in ak if d.get('ak') is not None],
        'dhdt': [[ts(d['timestamp']), r(d['dhdt'], 2)] for d in dhdt if d.get('dhdt') is not None],
    }
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f"{out}: {len(data['mag']['hez'])} minutos, K {len(data['k'])}, ΔH {len(data['dh'])}, Ak {len(data['ak'])}, dH/dt {len(data['dhdt'])}")


if __name__ == '__main__':
    main(sys.argv[1])
