from pathlib import Path
import tkinter as tk
from tkinter import scrolledtext
# import time
import asyncio


class DirectoryLister:
    def __init__(self, startingDirectoryPath):
        """
        Constructeur
        paramètre :
            startingDirectoryPath : chemin du repertoire racine du lister
        """
        self.__startingDirectory = Path(startingDirectoryPath)

    def list(self, bar=None, txt=None):
        """
        Listage récursif du répertoire racine de l'objet courant
        paramètres optionnels :
            bar : barre de progression (si None, pas de mise à jour)
            txt : zone de texte (si None, affichage dans le terminal)
        retour :
            taille du répertoire exprimée en octets
        """
        return self.recursiveList(self.__startingDirectory, "", bar, txt)

    def recursiveList(self, file, indent, bar, txt):
        if file.is_dir() and not file.is_symlink():
            size = 0
            for child in file.iterdir():
                if txt is not None:
                    txt.insert(tk.END, indent + "+ " + file.name + ":\n")
                else:
                    print(indent + "+ " + file.name + ":")
                try:
                    size += self.recursiveList(child, indent + "    ", bar, txt)
                except PermissionError:
                    print(indent + "- " + file.name + " permission error")
            return size
        elif file.is_file() and not file.is_symlink():
            file_size = file.stat().st_size
            if bar is not None:
                bar.step(file_size / (1024 * 1024))
            if txt is not None:
                txt.insert(tk.END, indent + file.name + ' ' + str(file_size) + " octets\n")
            else:
                print(indent + file.name + ' ' + str(file_size) + " octets")
            return file_size
        return 0


if __name__ == '__main__':
    # Initialisation d'un DirectoryLister avec comme chemin la racine de votre répertoire personnel :
    lister = DirectoryLister(Path.home())
    # Erreur car on a pas les permissions :
    # PermissionError: [Errno 13] Permission denied: '/home/bib/nourrit/.private'

    # Appel à la méthode list qui affichera le contenu du répertoire ainsi que la place occupée en mémoire :
    size_mio = lister.list() / (1024 * 1024)
    print(str(size_mio) + " Mio")
