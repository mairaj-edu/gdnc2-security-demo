"""
Fichier contenant volontairement des patterns
que Bandit signale (à des fins purement pédagogiques).
"""

import pickle
import yaml

def unsafe_eval(expression: str):
    """
    Exemple pédagogique : utilisation de eval
    (Bandit B307)
    """
    return eval(expression)

def unsafe_exec(code: str):
    """
    Exemple pédagogique : utilisation de exec
    (Bandit B102)
    """
    exec(code)

def unsafe_pickle(data: bytes):
    """
    Exemple pédagogique : désérialisation pickle
    (Bandit B301)
    """
    return pickle.loads(data)

def unsafe_yaml(content: str):
    """
    Exemple pédagogique : yaml.load sans SafeLoader
    (Bandit B506)
    """
    return yaml.load(content)
