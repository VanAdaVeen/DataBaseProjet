"""
CODES RETOUR SESSION : 
0 : Succès
1 : Erreur
2 : Pas connecté
3 : Déjà connecté
4 : Email mot de passe incorrecte
5 : Requete vide
6 : N'a pas les droits requis
7 : Evaluation d'un résumé dont on est l'auteur
"""

import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv
import hashlib
from enum import IntEnum
import date_handler as dh

class SessionStatus(IntEnum):
    SUCCESS = 0
    ERROR = 1
    NOT_CONNECTED = 2
    ALREADY_CONNECTED = 3
    INVALID_CREDENTIALS = 4
    EMPTY_REQUEST = 5
    UNAUTHORIZED = 6
    AUTHOR_EVALUATION_FORBIDDEN = 7

load_dotenv()

db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_pass = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")

class Session():
    def __init__(self):
        try:
            self.conn = psycopg2.connect(
                dbname = os.getenv("DB_NAME"),
                user = os.getenv("DB_USER"),
                password = os.getenv("DB_PASSWORD"),
                host = os.getenv("DB_HOST"),
                port = os.getenv("DB_PORT")
            )
            print("Connexion réussie!")
        except Exception as e:
            print(f"Connexion échouée : {e}")
        self.identifiant = 0
        self.pseudo = None
        self.email = None
        self.points = None
        self.niveau = None
        self.objet_actif = None
        self.ajoute_cours = False

    def create(self):
        try:
            cur = self.conn.cursor()

            # On ouvre et on lit le fichier SQL
            with open('/home/ferdinand/DataBase/db/create.sql', 'r') as f:
                sql_script = f.read()

            # On exécute le contenu du fichier
            cur.execute(sql_script)

            self.conn.commit()

            with open('/home/ferdinand/DataBase/db/init.sql', 'r') as f:
                sql_script = f.read()

            cur.execute(sql_script)

            self.conn.commit()

            print("Tables créées avec succès !")
        except Exception as e:
            print(f"Erreur lors de la création : {e}")
            self.conn.rollback()

    def inscription(self, pseudo, email, password):
        if self.identifiant != 0:
            return SessionStatus.ALREADY_CONNECTED
        try:
            if len(pseudo) <= 3:
                return "Pseudo too short"
            elif len(password) <= 3:
                return "Password too weak!"
            elif "@" not in email:
                return "Veuillez fournir un email avec un format correct!"
            elif "." not in email.split("@")[1]:
                return "Veuillez fournir un email avec un format correct!"

            cur = self.conn.cursor()

            requete = "INSERT INTO utilisateur (pseudo, email, password) VALUES (%s, %s, %s)"
            donnees = (pseudo, email, hashlib.sha256(password.encode('utf-8')).hexdigest())

            cur.execute(requete, donnees)

            self.conn.commit()

            self.connexion(pseudo,password)

            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return f"Erreur lors de l'inscription : {e}"

    def connexion(self, pseudo, password):
        if self.identifiant != 0:
            return SessionStatus.ALREADY_CONNECTED
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT * FROM utilisateur WHERE pseudo = %s and password = %s"
            donnees = (pseudo, hashlib.sha256(password.encode('utf-8')).hexdigest())

            cur.execute(requete, donnees)

            utilisateur = cur.fetchone()

            if utilisateur:
                self.identifiant = utilisateur["identifiant"]
                print("iddd", utilisateur["identifiant"])
                self.pseudo = pseudo
                self.email = utilisateur["email"]
                self.points = utilisateur["propoints"]
                self.niveau = utilisateur["proniveau"]
                self.objet_actif = utilisateur["objet_actif"]
                self.ajoute_cours = utilisateur["ajoute_cours"]
                return SessionStatus.SUCCESS
            else:
                print("Email ou mot de passe incorrect.")
                return SessionStatus.INVALID_CREDENTIALS
        except Exception as e:
            return f"Erreur lors de la connexion : {e}"

    def deconnexion(self):
        self.identifiant = 0
        self.pseudo = None
        self.email = None
        self.points = None
        self.niveau = None
        self.objet_actif = None
        self.ajoute_cours = False
        return SessionStatus.SUCCESS

    def get_profile(self):
        print(self.identifiant)
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = """
                SELECT u.pseudo, u.email, u.date_inscription, u.propoints, u.proniveau, o.nom AS objet_actif
                FROM utilisateur u
                LEFT JOIN objet o ON o.identifiant = u.objet_actif
                WHERE u.pseudo = %s
            """
            cur.execute(requete, (self.pseudo,))

            resultat = cur.fetchone()

            if resultat:
                return SessionStatus.SUCCESS, resultat,
            else:
                return SessionStatus.EMPTY_REQUEST, None
        except Exception as e:
            return e, None

    def consult_course(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = ("SELECT * FROM cours")
            cur.execute(requete)

            resultat = cur.fetchall()

            cur.close()

            if resultat:
                return SessionStatus.SUCCESS, resultat
            else:
                return SessionStatus.EMPTY_REQUEST, None
        except Exception as e:
            return e, None

    def add_course(self, nom, faculte, numero):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED
        elif not self.ajoute_cours:
            return SessionStatus.UNAUTHORIZED
        try:
            cur = self.conn.cursor()

            requete = "INSERT INTO cours (nom, faculte, numero) VALUES (%s, %s, %s)"
            donnees = (nom, faculte, numero)

            cur.execute(requete, donnees)

            self.conn.commit()

            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def get_all_resumes_from_user(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)
            requete = "SELECT * FROM resume WHERE auteur = %s"

            cur.execute(requete, (self.identifiant,))

            resultat = cur.fetchall()
            cur.close()

            return SessionStatus.SUCCESS, resultat
        except Exception as e:
            return e, None

    def get_all_resumes_from_cours(self, cours_code):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)
            requete = "SELECT * FROM resume WHERE cours = %s and public=true"

            cur.execute(requete, (cours_code,))

            resultat = cur.fetchall()
            cur.close()

            return SessionStatus.SUCCESS, resultat
        except Exception as e:
            return e, None

    def refresh_proinfos(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED
        try:
            with open("/home/ferdinand/DataBase/db/update_lvl_points.sql", "r") as f:
                requete = f.read()
            cur = self.conn.cursor()
            cur.execute(requete)
            self.conn.commit()
            cur.close()
            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def signal(self, resume):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED
        try:
            cur = self.conn.cursor()

            requete = "UPDATE resume SET flagged = true WHERE identifiant = %s"
            cur.execute(requete, (resume,))
            self.conn.commit()
            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def get_flagged_resumes(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None
        elif not self.ajoute_cours:
            return SessionStatus.UNAUTHORIZED, None
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)
            requete = "SELECT * FROM resume WHERE flagged = true"

            cur.execute(requete)

            resultat = cur.fetchall()
            cur.close()

            return SessionStatus.SUCCESS, resultat
        except Exception as e:
            return e, None

    def unflag_resume(self, resume_id):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED
        elif not self.ajoute_cours:
            return SessionStatus.UNAUTHORIZED
        try:
            cur = self.conn.cursor()

            requete = "UPDATE resume SET flagged = false WHERE identifiant = %s"
            cur.execute(requete, (resume_id,))
            self.conn.commit()
            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def publish_resume(self, titre, description, public, cours):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED
        try:
            cur = self.conn.cursor()

            requete = "INSERT INTO resume (titre, description, version, public, auteur, cours) VALUES (%s, %s, %s, %s ,%s, %s)"
            donnees = (titre, description, 1, public, self.identifiant, cours)

            cur.execute(requete, donnees)

            self.conn.commit()

            requete = "INSERT INTO point (utilisateur_id, nombre) VALUES (%s, %s)"
            donnees = (self.identifiant, 50)

            cur.execute(requete, donnees)

            self.conn.commit()
            res = self.refresh_proinfos()
            if res != 0:
                return res
            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def consult_resume(self, resume_id):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT * FROM resume WHERE identifiant = %s"

            cur.execute(requete, (resume_id,))

            resultat = cur.fetchone()
            cur.close()

            return SessionStatus.SUCCESS, resultat
        except Exception as e:
            return e, None

    def get_comments(self, resume_id):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = """
                SELECT u.pseudo, e.note, e.commentaire, e.date
                FROM evalue e
                JOIN utilisateur u ON u.identifiant = e.utilisateur_id
                WHERE e.resume_id = %s
                ORDER BY e.date DESC
            """

            cur.execute(requete, (resume_id,))

            resultat = cur.fetchall()
            cur.close()

            return SessionStatus.SUCCESS, resultat
        except Exception as e:
            return e, None

    def edit_resume(self, resume_id, titre, description, public):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT auteur, version FROM resume WHERE identifiant = %s"
            cur.execute(requete, (resume_id,))

            resultat = cur.fetchone()

            if resultat["auteur"] == self.identifiant:
                requete = "UPDATE resume SET titre = %s, description = %s, public = %s, version = %s WHERE identifiant = %s"
                donnees = (titre, description, public, resultat["version"]+1, resume_id)

                cur.execute(requete, donnees)

                self.conn.commit()

                cur.close()

                return SessionStatus.SUCCESS
            else:
                return SessionStatus.UNAUTHORIZED
        except Exception as e:
            return e

    def evaluate_resume(self, resume_id, note, commentaire):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED

        try:
            cur = self.conn.cursor(cursor_factory = RealDictCursor)

            requete = "SELECT auteur FROM resume WHERE identifiant = %s"
            cur.execute(requete, (resume_id,))

            resultat = cur.fetchone()

            if resultat["auteur"] == self.identifiant:
                return SessionStatus.AUTHOR_EVALUATION_FORBIDDEN
            elif note > 20 or note < 0:
                return "Note non valide"
            
            requete = "INSERT INTO evalue (utilisateur_id, resume_id, note, commentaire) VALUES (%s, %s, %s, %s)"
            donnees = (self.identifiant, resume_id, note, commentaire)

            cur.execute(requete, donnees)

            self.conn.commit()

            requete = "INSERT INTO point (utilisateur_id, nombre) VALUES (%s, %s)"
            donnees = (self.identifiant, 20)

            cur.execute(requete, donnees)

            self.conn.commit()

            res = self.refresh_proinfos()
            if res != 0:
                return res

            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def get_all_objets(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT identifiant, nom, description, prix FROM objet ORDER BY prix"

            cur.execute(requete)

            resultats = cur.fetchall()
            cur.close()

            return SessionStatus.SUCCESS, resultats
        except Exception as e:
            return e, None

    def buy_objet(self, objet_id):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT prix FROM objet WHERE identifiant = %s"
            cur.execute(requete, (objet_id,))
            objet = cur.fetchone()

            if objet is None:
                return SessionStatus.ERROR

            prix = objet["prix"]

            requete = "SELECT propoints FROM utilisateur WHERE identifiant = %s"
            cur.execute(requete, (self.identifiant,))
            utilisateur = cur.fetchone()

            if utilisateur["propoints"] < prix:
                return SessionStatus.UNAUTHORIZED

            requete = "SELECT 1 FROM achete WHERE utilisateur_id = %s AND objet_id = %s"
            cur.execute(requete, (self.identifiant, objet_id))
            if cur.fetchone() is not None:
                return SessionStatus.ERROR

            requete = "INSERT INTO achete (utilisateur_id, objet_id) VALUES (%s, %s)"
            cur.execute(requete, (self.identifiant, objet_id))

            requete = "INSERT INTO point (utilisateur_id, nombre) VALUES (%s, %s)"
            cur.execute(requete, (self.identifiant, -prix))

            self.conn.commit()

            res = self.refresh_proinfos()
            if res != 0:
                return res

            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def get_owned_objets(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = """
                SELECT o.identifiant, o.nom, o.description, o.prix, a.date
                FROM achete a
                JOIN objet o ON o.identifiant = a.objet_id
                WHERE a.utilisateur_id = %s
                ORDER BY a.date DESC
            """

            cur.execute(requete, (self.identifiant,))

            resultats = cur.fetchall()
            cur.close()

            return SessionStatus.SUCCESS, resultats
        except Exception as e:
            return e, None

    def set_objet_actif(self, objet_id):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT 1 FROM achete WHERE utilisateur_id = %s AND objet_id = %s"
            cur.execute(requete, (self.identifiant, objet_id))
            if cur.fetchone() is None:
                return SessionStatus.UNAUTHORIZED

            requete = "UPDATE utilisateur SET objet_actif = %s WHERE identifiant = %s"
            cur.execute(requete, (objet_id, self.identifiant))

            self.conn.commit()
            cur.close()

            self.objet_actif = objet_id

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def get_points_history(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            requete = "SELECT * FROM point where utilisateur_id = %s"

            cur.execute(requete, (self.identifiant,))

            resultats = cur.fetchall()

            return SessionStatus.SUCCESS, resultats
        except Exception as e:
            return e, None

    def get_points(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None

        try:
            res, resultats = self.get_points_history()
            
            points = 0

            for resultat in resultats:
                points += resultat["nombre"]
            return SessionStatus.SUCCESS, points
        except Exception as e:
            return e, None

    def delete_resume(self, resume_id):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)

            cur.execute("SELECT auteur FROM resume WHERE identifiant = %s", (resume_id,))                                                                        
            resultat = cur.fetchone()

            if resultat is None:
                return SessionStatus.EMPTY_REQUEST
            if resultat["auteur"] != self.identifiant and not self.ajoute_cours:
                return SessionStatus.UNAUTHORIZED

            cur.execute("DELETE FROM resume WHERE identifiant = %s", (resume_id,))
            self.conn.commit()
            cur.close()

            return SessionStatus.SUCCESS
        except Exception as e:
            return e

    def get_leaderboard_monthly(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)
            resultat = dh.fins_de_mois_jusqu_ajd()
            dico = {}
            for i in range(len(resultat)):
                d_str = resultat[i].isoformat()
                dico[d_str] = {"points_tot": {}}
                if i == 0:
                    requete = "SELECT * FROM point WHERE date <= %s"
                    cur.execute(requete, (d_str,))
                else:
                    requete = "SELECT * FROM point WHERE date <= %s and date > %s"
                    cur.execute(requete, (d_str, last_str))
                histories = cur.fetchall()
                requete = "SELECT identifiant, pseudo FROM utilisateur"
                cur.execute(requete, ())
                users_identifiants = cur.fetchall()
                for user_identifiant in users_identifiants:
                    tot = 0
                    for history in histories:
                        if history["utilisateur_id"] == user_identifiant["identifiant"]:
                            tot += history["nombre"]
                    dico[d_str]["points_tot"][user_identifiant["pseudo"]] = tot
                    dico[d_str]["range"] = sorted(                                                                                                                                                               
                        dico[d_str]["points_tot"],                                                                                                                                                               
                        key=dico[d_str]["points_tot"].get,
                        reverse=True,                                                                                                                                                                          
                    )             
                last_str = d_str  
            return SessionStatus.SUCCESS, dico
        except Exception as e:
            return e, None
            
    def get_leaderboard_weekly(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)
            resultat = dh.fins_de_semaine_jusqu_ajd()
            dico = {}
            for i in range(len(resultat)):
                d_str = resultat[i].isoformat()
                dico[d_str] = {"points_tot": {}}
                if i == 0:
                    requete = "SELECT * FROM point WHERE date <= %s"
                    cur.execute(requete, (d_str,))
                else:
                    requete = "SELECT * FROM point WHERE date <= %s and date > %s"
                    cur.execute(requete, (d_str, last_str))
                histories = cur.fetchall()
                requete = "SELECT identifiant, pseudo FROM utilisateur"
                cur.execute(requete, ())
                users_identifiants = cur.fetchall()
                for user_identifiant in users_identifiants:
                    tot = 0
                    for history in histories:
                        if history["utilisateur_id"] == user_identifiant["identifiant"]:
                            tot += history["nombre"]
                    dico[d_str]["points_tot"][user_identifiant["pseudo"]] = tot
                    dico[d_str]["range"] = sorted(                                                                                                                                                               
                        dico[d_str]["points_tot"],                                                                                                                                                               
                        key=dico[d_str]["points_tot"].get,
                        reverse=True,                                                                                                                                                                          
                    )     
                last_str = d_str          
            return SessionStatus.SUCCESS, dico
        except Exception as e:
            return e, None
        
    def get_leaderboard_daily(self):
        if self.identifiant == 0:
            return SessionStatus.NOT_CONNECTED, None
        try:
            cur = self.conn.cursor(cursor_factory=RealDictCursor)
            resultat = dh.jours_depuis_fevrier()
            dico = {}
            for i in range(len(resultat)):
                d_str = resultat[i].isoformat()
                dico[d_str] = {"points_tot": {}}
                if i == 0:
                    requete = "SELECT * FROM point WHERE date <= %s"
                    cur.execute(requete, (d_str,))
                else:
                    requete = "SELECT * FROM point WHERE date <= %s and date > %s"
                    cur.execute(requete, (d_str, last_str))
                histories = cur.fetchall()
                requete = "SELECT identifiant, pseudo FROM utilisateur"
                cur.execute(requete, ())
                users_identifiants = cur.fetchall()
                for user_identifiant in users_identifiants:
                    tot = 0
                    for history in histories:
                        if history["utilisateur_id"] == user_identifiant["identifiant"]:
                            tot += history["nombre"]
                    dico[d_str]["points_tot"][user_identifiant["pseudo"]] = tot
                    dico[d_str]["range"] = sorted(                                                                                                                                                               
                        dico[d_str]["points_tot"],                                                                                                                                                               
                        key=dico[d_str]["points_tot"].get,
                        reverse=True,                                                                                                                                                                          
                    ) 
                last_str = d_str              
            return SessionStatus.SUCCESS, dico
        except Exception as e:
            return e, None


if __name__ == "__main__":
    try:
        session = Session()
        session.create()
        print(session.inscription("Jeane", "jean2@gmail.com", "Johann2000"))
        print(session.add_course("Algèbre", "Math", 3))
        print(session.publish_resume("Birch Swinnerton", "BSD", True, 1))
        res, points = session.get_points()
        print(res)
        print(points)
        session.deconnexion()
        session.inscription("Gabriele", "gab2@gmail.com", "Johann2000")
        session.publish_resume("Caca", "BSD", True, 1)
        print(session.evaluate_resume(1,8,"Null"))
        res, points = session.get_points()
        print(points)
        print(session.get_points_history())
        print(session.get_leaderboard_monthly())
        print(session.get_leaderboard_weekly())
        print(session.get_leaderboard_daily())
    except Exception as e:
        print(f"Erreur de connexion : {e}")
