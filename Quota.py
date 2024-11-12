import tkinter as tk
from tkinter import scrolledtext
from tkinter import ttk
from pathlib import Path
from concurrent.futures import *

from DirectoryLister import DirectoryLister


class Quota(tk.Frame):
    executor = ThreadPoolExecutor(max_workers=2)

    def __init__(self, root):
        tk.Frame.__init__(self, root)
        root.title('Quota')
        root.protocol("WM_DELETE_WINDOW", lambda: root.destroy())
        root.geometry("800x600")
        # ajoutez ici les différents éléments de l'interface
        self.txt = tk.scrolledtext.ScrolledText(root, width=97, height=30)
        self.progressBar = ttk.Progressbar(root, mode='indeterminate', maximum=5000)
        self.label = tk.Label(root, text='Espace utilisé : 0Mio / 5000 Mio')
        self.runButton = tk.Button(root, text="Run", command=self.onRun)

        self.txt.grid(column=0, row=0, columnspan=2)
        self.runButton.grid(column=0, row=3, columnspan=2)
        self.label.grid(column=0, row=2, columnspan=2)
        self.progressBar.grid(column=0, row=1, columnspan=2)

    def onRun(self):
        self.runButton.config(state='disabled')
        self.progressBar.start()
        self.label.config(text='Calcul en cours')
        lister = DirectoryLister(Path.home())
        future = Quota.executor.submit(lister.list, self.progressBar, self.txt)

        future.add_done_callback(self.stop)

        # Que se passe-t-il maintenant lors du clic sur le bouton run ?
        # -> la barre de progression ne bouge plus et le repertoir est listé dans le terminal

    def stop(self, future: Future):
        size = future.result() / (1024 * 1024)

        self.progressBar.stop()
        self.progressBar['value'] = future.result() / 5000

        self.label.config(text=f"{round(size, 2)} Mo / 5 000 Mo")

        self.runButton.config(state='normal')


if __name__ == '__main__':
    root = tk.Tk()
    quota = Quota(root)
    root.mainloop()
