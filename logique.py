import math
import heapq
from PIL import Image

class GraphImage:
    def __init__(self, image_input, width=16, height=16):
        """
        image_input: path (str) ou PIL.Image
        width, height: taille de la grille
        """
        if isinstance(image_input, str):
            self.original_image = Image.open(image_input).convert('RGB')
        else:
            self.original_image = image_input.convert('RGB')

        self.calcul_image = self.original_image.copy()
        self.calcul_image.thumbnail((width, height), Image.LANCZOS)
        self.width, self.height = self.calcul_image.size
        self.pixels = self.calcul_image.load()
        print(f"Moteur prêt. Calculs sur une grille de {self.width}x{self.height} pixels.")
    def get_cout(self, p1, p2):
        """Calcule la différence de couleur entre deux pixels (poids > 0)."""
        # p1 et p2 sont des tuples (x,y)
        r1, g1, b1 = self.pixels[p1]
        r2, g2, b2 = self.pixels[p2]
        distance = math.sqrt((r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2)
        return distance

    def get_voisins(self, x, y):
        """Retourne les voisins en 4-connexité."""
        voisins = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                voisins.append((nx, ny))

        return voisins

    def heuristique(self, current, end, mode="manhattan"):
        """Heuristique : 'manhattan' ou 'euclidienne'."""
        dx = abs(current[0] - end[0])
        dy = abs(current[1] - end[1])
        if mode.lower().startswith("e"):
            return math.hypot(dx, dy)
        return dx + dy

    def dijkstra(self, start, end):
        """Dijkstra. Retourne (chemin, coût, noeuds_visités)."""
        if start == end:
            return [start], 0.0, 0

        heap = [(0.0, start)]
        distances = {start: 0.0}
        parents = {start: None}
        visites = set()

        while heap:
            dist_u, u = heapq.heappop(heap)
            if u in visites:
                continue
            visites.add(u)

            if u == end:
                chemin = self.reconstruire_chemin(parents, end)
                return chemin, distances[end], len(visites)

            ux, uy = u
            for v in self.get_voisins(ux, uy):
                w = self.get_cout((ux, uy), v)
                nd = dist_u + w
                if v not in distances or nd < distances[v]:
                    distances[v] = nd
                    parents[v] = u
                    heapq.heappush(heap, (nd, v))

        return [], float("inf"), len(visites)

    def a_star(self, start, end, heur="manhattan"):
        """A* avec heuristique paramétrable. Retourne (chemin, coût, noeuds_visités)."""
        if start == end:
            return [start], 0.0, 0

        open_heap = []
        g_score = {start: 0.0}
        f_score = {start: self.heuristique(start, end, heur)}
        parents = {start: None}
        heapq.heappush(open_heap, (f_score[start], start))
        visites = set()

        while open_heap:
            f_u, u = heapq.heappop(open_heap)
            if u in visites:
                continue
            visites.add(u)

            if u == end:
                chemin = self.reconstruire_chemin(parents, end)
                return chemin, g_score[end], len(visites)

            ux, uy = u
            for v in self.get_voisins(ux, uy):
                tentative_g = g_score[u] + self.get_cout((ux, uy), v)
                if v not in g_score or tentative_g < g_score[v]:
                    parents[v] = u
                    g_score[v] = tentative_g
                    f_score[v] = tentative_g + self.heuristique(v, end, heur)
                    heapq.heappush(open_heap, (f_score[v], v))

        return [], float("inf"), len(visites)

    def reconstruire_chemin(self, parents, current):
        """Remonte la chaîne des parents."""
        chemin = []
        while current is not None:
            chemin.append(current)
            current = parents.get(current)
        return chemin[::-1]