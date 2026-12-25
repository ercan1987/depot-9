"""Dreiecke mit Tiefenpuffer zeichnen (ohne Perspektive). Der Zeichner raster.c wird beim ersten Lauf mit gcc uebersetzt."""
import ctypes
import os
import subprocess

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
SO = "/tmp/figur_raster.so"
_lib = None


def zeichne(punkte, dreiecke, breite, hoehe):
    """punkte: (n, 3) mit Spalte, Zeile, Tiefe (groesser = naeher). Liefert Tiefenbild und je Pixel das vorderste Dreieck (-1 = leer)."""
    global _lib
    if _lib is None:
        if not os.path.exists(SO) or os.path.getmtime(SO) < os.path.getmtime(HIER + "/raster.c"):
            subprocess.run(["gcc", "-O3", "-march=native", "-shared", "-fPIC", "-o", SO, HIER + "/raster.c", "-lm"], check=True)
        _lib = ctypes.CDLL(SO)
    P = np.ascontiguousarray(punkte, np.float32)
    T = np.ascontiguousarray(dreiecke, np.int32)
    zb = np.full((hoehe, breite), -1e9, np.float32)
    idb = np.full((hoehe, breite), -1, np.int32)
    _lib.raster(len(T), P.ctypes.data_as(ctypes.c_void_p), T.ctypes.data_as(ctypes.c_void_p), breite, hoehe,
                zb.ctypes.data_as(ctypes.c_void_p), idb.ctypes.data_as(ctypes.c_void_p))
    return zb, idb
