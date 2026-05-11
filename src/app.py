from db import Session
import tkinter as tk
from datetime import date, timedelta

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Plateforme de partage de Résumé")
        self.resizable(False,False)

        self.session = Session()
        self.session.create()

        self.container = tk.Frame(self)
        self.container.pack(expand=True, fill="both")

        self.frames = {}

        for f in (ConnexionFrame, LeaderboardFrame, MesResumesFrame, DeletedResumeFrame, InscriptionFrame, ConsultResumeFrame, ProfileFrame, ShowResumeFrame, CoursFrame, AddResumeFrame, IndexFrame, AddCoursFrame, CosmeticFrame, MesObjetsFrame, ModerationFrame):
            page_name = f.__name__
            frame = f(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("ConnexionFrame")

    def show_frame(self, page_name, **kwargs):
        frame = self.frames[page_name]

        if page_name == "ProfileFrame":
            frame.load_profile()
        elif page_name == "CoursFrame":
            frame.load_cours()
        elif page_name == "MesResumesFrame":
            frame.load_resumes()
        elif page_name == "CosmeticFrame":
            frame.load_objets()
        elif page_name == "MesObjetsFrame":
            frame.load_objets()
        elif page_name == "IndexFrame":
            frame.load_index()
        elif page_name == "ModerationFrame":
            frame.load_resumes()
        elif hasattr(frame, "update_content"):
            frame.update_content(**kwargs)
    
        frame.tkraise()

    def on_closing(self):
        self.session.deconnexion()
        self.destroy()

class ConnexionFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray", padx=10, pady=10)
        self.controller = controller

        self.error_message = tk.Label(self, text="", bg="lightgray", fg="red")
        self.error_message.pack()

        tk.Label(self, text="Pseudo :", bg="lightgray").pack()
        self.pseudo_input = tk.Entry(self)
        self.pseudo_input.pack()

        tk.Label(self, text="Mot de passe :", bg="lightgray").pack()
        self.pwd_input = tk.Entry(self, show="*")
        self.pwd_input.pack()

        tk.Button(self, text="Connexion", command=self.handle_connexion).pack(pady=10)
        tk.Button(self, text="Vers Inscription", command=lambda: controller.show_frame("InscriptionFrame")).pack()

    def handle_connexion(self):
        res = self.controller.session.connexion(self.pseudo_input.get(), self.pwd_input.get())
        if res == 0:
            print("Connexion réussie!")
            self.controller.show_frame("ProfileFrame")
        elif res == 4:
            self.error_message.config(text="Combinaison pseudo/mot de passe mauvaise")
        else:
            self.error_message.config(text=f"Error: {res}")
        

class InscriptionFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray", padx=10, pady=10)
        self.controller = controller

        self.error_message = tk.Label(self, text="", bg="lightgray", fg="red")
        self.error_message.pack()

        tk.Label(self, text="Email :", bg="lightgray").pack()
        self.email_input = tk.Entry(self)
        self.email_input.pack()

        tk.Label(self, text="Pseudo :", bg="lightgray").pack()
        self.pseudo_input = tk.Entry(self)
        self.pseudo_input.pack()

        tk.Label(self, text="Mot de passe :", bg="lightgray").pack()
        self.pwd_input = tk.Entry(self, show="*")
        self.pwd_input.pack()

        tk.Button(self, text="S'inscrire", command=self.handle_inscription).pack(pady=10)
        tk.Button(self, text="Retour Connexion", command=lambda: controller.show_frame("ConnexionFrame")).pack()


    def handle_inscription(self):
        res = self.controller.session.inscription(
            self.pseudo_input.get(),
            self.email_input.get(),
            self.pwd_input.get()
        )
        if res == 0:
            print("Inscription réussie")
            self.controller.show_frame("IndexFrame")
        else:
            self.error_message.config(text=res)

class IndexFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)

    def load_index(self):
        for w in self.container.winfo_children():
            w.destroy()

        tk.Label(self.container, text="Accueil", bg="lightgray", font=("Arial", 16)).pack(pady=10)
        tk.Label(self.container, text=f"Bienvenue dans ResumeShare, la plateforme de partage de résumés de cours", bg="lightgray").pack(pady=2)

        tk.Button(
            self.container,
            text="Profil",
            command=lambda: self.controller.show_frame("ProfileFrame")
        ).pack(pady=15)

        tk.Button(
            self.container,
            text="Consulter la liste des cours et leurs résumés",
            command=lambda: self.controller.show_frame("CoursFrame")
        ).pack(pady=15)

        tk.Button(
            self.container,
            text="Mes Résumés",
            command=lambda: self.controller.show_frame("MesResumesFrame")
        ).pack(pady=15)

        tk.Button(
            self.container,
            text="Leaderboard",
            command=lambda: self.controller.show_frame("LeaderboardFrame")
        ).pack(pady=15)

        tk.Button(
            self.container,
            text="Magasin de cosmétique",
            command=lambda: self.controller.show_frame("CosmeticFrame")
        ).pack(pady=15)

        tk.Button(
            self.container,
            text="Mes objets",
            command=lambda: self.controller.show_frame("MesObjetsFrame")
        ).pack(pady=15)

        if self.controller.session.ajoute_cours:
            tk.Button(
                self.container,
                text="Modération",
                command=lambda: self.controller.show_frame("ModerationFrame")
            ).pack(pady=15)

class MesResumesFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)

    def load_resumes(self):
        for w in self.container.winfo_children():
            w.destroy()

        tk.Label(
            self.container,
            text="Liste de vos résumés",
            bg="lightgray",
            font=("Arial", 16)
        ).pack(pady=10)

        res, resumes = self.controller.session.get_all_resumes_from_user()

        print(res)

        if res == 0:
            for resume in resumes:
                print(resume)
                resume_view = tk.Frame(self.container, bg="white")
                resume_view.pack(fill="both", expand="true", padx=20)

                titre = tk.Label(resume_view, text=resume["titre"], bg="white")
                titre.pack(pady=10, padx=20, side="left")

                tk.Button(
                    resume_view,
                    text="Consulter",
                    command=lambda resume=resume: self.controller.show_frame("ConsultResumeFrame", resume=resume)
                ).pack(pady=10, side="right", padx=20)

        tk.Button(
            self.container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=10)

class CoursFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller
        self.page = 0
        self.page_size = 5
        self.cours = []

        self.top_container = tk.Frame(self, bg="lightgray")
        self.top_container.pack(side="top", fill="x")

        self.nav_container = tk.Frame(self, bg="lightgray")
        self.nav_container.pack(side="top", fill="x")

        self.bottom_container = tk.Frame(self, bg="lightgray")
        self.bottom_container.pack(side="bottom", fill="x")

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(side="top", fill="both", expand=True)

    def load_cours(self):
        for widget in self.top_container.winfo_children():
            widget.destroy()
        for widget in self.nav_container.winfo_children():
            widget.destroy()
        for widget in self.bottom_container.winfo_children():
            widget.destroy()
        for widget in self.container.winfo_children():
            widget.destroy()

        resultat, cours = self.controller.session.consult_course()
        print(resultat)

        if resultat != 0:
            tk.Label(self, text="Erreur lors de la consultation", bg="lightgray").pack()
            return

        self.cours = cours
        self.page = 0

        tk.Label(
            self.top_container,
            text="Liste des cours",
            bg="lightgray",
            font=("Arial", 16)
        ).pack(pady=10)

        self.precedent_button = tk.Button(
            self.nav_container,
            text="Précédent",
            command=self.precedent
        )
        self.precedent_button.pack(side="left", padx=20, pady=5)

        self.page_label = tk.Label(self.nav_container, text="", bg="lightgray")
        self.page_label.pack(side="left", expand=True)

        self.suivant_button = tk.Button(
            self.nav_container,
            text="Suivant",
            command=self.suivant
        )
        self.suivant_button.pack(side="right", padx=20, pady=5)

        tk.Button(
            self.bottom_container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=15)

        print(self.controller.session.ajoute_cours)

        if self.controller.session.ajoute_cours:
            tk.Button(
                self.bottom_container,
                text="Ajouter des cours",
                command=lambda: self.controller.show_frame("AddCoursFrame")
            ).pack(pady=10)

        self.render_page()

    def render_page(self):
        for widget in self.container.winfo_children():
            widget.destroy()

        debut = self.page * self.page_size
        fin = debut + self.page_size
        page_items = self.cours[debut:fin]

        for c in page_items:
            bloc = tk.Frame(self.container, bg="white", padx=10, pady=8)
            bloc.pack(fill="x", pady=5, padx=20)

            tk.Label(bloc, text=f"Code : {c['code']}", bg="white", anchor="w").pack(fill="x")
            tk.Label(bloc, text=f"Nom : {c['nom']}", bg="white", anchor="w").pack(fill="x")
            tk.Label(bloc, text=f"Faculté : {c['faculte']}", bg="white", anchor="w").pack(fill="x")
            tk.Label(bloc, text=f"Numéro : {c['numero']}", bg="white", anchor="w").pack(fill="x")
            button_container = tk.Frame(bloc, bg="white")
            button_container.pack(fill="x", pady=(8, 0))
            tk.Button(
                button_container,
                text="Rédiger un résumé",
                command=lambda c=c: self.controller.show_frame("AddResumeFrame",cours=c)
            ).pack(side="left")
            tk.Button(
                button_container,
                text="Consulter les résumés",
                command=lambda c=c: self.controller.show_frame("ShowResumeFrame", cours=c)
            ).pack(side="right")

        total_pages = max(1, (len(self.cours) + self.page_size - 1) // self.page_size)
        self.page_label.config(text=f"Page {self.page + 1} / {total_pages}")
        self.precedent_button.config(state="normal" if self.page > 0 else "disabled")
        self.suivant_button.config(state="normal" if self.page < total_pages - 1 else "disabled")

    def precedent(self):
        if self.page > 0:
            self.page -= 1
            self.render_page()

    def suivant(self):
        total_pages = max(1, (len(self.cours) + self.page_size - 1) // self.page_size)
        if self.page < total_pages - 1:
            self.page += 1
            self.render_page()

class AddResumeFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)
        self.cours = {}

    def update_content(self, cours):
        for w in self.container.winfo_children():
            w.destroy()

        self.cours = cours
        self.public = True

        tk.Label(self.container, text=f"Ajouter un résume au cours : {cours["nom"]}", bg="lightgray", font=("Arial", 16)).pack(pady=10)

        self.message = tk.Label(self.container, text="", bg="lightgray", fg="green")
        self.message.pack(pady=10)

        tk.Label(self.container, text="Titre de votre résumé : ", bg="lightgray").pack()
        self.title_input = tk.Entry(self.container)
        self.title_input.pack()

        tk.Label(self.container, text="Votre résumé : ", bg="lightgray",pady=10).pack()

        text_frame = tk.Frame(self.container, bg="lightgray")
        text_frame.pack(fill="both", expand=True, padx=20)

        self.resume_input = tk.Text(
            text_frame,
            height=12,
            width=40,
            wrap="word"
        )
        self.resume_input.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(text_frame, command=self.resume_input.yview)
        scrollbar.pack(side='right', fill="y")

        self.resume_input.config(yscrollcommand=scrollbar.set)

        tk.Button(
            self.container,
            text="Ajouter le résumé",
            command=self.add_resume
        ).pack(pady=10)

        tk.Button(
            self.container,
            text="Retour",
            command=lambda: self.controller.show_frame("CoursFrame")
        ).pack(pady=10)

        self.privacy_button = tk.Button(
            self.container,
            text="Mettre en privée",
            command=self.change_privacy
        )

        self.privacy_button.pack(pady=10)

    def change_privacy(self):
        if self.public:
            self.privacy_button.config(text="Mettre en public")
            self.public=False
        else:
            self.privacy_button.config(text="Mettre en privée")
            self.public=True

    def add_resume(self):
        res = self.controller.session.publish_resume(self.title_input.get(), self.resume_input.get("1.0", tk.END), self.public, self.cours["code"])
        if res == 0:
            self.message.config(text="Votre résumé a été publié!")
        else:
            self.message.config(text="Erreur", fg="red")

class AddCoursFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        container = tk.Frame(self, bg="lightgray")
        container.pack(expand=True)

        tk.Label(container, text="Ajouter un cours", bg="lightgray", font=("Arial", 16)).pack(pady=10)
        
        self.message = tk.Label(container, text="", bg="lightgray", fg="green")
        self.message.pack(pady=10)  

        tk.Label(container, text="Nom", bg="lightgray").pack()
        self.nom = tk.Entry(container)
        self.nom.pack()

        tk.Label(container, text="Faculté", bg="lightgray").pack()
        self.faculte = tk.Entry(container)
        self.faculte.pack()

        tk.Label(container, text="Numéro", bg="lightgray").pack()
        self.numero = tk.Entry(container)
        self.numero.pack()

        tk.Button(
            container,
            text="Ajouter le cours",
            command=self.handle_add_cours
        ).pack(pady=10)

        tk.Button(
            container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=10)

    def handle_add_cours(self):
        res = self.controller.session.add_course(
            self.nom.get(),
            self.faculte.get(),
            self.numero.get()
        )
        if res == 0:
            print("réussi")
            self.message.config(text="Ajout réussi !")
            self.nom.delete(0, tk.END)
            self.faculte.delete(0, tk.END)
            self.numero.delete(0, tk.END)

class ProfileFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)

    def load_profile(self):
        for widget in self.container.winfo_children():
            widget.destroy()
        resultat, dico = self.controller.session.get_profile()
        print(dico)
        print("creation")

        if resultat != 0:
            tk.Label(self, text="Erreur profil", bg="lightgray").pack()
            return


        tk.Label(self.container, text="Profil", bg="lightgray", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.container, text=f"Pseudo : {dico['pseudo']}", bg="lightgray").pack(pady=2)
        tk.Label(self.container, text=f"Email : {dico['email']}", bg="lightgray").pack(pady=2)
        tk.Label(self.container, text=f"Inscription : {dico['date_inscription']}", bg="lightgray").pack(pady=2)
        points_frame = tk.Frame(self.container, bg="lightgray")
        points_frame.pack(fill="both", expand=True, padx=20)
        tk.Label(points_frame, text=f"Points : {dico['propoints']}", bg="lightgray").pack(pady=2, side="left")
        tk.Button(
            points_frame,
            text="Voir l'historique",
            command=self.voir_historique
        ).pack(pady=15, side="right")
        tk.Label(self.container, text=f"Niveau : {dico['proniveau']}", bg="lightgray").pack(pady=2)
        tk.Label(self.container, text=f"Objet : {dico['objet_actif']}", bg="lightgray").pack(pady=2)

        tk.Button(
            self.container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=15)

    def voir_historique(self):
        res, history = self.controller.session.get_points_history()
        if res != 0:
            return

        win = tk.Toplevel(self)
        win.title("Historique des points")
        win.configure(bg="lightgray")

        state = {
            "page": 0,
            "page_size": 5,
            "items": sorted(history, key=lambda h: h["date"], reverse=True),
        }

        nav = tk.Frame(win, bg="lightgray")
        nav.pack(side="top", fill="x")

        precedent_btn = tk.Button(nav, text="Précédent")
        precedent_btn.pack(side="left", padx=20, pady=5)

        page_lbl = tk.Label(nav, text="", bg="lightgray")
        page_lbl.pack(side="left", expand=True)

        suivant_btn = tk.Button(nav, text="Suivant")
        suivant_btn.pack(side="right", padx=20, pady=5)

        inner = tk.Frame(win, bg="lightgray")
        inner.pack(side="top", fill="both", expand=True)

        def render():
            for w in inner.winfo_children():
                w.destroy()
            debut = state["page"] * state["page_size"]
            fin = debut + state["page_size"]
            for entree in state["items"][debut:fin]:
                ligne = tk.Frame(inner, bg="white", bd=1, relief="solid")
                ligne.pack(fill="x", padx=10, pady=4)
                tk.Label(
                    ligne,
                    text=f"{entree['date']} — {entree['nombre']} points",
                    bg="white",
                    font=("Arial", 12),
                    anchor="w",
                    padx=12,
                    pady=8,
                ).pack(side="left", fill="x", expand=True)
            total = max(1, (len(state["items"]) + state["page_size"] - 1) // state["page_size"])
            page_lbl.config(text=f"Page {state['page'] + 1} / {total}")
            precedent_btn.config(state="normal" if state["page"] > 0 else "disabled")
            suivant_btn.config(state="normal" if state["page"] < total - 1 else "disabled")

        def precedent():
            if state["page"] > 0:
                state["page"] -= 1
                render()

        def suivant():
            total = max(1, (len(state["items"]) + state["page_size"] - 1) // state["page_size"])
            if state["page"] < total - 1:
                state["page"] += 1
                render()

        precedent_btn.config(command=precedent)
        suivant_btn.config(command=suivant)
        render()

class ShowResumeFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)

    def update_content(self, cours):
        for w in self.container.winfo_children():
            w.destroy()

        tk.Label(self.container, text=f"Liste des résumés de : {cours["nom"]}", bg="lightgray", font=("Arial", 16)).pack(pady=10)

        res, resumes = self.controller.session.get_all_resumes_from_cours(cours["code"])

        print(res)

        if res == 0:
            for resume in resumes:
                print(resume)
                resume_view = tk.Frame(self.container, bg="white")
                resume_view.pack(fill="both", expand="true", padx=20)

                titre = tk.Label(resume_view, text=resume["titre"], bg="white")
                titre.pack(pady=10, padx=20, side="left")

                tk.Button(
                    resume_view,
                    text="Consulter",
                    command=lambda resume=resume: self.controller.show_frame("ConsultResumeFrame", resume=resume)
                ).pack(pady=10, side="right", padx=20)

        tk.Button(
            self.container,
            text="Retour",
            command=lambda: self.controller.show_frame("CoursFrame")
        ).pack(pady=10)

class ConsultResumeFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)
        self.resume = {}

    def update_content(self, resume):
        for w in self.container.winfo_children():
            w.destroy()

        self.resume = resume

        self.title = tk.Label(self.container, text=resume["titre"], bg="lightgray", font=("Arial", 16))
        self.title.pack(pady=10)
        self.text_frame = tk.Frame(self.container, bg="lightgray")
        self.text_frame.pack(fill="both", expand=True, padx=20)

        self.succes = tk.Label(self.container, text="", fg="green", bg="lightgrey")
        self.succes.pack()

        self.change_title_label = tk.Label(self.container, text="Changer le titre : ", bg="lightgrey")

        self.change_title = tk.Entry(self.container)

        self.resume_input = tk.Text(
            self.text_frame,
            height=8,
            width=40,
            wrap="word"
        )

        self.resume_input.pack(side="left", fill="both", expand=True)

        self.resume_input.insert("1.0", resume["description"])

        self.resume_input.config(state="disabled")

        scrollbar = tk.Scrollbar(self.text_frame, command=self.resume_input.yview)
        scrollbar.pack(side='right', fill="y")

        tk.Label(self.container, text="Commentaires :", bg="lightgray", font=("Arial", 12), pady=5).pack()

        self.comments_frame = tk.Frame(self.container, bg="lightgray")
        self.comments_frame.pack(fill="both", expand=True, padx=20)

        self.comments_input = tk.Text(
            self.comments_frame,
            height=5,
            width=40,
            wrap="word"
        )

        self.comments_input.pack(side="left", fill="both", expand=True)

        res, comments = self.controller.session.get_comments(resume["identifiant"])
        if res == 0 and comments:
            contenu = ""
            for c in comments:
                contenu += f"{c['pseudo']} ({c['date']}) - Note : {c['note']}/20\n{c['commentaire']}\n\n"
            self.comments_input.insert("1.0", contenu.rstrip())
        else:
            self.comments_input.insert("1.0", "Aucun commentaire pour ce résumé.")

        self.comments_input.config(state="disabled")

        comments_scrollbar = tk.Scrollbar(self.comments_frame, command=self.comments_input.yview)
        comments_scrollbar.pack(side='right', fill="y")

        self.comments_input.config(yscrollcommand=comments_scrollbar.set)

        if resume["auteur"] == self.controller.session.identifiant:
            self.button_frame = tk.Frame(self.container, bg="lightgray")
            self.button_frame.pack(fill="both", expand=True)
            self.modify_button = tk.Button(
                self.button_frame,
                text="Modifier",
                command=self.modify
            )
            self.modify_button.pack(pady=10,side="left", padx=20)

            tk.Button(
                self.button_frame,
                text="Supprimer",
                command=self.delete
            ).pack(pady=10, side="right", padx=20)
        else:
            tk.Label(self.container, text="Ajouter un commentaire :", bg="lightgray", font=("Arial", 12), pady=5).pack()

            self.comment_message = tk.Label(self.container, text="", bg="lightgray", fg="green")
            self.comment_message.pack()

            tk.Label(self.container, text="Note (0-20) : ", bg="lightgray").pack()
            self.note_input = tk.Entry(self.container)
            self.note_input.pack()

            self.add_comment_frame = tk.Frame(self.container, bg="lightgray")
            self.add_comment_frame.pack(fill="both", expand=True, padx=20, pady=5)

            self.new_comment_input = tk.Text(
                self.add_comment_frame,
                height=4,
                width=40,
                wrap="word"
            )
            self.new_comment_input.pack(side="left", fill="both", expand=True)

            new_comment_scrollbar = tk.Scrollbar(self.add_comment_frame, command=self.new_comment_input.yview)
            new_comment_scrollbar.pack(side='right', fill="y")

            self.new_comment_input.config(yscrollcommand=new_comment_scrollbar.set)

            tk.Button(
                self.container,
                text="Soumettre le commentaire",
                command=self.submit_comment
            ).pack(pady=10)

        self.signaler_confirm = tk.Label(self.container, text="", bg="lightgray", fg="green")
        self.signaler_confirm.pack(pady=10)

        tk.Button(
            self.container,
            text="Signaler",
            command=self.signaler
        ).pack(pady=10)

        if resume.get("flagged") and self.controller.session.ajoute_cours:
            moderation_frame = tk.Frame(self.container, bg="lightgray")
            moderation_frame.pack(fill="both", expand=True)
            tk.Button(
                moderation_frame,
                text="Enlever le flag",
                command=self.unflag
            ).pack(pady=10, side="left", padx=20)
            tk.Button(
                moderation_frame,
                text="Supprimer",
                command=self.moderation_delete
            ).pack(pady=10, side="right", padx=20)

        self.retour_button = tk.Button(
            self.container,
            text="Retour",
            command=lambda: self.controller.show_frame("CoursFrame")
        )
        self.retour_button.pack(pady=10)

    def unflag(self):
        res = self.controller.session.unflag_resume(self.resume["identifiant"])
        if res == 0:
            self.controller.show_frame("ModerationFrame")
        else:
            print(res)

    def moderation_delete(self):
        res = self.controller.session.delete_resume(self.resume["identifiant"])
        if res == 0:
            self.controller.show_frame("ModerationFrame")
        else:
            print(res)

    def signaler(self):
        print("signal")
        res = self.controller.session.signal(self.resume["identifiant"])
        if res == 0:
            self.signaler_confirm.config(text="Votre signalement a bien été pris en compte, un modérateur va analyser ce résumé")
        else:
            self.signaler_confirm.config(text=f"Erreur: {res}", fg="black")

    def submit_comment(self):
        try:
            note = int(self.note_input.get())
        except ValueError:
            self.comment_message.config(text="Note non valide", fg="red")
            return

        commentaire = self.new_comment_input.get("1.0", tk.END).strip()
        if not commentaire:
            self.comment_message.config(text="Le commentaire ne peut pas être vide", fg="red")
            return

        res = self.controller.session.evaluate_resume(self.resume["identifiant"], note, commentaire)
        if res == 0:
            self.controller.show_frame("ConsultResumeFrame", resume=self.resume)
        else:
            self.comment_message.config(text="Erreur lors de l'ajout du commentaire", fg="red")

    def modify(self):
        self.title.pack_forget()
        self.change_title_label.pack(pady=10)
        self.change_title.delete(0,tk.END)
        self.change_title.pack(pady=10)
        self.text_frame.pack_forget()
        self.text_frame.pack(fill="both", expand=True, padx=20)
        self.button_frame.pack_forget()
        self.button_frame.pack(fill="both", expand=True)
        self.retour_button.pack_forget()
        self.retour_button.pack(pady=10)
        self.change_title.insert(0, self.resume["titre"])
        self.resume_input.config(state="normal")
        self.modify_button.config(text="Sauver la modification",command=self.save)
    
    def save(self):
        self.resume["titre"] = self.change_title.get()
        res = self.controller.session.edit_resume(self.resume["identifiant"], self.change_title.get(), self.resume_input.get("1.0", tk.END), self.resume["public"])
        self.title.pack(pady=10)
        self.title.config(text=self.change_title.get())
        self.text_frame.pack_forget()
        self.text_frame.pack(fill="both", expand=True, padx=20)
        self.resume_input.config(state="disabled")
        self.button_frame.pack_forget()
        self.button_frame.pack(fill="both", expand=True)
        self.retour_button.pack_forget()
        self.retour_button.pack(pady=10)
        self.change_title.pack_forget()
        self.change_title_label.pack_forget()
        if res == 0:
            self.succes.config(text="Résumé modifié")
            self.modify_button.config(text="Modifier", command=self.modify) 

    def delete(self):
        res = self.controller.session.delete_resume(self.resume["identifiant"])
        if res == 0:
            self.controller.show_frame("DeletedResumeFrame")
        else:
            print(res)

class DeletedResumeFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(expand=True)
        self.resume = {}

        tk.Label(self.container, text="Votre résumé a correctement été supprimé", fg="green").pack(pady=10)

        tk.Button(
            self.container,
            text="Retournez vers vos résumés",
            command=lambda: self.controller.show_frame("MesResumesFrame")
        ).pack(pady=10)

class LeaderboardFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller
        self.resume = {}
        self.page = 0
        self.page_size = 5
        self.entries = []

        top_container = tk.Frame(self, bg="lightgray")
        top_container.pack(side="top", fill="x")

        self.titre = tk.Label(top_container, text="Choisissez votre période", bg="lightgray")
        self.titre.pack(pady=10)

        boutons_periode = tk.Frame(top_container, bg="lightgray")
        boutons_periode.pack(pady=10)

        tk.Button(
            boutons_periode,
            text="Journalier",
            command=lambda: self.get_lb("daily")
        ).pack(side="left", padx=5)

        tk.Button(
            boutons_periode,
            text="Hebdomadaire",
            command=lambda: self.get_lb("weekly")
        ).pack(side="left", padx=5)

        tk.Button(
            boutons_periode,
            text="Mensuel",
            command=lambda: self.get_lb("monthly")
        ).pack(side="left", padx=5)

        self.nav_container = tk.Frame(self, bg="lightgray")
        self.nav_container.pack(side="top", fill="x")

        self.precedent_button = tk.Button(
            self.nav_container,
            text="Précédent",
            command=self.precedent
        )
        self.precedent_button.pack(side="left", padx=20, pady=5)

        self.page_label = tk.Label(self.nav_container, text="", bg="lightgray")
        self.page_label.pack(side="left", expand=True)

        self.suivant_button = tk.Button(
            self.nav_container,
            text="Suivant",
            command=self.suivant
        )
        self.suivant_button.pack(side="right", padx=20, pady=5)

        self.precedent_button.config(state="disabled")
        self.suivant_button.config(state="disabled")

        bottom_container = tk.Frame(self, bg="lightgray")
        bottom_container.pack(side="bottom", fill="x")

        tk.Button(
            bottom_container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=10)

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(side="top", fill="both", expand=True)

    def _ajouter_ligne(self, d, dico=None, date=True):
        ligne = tk.Frame(self.container, bg="white", bd=1, relief="solid")
        ligne.pack(fill="x", padx=10, pady=4)

        label = tk.Label(
            ligne,
            text=d,
            bg="white",
            font=("Arial", 12),
            anchor="w",
            padx=12,
            pady=8,
        )
        label.pack(side="left", fill="x", expand=True)
        if date:
            bouton = tk.Button(
                ligne,
                text="Consulter",
                command=lambda date_=d: self.consulter(d, dico["range"], dico["points_tot"]),
            )
            bouton.pack(side="right", padx=8, pady=4)

    def get_lb(self, period):
        if period == "daily":
            self.titre.config(text="Leaderboard Journalier")
            res, lb = self.controller.session.get_leaderboard_daily()
        elif period == "monthly":
           self.titre.config(text="Leaderboard Mensuel")
           res, lb = self.controller.session.get_leaderboard_monthly()
        elif period == "weekly":
            self.titre.config(text="Leaderboard Hebdomadaire")
            res, lb = self.controller.session.get_leaderboard_weekly()
        if res == 0:
            self.entries = list(lb.items())
            self.page = 0
            self.render_page()

    def vider(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def render_page(self):
        self.vider()

        debut = self.page * self.page_size
        fin = debut + self.page_size
        page_items = self.entries[debut:fin]

        for date_, dico in page_items:
            self._ajouter_ligne(date_, dico)

        total_pages = max(1, (len(self.entries) + self.page_size - 1) // self.page_size)
        self.page_label.config(text=f"Page {self.page + 1} / {total_pages}")
        self.precedent_button.config(state="normal" if self.page > 0 else "disabled")
        self.suivant_button.config(state="normal" if self.page < total_pages - 1 else "disabled")

    def precedent(self):
        if self.page > 0:
            self.page -= 1
            self.render_page()

    def suivant(self):
        total_pages = max(1, (len(self.entries) + self.page_size - 1) // self.page_size)
        if self.page < total_pages - 1:
            self.page += 1
            self.render_page()

    def consulter(self, d, range_, points_tot):
        win = tk.Toplevel(self)
        win.title(f"Classement — {d}")
        win.configure(bg="lightgray")

        state = {
            "page": 0,
            "page_size": 5,
            "items": [(pseudo, points_tot[pseudo]) for pseudo in range_],
        }

        nav = tk.Frame(win, bg="lightgray")
        nav.pack(side="top", fill="x")

        precedent_btn = tk.Button(nav, text="Précédent")
        precedent_btn.pack(side="left", padx=20, pady=5)

        page_lbl = tk.Label(nav, text="", bg="lightgray")
        page_lbl.pack(side="left", expand=True)

        suivant_btn = tk.Button(nav, text="Suivant")
        suivant_btn.pack(side="right", padx=20, pady=5)

        inner = tk.Frame(win, bg="lightgray")
        inner.pack(side="top", fill="both", expand=True)

        def render():
            for w in inner.winfo_children():
                w.destroy()
            debut = state["page"] * state["page_size"]
            fin = debut + state["page_size"]
            for pseudo, points in state["items"][debut:fin]:
                ligne = tk.Frame(inner, bg="white", bd=1, relief="solid")
                ligne.pack(fill="x", padx=10, pady=4)
                tk.Label(ligne, text=f"{pseudo} — {points} points", bg="white", font=("Arial", 12),
                        anchor="w", padx=12, pady=8).pack(side="left", fill="x", expand=True)
            total = max(1, (len(state["items"]) + state["page_size"] - 1) // state["page_size"])
            page_lbl.config(text=f"Page {state['page'] + 1} / {total}")
            precedent_btn.config(state="normal" if state["page"] > 0 else "disabled")
            suivant_btn.config(state="normal" if state["page"] < total - 1 else "disabled")

        def precedent():
            if state["page"] > 0:
                state["page"] -= 1
                render()

        def suivant():
            total = max(1, (len(state["items"]) + state["page_size"] - 1) // state["page_size"])
            if state["page"] < total - 1:
                state["page"] += 1
                render()

        precedent_btn.config(command=precedent)
        suivant_btn.config(command=suivant)
        render()
        

class CosmeticFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller
        self.page = 0
        self.page_size = 5
        self.objets = []

        self.top_container = tk.Frame(self, bg="lightgray")
        self.top_container.pack(side="top", fill="x")

        self.nav_container = tk.Frame(self, bg="lightgray")
        self.nav_container.pack(side="top", fill="x")

        self.bottom_container = tk.Frame(self, bg="lightgray")
        self.bottom_container.pack(side="bottom", fill="x")

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(side="top", fill="both", expand=True)

    def load_objets(self):
        for widget in self.top_container.winfo_children():
            widget.destroy()
        for widget in self.nav_container.winfo_children():
            widget.destroy()
        for widget in self.bottom_container.winfo_children():
            widget.destroy()
        for widget in self.container.winfo_children():
            widget.destroy()

        tk.Label(
            self.top_container,
            text="Magasin de cosmétique",
            bg="lightgray",
            font=("Arial", 16)
        ).pack(pady=10)

        self.message = tk.Label(self.top_container, text="", bg="lightgray", fg="green")
        self.message.pack(pady=5)

        resultat, objets = self.controller.session.get_all_objets()

        if resultat != 0:
            tk.Label(self.container, text="Erreur lors du chargement", bg="lightgray").pack()
            return

        self.objets = objets
        self.page = 0

        self.precedent_button = tk.Button(
            self.nav_container,
            text="Précédent",
            command=self.precedent
        )
        self.precedent_button.pack(side="left", padx=20, pady=5)

        self.page_label = tk.Label(self.nav_container, text="", bg="lightgray")
        self.page_label.pack(side="left", expand=True)

        self.suivant_button = tk.Button(
            self.nav_container,
            text="Suivant",
            command=self.suivant
        )
        self.suivant_button.pack(side="right", padx=20, pady=5)

        tk.Button(
            self.bottom_container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=15)

        self.render_page()

    def render_page(self):
        for widget in self.container.winfo_children():
            widget.destroy()

        debut = self.page * self.page_size
        fin = debut + self.page_size
        page_items = self.objets[debut:fin]

        for o in page_items:
            bloc = tk.Frame(self.container, bg="white", padx=10, pady=8)
            bloc.pack(fill="x", pady=5, padx=20)

            tk.Label(bloc, text=f"Nom : {o['nom']}", bg="white", anchor="w").pack(fill="x")
            tk.Label(bloc, text=f"Description : {o['description']}", bg="white", anchor="w").pack(fill="x")
            tk.Label(bloc, text=f"Prix : {o['prix']} points", bg="white", anchor="w").pack(fill="x")

            button_container = tk.Frame(bloc, bg="white")
            button_container.pack(fill="x", pady=(8, 0))
            tk.Button(
                button_container,
                text="Acheter",
                command=lambda o=o: self.handle_buy(o)
            ).pack(side="right")

        total_pages = max(1, (len(self.objets) + self.page_size - 1) // self.page_size)
        self.page_label.config(text=f"Page {self.page + 1} / {total_pages}")
        self.precedent_button.config(state="normal" if self.page > 0 else "disabled")
        self.suivant_button.config(state="normal" if self.page < total_pages - 1 else "disabled")

    def precedent(self):
        if self.page > 0:
            self.page -= 1
            self.render_page()

    def suivant(self):
        total_pages = max(1, (len(self.objets) + self.page_size - 1) // self.page_size)
        if self.page < total_pages - 1:
            self.page += 1
            self.render_page()

    def handle_buy(self, objet):
        res = self.controller.session.buy_objet(objet["identifiant"])
        if res == 0:
            self.message.config(text=f"« {objet['nom']} » acheté !", fg="green")
        elif res == 6:
            self.message.config(text="Points insuffisants", fg="red")
        elif res == 1:
            self.message.config(text="Objet déjà possédé", fg="red")
        else:
            self.message.config(text=f"Erreur : {res}", fg="red")

class MesObjetsFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller
        self.page = 0
        self.page_size = 5
        self.objets = []

        self.top_container = tk.Frame(self, bg="lightgray")
        self.top_container.pack(side="top", fill="x")

        self.nav_container = tk.Frame(self, bg="lightgray")
        self.nav_container.pack(side="top", fill="x")

        self.bottom_container = tk.Frame(self, bg="lightgray")
        self.bottom_container.pack(side="bottom", fill="x")

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(side="top", fill="both", expand=True)

    def load_objets(self):
        for widget in self.top_container.winfo_children():
            widget.destroy()
        for widget in self.nav_container.winfo_children():
            widget.destroy()
        for widget in self.bottom_container.winfo_children():
            widget.destroy()
        for widget in self.container.winfo_children():
            widget.destroy()

        tk.Label(
            self.top_container,
            text="Mes objets",
            bg="lightgray",
            font=("Arial", 16)
        ).pack(pady=10)

        self.message = tk.Label(self.top_container, text="", bg="lightgray", fg="green")
        self.message.pack(pady=5)

        resultat, objets = self.controller.session.get_owned_objets()

        if resultat != 0:
            tk.Label(self.container, text="Erreur lors du chargement", bg="lightgray").pack()
            return

        self.objets = objets
        self.page = 0

        if not objets:
            tk.Label(self.container, text="Vous ne possédez aucun objet.", bg="lightgray").pack(pady=10)

        self.precedent_button = tk.Button(
            self.nav_container,
            text="Précédent",
            command=self.precedent
        )
        self.precedent_button.pack(side="left", padx=20, pady=5)

        self.page_label = tk.Label(self.nav_container, text="", bg="lightgray")
        self.page_label.pack(side="left", expand=True)

        self.suivant_button = tk.Button(
            self.nav_container,
            text="Suivant",
            command=self.suivant
        )
        self.suivant_button.pack(side="right", padx=20, pady=5)

        tk.Button(
            self.bottom_container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=15)

        self.render_page()

    def render_page(self):
        for widget in self.container.winfo_children():
            widget.destroy()

        debut = self.page * self.page_size
        fin = debut + self.page_size
        page_items = self.objets[debut:fin]

        for o in page_items:
            bloc = tk.Frame(self.container, bg="white", padx=10, pady=8)
            bloc.pack(fill="x", pady=5, padx=20)

            tk.Label(bloc, text=f"Nom : {o['nom']}", bg="white", anchor="w").pack(fill="x")
            tk.Label(bloc, text=f"Description : {o['description']}", bg="white", anchor="w").pack(fill="x")

            button_container = tk.Frame(bloc, bg="white")
            button_container.pack(fill="x", pady=(8, 0))
            tk.Button(
                button_container,
                text="Activer",
                command=lambda o=o: self.handle_activate(o)
            ).pack(side="right")

        total_pages = max(1, (len(self.objets) + self.page_size - 1) // self.page_size)
        self.page_label.config(text=f"Page {self.page + 1} / {total_pages}")
        self.precedent_button.config(state="normal" if self.page > 0 else "disabled")
        self.suivant_button.config(state="normal" if self.page < total_pages - 1 else "disabled")

    def precedent(self):
        if self.page > 0:
            self.page -= 1
            self.render_page()

    def suivant(self):
        total_pages = max(1, (len(self.objets) + self.page_size - 1) // self.page_size)
        if self.page < total_pages - 1:
            self.page += 1
            self.render_page()

    def handle_activate(self, objet):
        res = self.controller.session.set_objet_actif(objet["identifiant"])
        if res == 0:
            self.message.config(text=f"« {objet['nom']} » activé !", fg="green")
        else:
            self.message.config(text=f"Erreur : {res}", fg="red")

class ModerationFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="lightgray")
        self.controller = controller
        self.page = 0
        self.page_size = 5
        self.resumes = []

        self.top_container = tk.Frame(self, bg="lightgray")
        self.top_container.pack(side="top", fill="x")

        self.nav_container = tk.Frame(self, bg="lightgray")
        self.nav_container.pack(side="top", fill="x")

        self.bottom_container = tk.Frame(self, bg="lightgray")
        self.bottom_container.pack(side="bottom", fill="x")

        self.container = tk.Frame(self, bg="lightgray")
        self.container.pack(side="top", fill="both", expand=True)

    def load_resumes(self):
        for widget in self.top_container.winfo_children():
            widget.destroy()
        for widget in self.nav_container.winfo_children():
            widget.destroy()
        for widget in self.bottom_container.winfo_children():
            widget.destroy()
        for widget in self.container.winfo_children():
            widget.destroy()

        resultat, resumes = self.controller.session.get_flagged_resumes()
        print(resultat)

        if resultat != 0:
            tk.Label(self, text="Erreur lors de la consultation", bg="lightgray").pack()
            return

        self.resumes = resumes
        self.page = 0

        tk.Label(
            self.top_container,
            text="Modération des résumés signalés",
            bg="lightgray",
            font=("Arial", 16)
        ).pack(pady=10)

        self.precedent_button = tk.Button(
            self.nav_container,
            text="Précédent",
            command=self.precedent
        )
        self.precedent_button.pack(side="left", padx=20, pady=5)

        self.page_label = tk.Label(self.nav_container, text="", bg="lightgray")
        self.page_label.pack(side="left", expand=True)

        self.suivant_button = tk.Button(
            self.nav_container,
            text="Suivant",
            command=self.suivant
        )
        self.suivant_button.pack(side="right", padx=20, pady=5)

        tk.Button(
            self.bottom_container,
            text="Retour",
            command=lambda: self.controller.show_frame("IndexFrame")
        ).pack(pady=15)

        self.render_page()

    def render_page(self):
        for widget in self.container.winfo_children():
            widget.destroy()

        debut = self.page * self.page_size
        fin = debut + self.page_size
        page_items = self.resumes[debut:fin]

        for resume in page_items:
            bloc = tk.Frame(self.container, bg="white", padx=10, pady=8)
            bloc.pack(fill="x", pady=5, padx=20)

            tk.Label(bloc, text=resume["titre"], bg="white", anchor="w").pack(fill="x")

            button_container = tk.Frame(bloc, bg="white")
            button_container.pack(fill="x", pady=(8, 0))
            tk.Button(
                button_container,
                text="Consulter",
                command=lambda resume=resume: self.controller.show_frame("ConsultResumeFrame", resume=resume)
            ).pack(side="right")

        total_pages = max(1, (len(self.resumes) + self.page_size - 1) // self.page_size)
        self.page_label.config(text=f"Page {self.page + 1} / {total_pages}")
        self.precedent_button.config(state="normal" if self.page > 0 else "disabled")
        self.suivant_button.config(state="normal" if self.page < total_pages - 1 else "disabled")

    def precedent(self):
        if self.page > 0:
            self.page -= 1
            self.render_page()

    def suivant(self):
        total_pages = max(1, (len(self.resumes) + self.page_size - 1) // self.page_size)
        if self.page < total_pages - 1:
            self.page += 1
            self.render_page()

if __name__ == "__main__":
    app = App()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()