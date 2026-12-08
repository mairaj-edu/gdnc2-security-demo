Package **pédagogique** destiné à l’apprentissage de l’analyse de packages Python.

## Objectif

Permet de pratiquer le workflow suivant :

1. Téléchargement du package
2. Analyse avec **Bandit**
3. Analyse des dépendances avec **pip-audit**
4. Installation dans un environnement virtuel

## Attention

Ce package contient volontairement des **mauvais patterns** de sécurité (eval, exec, shell=True, pickle, yaml.load, MD5…) afin que Bandit produise des alertes.

**Il ne contient aucun code malveillant réel.** (Sont commentés à vrai dire!)

## Utilisation recommandée

```bash
# 1. Créer un environnement virtuel
python3 -m venv analyse_env
source analyse_env/bin/activate

# 2. Cloner / télécharger
git clone <url-du-repo>
cd pedago-security-demo

# 3. Analyser
bandit -r .

pip-audit

# 4. Installer (après analyse)
pip install .
