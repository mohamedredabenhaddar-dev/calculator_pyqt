"""
Calculatrice avec PyQt5
Projet scolaire - OFPPT

Installation nécessaire :
    pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QLineEdit, QPushButton, QSizePolicy
)
from PyQt5.QtCore import Qt


class Calculatrice(QWidget):
    def __init__(self):
        super().__init__()
        self.expression = ""
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Calculatrice - PyQt5")
        self.setFixedSize(320, 420)
        self.setStyleSheet("background-color: #1e1e2f;")

        layout_principal = QVBoxLayout()
        self.creer_ecran(layout_principal)

        layout_boutons = QGridLayout()
        self.creer_boutons(layout_boutons)

        layout_principal.addLayout(layout_boutons)
        self.setLayout(layout_principal)

    def creer_ecran(self, layout):
        """Crée l'écran d'affichage"""
        self.ecran = QLineEdit()
        self.ecran.setReadOnly(True)
        self.ecran.setAlignment(Qt.AlignRight)
        self.ecran.setFixedHeight(70)
        self.ecran.setStyleSheet("""
            QLineEdit {
                background-color: #2b2b3d;
                color: white;
                font-size: 26px;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        layout.addWidget(self.ecran)

    def creer_boutons(self, layout):
        """Crée tous les boutons de la calculatrice"""
        boutons = [
            ("C", 0, 0, "#e74c3c"), ("(", 0, 1, "#3f3f55"), (")", 0, 2, "#3f3f55"), ("/", 0, 3, "#f39c12"),
            ("7", 1, 0, "#3f3f55"), ("8", 1, 1, "#3f3f55"), ("9", 1, 2, "#3f3f55"), ("*", 1, 3, "#f39c12"),
            ("4", 2, 0, "#3f3f55"), ("5", 2, 1, "#3f3f55"), ("6", 2, 2, "#3f3f55"), ("-", 2, 3, "#f39c12"),
            ("1", 3, 0, "#3f3f55"), ("2", 3, 1, "#3f3f55"), ("3", 3, 2, "#3f3f55"), ("+", 3, 3, "#f39c12"),
            ("0", 4, 0, "#3f3f55"), (".", 4, 1, "#3f3f55"), ("⌫", 4, 2, "#e67e22"), ("=", 4, 3, "#27ae60"),
        ]

        for (texte, ligne, colonne, couleur) in boutons:
            bouton = QPushButton(texte)
            bouton.setFixedHeight(60)
            bouton.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            bouton.setStyleSheet(f"""
                QPushButton {{
                    background-color: {couleur};
                    color: white;
                    font-size: 18px;
                    border-radius: 8px;
                }}
                QPushButton:hover {{
                    background-color: #555577;
                }}
            """)
            bouton.clicked.connect(lambda checked, t=texte: self.on_click(t))
            layout.addWidget(bouton, ligne, colonne)

    def on_click(self, valeur):
        """Gère le clic sur un bouton"""
        if valeur == "C":
            self.expression = ""
        elif valeur == "⌫":
            self.expression = self.expression[:-1]
        elif valeur == "=":
            try:
                resultat = str(eval(self.expression))
                self.expression = resultat
            except Exception:
                self.expression = "Erreur"
        else:
            self.expression += valeur

        self.ecran.setText(self.expression)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    fenetre = Calculatrice()
    fenetre.show()
    sys.exit(app.exec_())
