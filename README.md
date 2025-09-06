# Projet IA – Prévision de la demande quotidienne

Ce projet vise à analyser des données de ventes à partir de fichiers CSV, à les stocker dans PostgreSQL, à les interroger via SQL, et à entraîner plusieurs modèles d’intelligence artificielle pour prédire la quantité de commandes par jour.

## 📁 Arborescence

```
Samantha/
│
├── Data/                  # Fichiers CSV bruts
├── Models/                # Sauvegarde du meilleur modèle IA (fichier .pkl)
├── Scripts/               # Scripts Python (ETL, requêtes, IA)
├── Data_Vis.pbix          # Tableau de bord Power BI
└── Enonce_*.pdf           # Sujet du projet
```

---

## ⚙️ Installation & Prérequis

### 1. PostgreSQL + pgAdmin

- Télécharger PostgreSQL (avec pgAdmin) depuis : https://www.postgresql.org/download/
- Pendant l’installation, noter le mot de passe attribué à l’utilisateur `postgres`.
- Ouvrir **pgAdmin**, créer une **base de données** appelée `Sales_Data`.

### 2. Configuration locale

- Aller dans les variables d'environnements et ajouter le dossier 'bin' de psql (voir sur internet)

- Installer les dépendances :
  ```bash
  pip install pandas matplotlib sqlalchemy psycopg2-binary prophet scikit-learn joblib
  ```

---

## 📦 Scripts disponibles

### 1. Import des données

**Scripts/import_data.py** :
- Lit tous les fichiers CSV dans `/Data`
- Nettoie et formate les colonnes
- Crée et remplace la table `sales` dans la base `Sales_Data`

### 2. Requêtes SQL (analyses de base)

**Scripts/sql_queries.py** :
- Nombre total de commandes
- Chiffre d'affaires global
- Produit le plus vendu
- Nombre de produits distincts

### 3. Modélisation IA

**Scripts/ai.py** :
- Entraîne 5 modèles : `Prophet`, `Random Forest`, `Gradient Boosting`, `KNN`, `Régression Linéaire`
- Évalue les performances (RMSE, MAE, R²)
- Compare les modèles
- Sauvegarde le **meilleur modèle** dans `/Models` (au format `.pkl`)
- Affiche un graphique comparatif avec Prophet

---

## 📊 Power BI

Le fichier `Data_Vis.pbix` contient un tableau de bord interactif connecté à la base PostgreSQL, permettant d'explorer les ventes selon différents axes (ville, date, produit…)

---

## ✅ Objectifs pédagogiques atteints

- Chargement et préparation de données à grande échelle
- Connexion à un SGBDR via SQLAlchemy / psycopg2
- Requêtes SQL avancées
- Préparation de données temporelles
- Implémentation de modèles de prédiction
- Sauvegarde et industrialisation de modèles
- Visualisation décisionnelle via Power BI