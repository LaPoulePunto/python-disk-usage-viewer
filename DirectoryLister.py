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

    def list(self, bar, txt):
        """
        Listage récursif du répertoire racine de l'objet courant
        retour :
            taille du répertoire exprimée en Mio
        """
        return self.recursiveList(self.__startingDirectory, "", bar, txt)

    def recursiveList(self, file, indent, bar, txt):
            if file.is_dir() and not file.is_symlink():
                print(indent + "- " + file.name)
                size = 0
                for child in file.iterdir():
                    print(indent + "+ " + file.name)
                    txt.insert(tk.END, indent + "+ " + file.name + ":\n")
                    try:
                        size += self.recursiveList(child, indent + "    ", bar, txt)
                    except PermissionError:
                        print(indent + "- " + file.name + " permission error")
                return size
            elif file.is_file() and not file.is_symlink():
                print(indent + file.name + ' ' + str(file.stat().st_size) + " octets")
                bar.step(file.stat().st_size / (1024*1024))
                txt.insert(tk.END, indent + file.name + ' ' + str(file.stat().st_size) + " octets\n")
                return Path(file).stat().st_size
            return 0


if __name__ == '__main__':
    # Initialisation d'un DirectoryLister avec comme chemin la racine de votre répertoire personnel :
    #lister = DirectoryLister(Path.home())
    lister = DirectoryLister("/home/bib/nourrit")
    # Erreur car on a pas les permissions :
    # PermissionError: [Errno 13] Permission denied: '/home/bib/nourrit/.private'

    # Appel à la méthode list qui affichera le contenu du répertoire ainsi que la place occupée en mémoire :
    print(str(lister.list() / (1024 * 1024)) + " Mio")
