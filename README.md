# ResumeShare — Plateforme de partage de résumés de cours

Application de bureau (Tkinter + PostgreSQL) permettant de publier, consulter,
commenter et modérer des résumés de cours, avec un système de points, de niveaux
et de cosmétiques.

## Prérequis

- **Python ≥ 3.12** (le code utilise des f-strings imbriquées ; le `venv` fourni est en 3.14).
- **Tkinter** (module `tkinter`) — souvent fourni avec Python, sinon à installer
  via le système (`sudo dnf install python3-tkinter` sur Fedora,
  `sudo apt install python3-tk` sur Debian/Ubuntu).
- **PostgreSQL** : un serveur accessible, avec une base de données et un
  utilisateur disposant des droits de création de tables (le code exécute
  `db/create.sql` puis `db/init.sql` à chaque lancement).
- Les paquets Python : `psycopg2` (ou `psycopg2-binary`) et `python-dotenv`.

### Installation des dépendances

```bash
# Depuis la racine du dépôt
python3 -m venv venv          # le dépôt en contient déjà un, optionnel
source venv/bin/activate
pip install -r requirements.txt
```

### Préparer la base de données

```bash
createdb projetinfoh303          # ou le nom choisi dans .env
```

Les tables et les données d'exemple (dossier `data/`) sont (re)créées
automatiquement au démarrage par `Session.create()` — inutile de lancer les
scripts SQL à la main.

## Configuration : le fichier `src/.env`

Le fichier `src/.env` contient les paramètres de connexion à PostgreSQL. Adapte
chaque valeur à ton installation :

| Variable      | Description                                   | Exemple            |
|---------------|-----------------------------------------------|--------------------|
| `DB_NAME`     | Nom de la base de données                      | `projetinfoh303`   |
| `DB_USER`     | Utilisateur PostgreSQL                         | `georges`          |
| `DB_PASSWORD` | Mot de passe de cet utilisateur                | `ton_mot_de_passe` |
| `DB_HOST`     | Hôte du serveur PostgreSQL                     | `localhost`        |
| `DB_PORT`     | Port du serveur PostgreSQL                     | `5432`             |

**À modifier impérativement** : `DB_USER` et `DB_PASSWORD` (et `DB_NAME` si tu
n'utilises pas `projetinfoh303`). La valeur `ton_mot_de_passe` n'est qu'un
gabarit.

Exemple de `src/.env` :

```dotenv
DB_NAME=projetinfoh303
DB_USER=mon_utilisateur
DB_PASSWORD=mon_vrai_mot_de_passe
DB_HOST=localhost
DB_PORT=5432
```

> ⚠️ Le fichier `.env` contient un mot de passe : ne le committe pas avec une
> vraie valeur.

## Lancer l'application

```bash
cd src
python app.py
```

> ℹ️ Le code charge les scripts SQL via des chemins absolus
> (`/home/ferdinand/DataBase/db/...` dans `src/db.py`). Si tu clones le projet
> ailleurs, remplace ces chemins par l'emplacement réel du dépôt sur ta machine.

## Structure du projet

```
.
├── data/      # Données d'exemple chargées dans la base (xml, csv, json)
├── db/        # Scripts SQL : create.sql (schéma), init.sql (données),
│              #               update_lvl*.sql (recalcul points/niveaux)
├── src/
│   ├── app.py          # Interface Tkinter, point d'entrée
│   ├── db.py           # Classe Session : logique métier + accès PostgreSQL
│   ├── date_handler.py # Calculs de dates pour les leaderboards
│   └── .env            # Paramètres de connexion (à configurer)
└── venv/      # Environnement virtuel (ignoré par git)
```
