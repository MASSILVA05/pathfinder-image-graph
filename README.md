====================================================
Algorithmique Avancée – Mini-Projet
Graphes et Image (Dijkstra et A*)
====================================================

Nom : Djennadi Massilva
Filière : DBL3 Mathématiques / Informatique
Matière : Algorithmique Avancée
Université : Université Paris Cité
Année : 2025–2026

====================================================
1. Description
====================================================

Une image est modélisée comme un graphe implicite où chaque pixel
représente un sommet. Les algorithmes de Dijkstra et A* sont utilisés
pour calculer le plus court chemin entre deux pixels sélectionnés
interactivement via une interface graphique.

Le coût entre deux pixels adjacents est calculé par la distance
RGB : cost(p1, p2) = √((R1−R2)² + (G1−G2)² + (B1−B2)²)

====================================================
2. Contenu du dépôt
====================================================

pathfinder-image-graph/
├── README.md
├── interface.py              # Interface graphique Tkinter
├── logique.py                # Algorithmes Dijkstra et A*
├── Mona_Lisa.png             # Image de test principale
├── Mona_LisaColor.png        # Image couleur
├── Mona_Lisa-677x1024.jpeg   # Image originale
└── Djennadi_MiniProjet.pdf   # Compte rendu

====================================================
3. Algorithmes implémentés
====================================================

- Dijkstra     : solution de référence, garantit l'optimalité
- A* Manhattan : heuristique admissible, 4-connexité
- A* Euclidien : heuristique admissible, distance géométrique

====================================================
4. Prérequis
====================================================

Python 3.9 ou supérieur.

Installation recommandée sous Ubuntu / WSL :

    sudo apt update
    sudo apt install -y python3-tk python3-pil python3-pil.imagetk

====================================================
5. Exécution
====================================================

    python3 interface.py

====================================================
6. Utilisation
====================================================

- Charger une image
- Sélectionner l'algorithme (Dijkstra ou A*) et l'heuristique
- Cliquer sur le pixel de départ (vert) puis d'arrivée (rouge)
- Visualiser le chemin optimal et les statistiques de performance

====================================================
7. Documentation
====================================================

Le compte rendu détaillé se trouve dans :
Djennadi_MiniProjet.pdf
