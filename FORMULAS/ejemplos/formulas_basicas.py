#!/usr/bin/env python3
"""Calculadora didáctica de fórmulas matemáticas básicas."""

from __future__ import annotations

import argparse
import math


def recta(x1, y1, x2, y2):
    if x2 == x1:
        return {"tipo": "vertical", "ecuacion": f"x = {x1}"}
    m = (y2 - y1) / (x2 - x1)
    b = y1 - m * x1
    return {"m": m, "b": b, "ecuacion": f"y = {m}x + {b}"}


def cuadratica(a, b, c):
    if a == 0:
        raise ValueError("a no puede ser 0")
    delta = b * b - 4 * a * c
    xv = -b / (2 * a)
    yv = a * xv * xv + b * xv + c
    if delta >= 0:
        r1 = (-b + math.sqrt(delta)) / (2 * a)
        r2 = (-b - math.sqrt(delta)) / (2 * a)
        raices = [r1, r2]
    else:
        raices = []
    return {"delta": delta, "vertice": (xv, yv), "raices_reales": raices}


def pitagoras(a=None, b=None, c=None):
    if c is None and a is not None and b is not None:
        return math.sqrt(a * a + b * b)
    if a is None and b is not None and c is not None:
        return math.sqrt(c * c - b * b)
    if b is None and a is not None and c is not None:
        return math.sqrt(c * c - a * a)
    raise ValueError("Proporciona exactamente dos lados")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("recta")
    p.add_argument("x1", type=float); p.add_argument("y1", type=float)
    p.add_argument("x2", type=float); p.add_argument("y2", type=float)

    p = sub.add_parser("cuadratica")
    p.add_argument("a", type=float); p.add_argument("b", type=float); p.add_argument("c", type=float)

    p = sub.add_parser("pitagoras")
    p.add_argument("--a", type=float); p.add_argument("--b", type=float); p.add_argument("--c", type=float)

    p = sub.add_parser("circulo")
    p.add_argument("r", type=float)

    args = ap.parse_args()
    if args.cmd == "recta":
        print(recta(args.x1, args.y1, args.x2, args.y2))
    elif args.cmd == "cuadratica":
        print(cuadratica(args.a, args.b, args.c))
    elif args.cmd == "pitagoras":
        print({"lado_faltante": pitagoras(args.a, args.b, args.c)})
    elif args.cmd == "circulo":
        r = args.r
        print({"perimetro": 2 * math.pi * r, "area": math.pi * r * r})


if __name__ == "__main__":
    main()