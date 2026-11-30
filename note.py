class Note:
    def __init__(self, etudiant, matiere, valeur):
        self.etudiant = etudiant
        self.matiere = matiere
        self.valeur = valeur

    def __str__(self):
        return f"{self.etudiant.nom} - {self.matiere} : {self.valeur}"