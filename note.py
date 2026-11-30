class Note:
    def __init__(self, etudiant, matiere, valeur):
        self.etudiant = etudiant
        self.matiere = matiere
        self.valeur = valeur

    def __str__(self):
        return f"{self.etudiant.nom} - {self.matiere} : {self.valeur}"

class GestionNotes:
    def __init__(self):
        self.notes = []

    def ajouter(self, note):
        self.notes.append(note)

    def afficher(self):
        for n in self.notes:
            print(n)

    def moyenne(self):
        if not self.notes:
            return 0
        return sum(n.valeur for n in self.notes) / len(self.notes)
