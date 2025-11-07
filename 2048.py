import tkinter as tk
from tkinter import messagebox, filedialog
import random, json, os, inspect


class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048")

        path=os.path.realpath(os.path.abspath(os.path.split(inspect.getfile(inspect.currentframe()))[0]))
        root.iconphoto(False, tk.PhotoImage(file=f"{path}/icon.png"))

        self.high_score = 0

        # Couleurs légères
        self.colors = {
            0: "#CDC1B4", 2: "#EEE4DA", 4: "#EDE0C8", 8: "#F2B179",
            16: "#F59563", 32: "#F67C5F", 64: "#F65E3B", 128: "#EDCF72",
            256: "#EDCC61", 512: "#EDC850", 1024: "#EDC53F", 2048: "#EDC22E"
        }

        """
        # Couleurs vives
        self.colors = {
            0: "#CDC1B4", 2: "#FFD700", 4: "#FFA500", 8: "#FF8C00",
            16: "#FF6347", 32: "#FF4500", 64: "#FF0000", 128: "#FF1493",
            256: "#FF69B4", 512: "#FF1493", 1024: "#FF00FF", 2048: "#8A2BE2"
        }
        """

        self.board = [[0] * 4 for _ in range(4)]
        self.score = 0

        self.create_widgets()
        self.place_random_tile()
        self.update_board()

        self.root.bind("<Left>", lambda event: self.move_left())
        self.root.bind("<Right>", lambda event: self.move_right())
        self.root.bind("<Up>", lambda event: self.move_up())
        self.root.bind("<Down>", lambda event: self.move_down())

    def create_widgets(self):
        self.canvas = tk.Canvas(self.root, width=400, height=400, bg="#BBADA0")
        self.canvas.pack()

        self.score_label = tk.Label(self.root, text="Score: 0", font=("Helvetica", 16), bg="#BBADA0")
        self.score_label.pack()

    def place_random_tile(self):
        empty_tiles = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == 0]
        if empty_tiles:
            i, j = random.choice(empty_tiles)
            self.board[i][j] = 2 if random.random() < 0.9 else 4

    def update_board(self):
        self.canvas.delete("tile")
        for i in range(4):
            for j in range(4):
                value = self.board[i][j]
                x1, y1 = j * 100, i * 100
                x2, y2 = x1 + 100, y1 + 100
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=self.colors[value], tags="tile")
                if value != 0:
                    self.canvas.create_text(x1 + 50, y1 + 50, text=str(value), font=("Helvetica", 24, "bold"), tags="tile")
        if self.score > self.high_score:
            self.high_score = self.score
        self.score_label.config(text=f"Score: {self.score} | High score : {self.high_score}")

    def move_left(self):
        for i in range(4):
            self.board[i] = self.combine_tiles(self.board[i])
        self.place_random_tile()
        self.update_board()
        if self.check_win():
            self.show_win_animation()
        elif self.check_loss():
            self.show_loss_animation()

    def move_right(self):
        for i in range(4):
            self.board[i] = self.combine_tiles(self.board[i][::-1])[::-1]
        self.place_random_tile()
        self.update_board()
        if self.check_win():
            self.show_win_animation()
        elif self.check_loss():
            self.show_loss_animation()

    def move_up(self):
        self.board = [list(x) for x in zip(*self.board)]
        for i in range(4):
            self.board[i] = self.combine_tiles(self.board[i])
        self.board = [list(x) for x in zip(*self.board)]
        self.place_random_tile()
        self.update_board()
        if self.check_win():
            self.show_win_animation()
        elif self.check_loss():
            self.show_loss_animation()

    def move_down(self):
        self.board = [list(x) for x in zip(*self.board)]
        for i in range(4):
            self.board[i] = self.combine_tiles(self.board[i][::-1])[::-1]
        self.board = [list(x) for x in zip(*self.board)]
        self.place_random_tile()
        self.update_board()
        if self.check_win():
            self.show_win_animation()
        elif self.check_loss():
            self.show_loss_animation()

    def combine_tiles(self, row):
        merged_row = [0] * 4
        current_index = 0
        for value in row:
            if value != 0:
                if merged_row[current_index] == 0:
                    merged_row[current_index] = value
                elif merged_row[current_index] == value:
                    merged_row[current_index] *= 2
                    self.score += merged_row[current_index]
                    current_index += 1
                else:
                    current_index += 1
                    merged_row[current_index] = value
        return merged_row

    def check_win(self):
        for row in self.board:
            for cell in row:
                if cell == 2048:
                    return True
        return False

    def check_loss(self):
        for i in range(4):
            for j in range(4):
                if self.board[i][j] == 0:
                    return False
                if j < 3 and self.board[i][j] == self.board[i][j+1]:
                    return False
                if i < 3 and self.board[i][j] == self.board[i+1][j]:
                    return False
        return True

    def show_win_animation(self):
        messagebox.showinfo("Félicitations!", "Vous avez atteint 2048 ! \n\n Vous pouvez toutefois continuer de jouer pour atteindre le meilleur score possible.")

    def show_loss_animation(self):
        messagebox.showinfo("Défaite", "Vous avez perdu!")
        self.reset_game()

    def reset_game(self):
        self.board = [[0] * 4 for _ in range(4)]
        self.score = 0
        self.place_random_tile()
        self.update_board()

    def save_list(self):
        return [row[:] for row in self.board]

    def open_list(self, tab):
        self.board = [row[:] for row in tab]
        self.update_board()

    def rejouer(self):
        self.reset_game()

    def aide(self):
        tk.messagebox.showinfo("Commandes","Pour jouer, vous devez cliquer sur les flèches du clavier selon la direction dans laquelle vous souhaitez jouer.")
    def apropos(self):
        tk.messagebox.showinfo("A propos","Ce projet vous a été présenté par Rafael ISTE.")
    def rules(self):
        tk.messagebox.showinfo("Règles du jeu","Le but du jeu est de faire glisser des tuiles sur une grille, pour combiner les tuiles de mêmes valeurs et créer ainsi une tuile portant le nombre 2048.\n\nLe joueur peut toutefois continuer à jouer après cet objectif atteint pour faire le meilleur score possible.")

    def sauvegarder(self):
        extensions = [("GAMER file (*.gamer)", "*.gamer")]
        file = tk.filedialog.asksaveasfile(filetypes=extensions, defaultextension=extensions, initialfile="2048")
        f=open(file.name,"w")
        donnees={"jeu":"2048", "g":self.save_list(), "Score":self.score, "High_score":self.high_score}
        json.dump(donnees,f)
        f.close()

    def ouvrir(self):
        extensions = [("GAMER file (*.gamer)", "*.gamer")]
        msg_box = tk.messagebox.askquestion("Attention","Etes-vous sûr de vouloir ouvrir une nouvelle partie ? \n (Si vous n'avez pas sauvegardé cette partie, elle sera perdue)",icon="warning")
        if msg_box == "yes":
            file = tk.filedialog.askopenfilename(filetypes=extensions, defaultextension=extensions)
            f=open(file,"r")
            donnees=json.load(f)
            if donnees["jeu"]=="2048":
                g=donnees.get("g")
                self.open_list(g)
                self.score=donnees.get("Score")
                self.high_score=donnees.get("High_score")
                self.score_label.config(text=f"Score: {self.score} | High score : {self.high_score}")
            else:
                jeu=donnees.get("jeu")
                tk.messagebox.showinfo("Erreur", f"Ce fichier ne correspond pas à la sauvegarde d'une partie 2048. C'est une sauvegarde du jeu \"{jeu}\".")
        else:
            tk.messagebox.showinfo("Annulation", "Vous avez choisi d'annuler : vous pouvez continuer votre partie actuelle.")

def main():
    root = tk.Tk()
    game = Game2048(root)
    menubar = tk.Menu(root)

    menu1 = tk.Menu(menubar, tearoff=0)
    menu1.add_command(label="Exit", accelerator="CTRL+X", command=root.destroy)
    menu1.add_command(label="New Game", accelerator="CTRL+N", command=game.rejouer)
    menu1.add_command(label="Save", accelerator="CTRL+S", command=game.sauvegarder)
    menu1.add_command(label="Open", accelerator="CTRL+O", command=game.ouvrir)
    menubar.add_cascade(label="File", menu=menu1)

    menu2 = tk.Menu(menubar, tearoff=0)
    menu2.add_command(label="How to play ?", accelerator="CTRL+H", command=game.aide)
    menu2.add_command(label="More", accelerator="CTRL+M", command=game.apropos)
    menu2.add_command(label="Rules", accelerator="CTRL+R", command=game.rules)
    menubar.add_cascade(label="Aide", menu=menu2)

    root.config(menu=menubar)

    root.bind_all("<Control-n>", lambda x: game.rejouer())
    root.bind_all("<Control-x>", lambda x: root.destroy())
    root.bind_all("<Control-s>", lambda x: game.sauvegarder())
    root.bind_all("<Control-o>", lambda x: game.ouvrir())

    root.bind_all("<Control-h>", lambda x: game.aide())
    root.bind_all("<Control-m>", lambda x: game.apropos())
    root.bind_all("<Control-r>", lambda x: game.rules())

    root.mainloop()

if __name__ == "__main__":
    main()