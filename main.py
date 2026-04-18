#!/usr/bin/env python3
"""
taking-over-itba
================
Nada que ver por acá... o sí?

Tip: la historia siempre deja huellas.
"""

import time
import sys

def countdown(seconds=10):
    print("\n" + "="*40)
    print("  TAKING OVER ITBA")
    print("="*40)
    print()
    
    for i in range(seconds, 0, -1):
        sys.stdout.write(f"\r  Iniciando en {i}...")
        sys.stdout.flush()
        time.sleep(1)
    
    print("\r  " + " "*30)
    print()
    print("  █░█ █▀▀ █░░ █░░ █▀█")
    print("  █▀█ ██▄ █▄▄ █▄▄ █▄█")
    print()
    print("  ██╗████████╗██████╗  █████╗ ")
    print("  ██║╚══██╔══╝██╔══██╗██╔══██╗")
    print("  ██║   ██║   ██████╔╝███████║")
    print("  ██║   ██║   ██╔══██╗██╔══██║")
    print("  ██║   ██║   ██████╔╝██║  ██║")
    print("  ╚═╝   ╚═╝   ╚═════╝ ╚═╝  ╚═╝")
    print()
    print("  > Hello ITBA! 👋")
    print("  > Esto es solo una demo de OSINT.")
    print("  > No se asunten.")
    print()
    print("="*40)

if __name__ == "__main__":
    countdown()
