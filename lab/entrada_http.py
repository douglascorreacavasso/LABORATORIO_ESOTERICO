"""Validação de JSON na fronteira HTTP: sem ambiguidades, não finitos ou profundidade excessiva."""
import json
import math

def decodificar(raw):
    def pares(items):
        d = {}
        for k, v in items:
            if k in d: raise ValueError('Chave JSON repetida')
            d[k] = v
        return d
    def real(s):
        v = float(s)
        if not math.isfinite(v): raise ValueError('Número não finito')
        return v
    def invalido(s): raise ValueError('Número não finito')
    try:
        d = json.loads(raw.decode('utf-8'), object_pairs_hook=pares, parse_float=real, parse_constant=invalido)
    except (RecursionError, UnicodeError) as e:
        raise ValueError('JSON inválido ou profundo demais') from e
    if not isinstance(d, dict): raise ValueError('Objeto JSON obrigatório')
    stack = [(d, 0)]; count = 0
    while stack:
        v, depth = stack.pop(); count += 1
        if depth > 40 or count > 50000: raise ValueError('JSON complexo demais')
        if isinstance(v, dict):
            for k, x in v.items():
                k.encode('utf-8'); stack.append((x,depth+1))
        elif isinstance(v, list): stack.extend((x,depth+1) for x in v)
        elif isinstance(v,str): v.encode('utf-8')
    return d
