"""Fonctions utilitaires (exemples pédagogiques)."""

import subprocess
import hashlib

def run_command(cmd: str) -> str:
    """
    Exemple pédagogique : utilisation de shell=True
    (détecté par Bandit – B602)
    """
    result = subprocess.check_output(cmd, shell=True, text=True)
    return result

def weak_hash(data: bytes) -> str:
    """
    Exemple pédagogique : utilisation de MD5
    (détecté par Bandit – B303 / B324)
    """
    return hashlib.md5(data).hexdigest()
