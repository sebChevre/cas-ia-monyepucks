# HockeyAI – Analyse prédictive et comportementale du hockey sur glace

## Objectif du projet

Exploiter le jeu de données MoneyPuck de la saison 2025 afin d'analyser les performances offensives au hockey sur glace. Le projet repose sur quatre cas d'usage complémentaires, mobilisant deux méthodes d'apprentissage supervisé et deux méthodes d'apprentissage non supervisé.

## 1. Apprentissage supervisé

### 1.1. Prédiction de la probabilité de marquer un but (xG)

**Objectif :** prédire la probabilité qu'un tir se transforme en but à partir de ses caractéristiques : distance, angle, type de tir, rebond, situation numérique et dynamique du jeu.

**Algorithme : régression logistique polynomiale**

La régression logistique est adaptée à une classification binaire (but ou absence de but) et permet d'obtenir une probabilité. La transformation polynomiale permet de modéliser des relations non linéaires et des interactions entre les variables, notamment entre la distance et l'angle du tir. Une régression logistique classique servira de référence comparative, tout comme les prédictions existantes de MoneyPuck (`xGoal`).

**Résultat attendu :** estimation de la dangerosité d'un tir et identification des situations favorables à la réalisation d'un but.

### 1.2. Prédiction de la précision des tirs

**Objectif :** prédire la probabilité qu'un tir soit cadré en fonction de ses caractéristiques techniques, géométriques et contextuelles.

**Algorithme : Random Forest**

Random Forest permet de modéliser des relations complexes et non linéaires entre les variables. L'agrégation de plusieurs arbres de décision limite le risque de surapprentissage par rapport à un arbre unique. L'analyse de l'importance des variables permet également d'identifier les facteurs prédictifs de la précision des tirs.

**Résultat attendu :** estimation de la probabilité de cadrer un tir et identification des facteurs associés à la précision technique.

## 2. Apprentissage non supervisé

### 2.1. Identification des profils de tireurs

**Objectif :** regrouper les joueurs selon leurs comportements offensifs : distance moyenne de tir, techniques privilégiées, fréquence des tirs, rebonds et attaques rapides.

**Algorithme : K-Means**

K-Means permet de segmenter les joueurs en groupes présentant des caractéristiques similaires, sans disposer de catégories prédéfinies. Sa simplicité et l'interprétabilité de ses centroïdes facilitent la caractérisation et la comparaison des profils obtenus.

**Résultat attendu :** identification de profils de joueurs, tels que les tireurs de proximité, les tireurs de longue distance ou les joueurs de transition.

### 2.2. Identification des familles de situations offensives

**Objectif :** découvrir les différentes familles de situations de tir à partir du positionnement sur la glace et de la dynamique des événements précédant le tir.

**Algorithme : Gaussian Mixture Model (GMM)**

GMM permet d'identifier des groupes de formes et de dispersions différentes, potentiellement superposés. Contrairement à K-Means, il fournit une probabilité d'appartenance à chaque groupe, ce qui est particulièrement pertinent pour des situations offensives dont les caractéristiques peuvent se chevaucher.

**Résultat attendu :** identification des familles de situations offensives et analyse de leur fréquence, de leur dangerosité et de leur efficacité respective.