from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue dans la gestion des étudiants et des notes")


if __name__ == "__main__":
    afficher_message()
    e = Etudiant(1, "Ben Salah", "Ali")
    n = Note(e, "DevOps", 15.5)
    print(e)
    print(n)
