class Etudiant:
    def __init__(self, id, nom, prenom):
        self.id = id
        self.nom = nom
        self.prenom = prenom

    def __str__(self):
        return f"Etudiant {self.id} : {self.prenom} {self.nom}"

class GestionEtudiants:
    def __init__(self):
        self.etudiants = []

    def ajouter(self, etudiant):
        self.etudiants.append(etudiant)

    def supprimer(self, id):
        self.etudiants = [e for e in self.etudiants if e.id != id]

    def afficher(self):
        for e in self.etudiants:
            print(e)
