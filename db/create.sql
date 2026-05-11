DROP TABLE IF EXISTS classe;
DROP TABLE IF EXISTS leader_board;
DROP TABLE IF EXISTS achete;
DROP TABLE IF EXISTS point;
DROP TABLE IF EXISTS evalue;
DROP TABLE IF EXISTS resume;
DROP TABLE IF EXISTS cours;
DROP TABLE IF EXISTS annee_academique;
DROP TABLE IF EXISTS utilisateur;
DROP TABLE IF EXISTS theme_profil;
DROP TABLE IF EXISTS titre;
DROP TABLE IF EXISTS badge;
DROP TABLE IF EXISTS objet;

CREATE TABLE objet (
    identifiant INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom TEXT NOT NULL,
    description TEXT,
    prix INT NOT NULL CHECK (prix > 0)
);

CREATE TABLE badge (
    objet_id INTEGER PRIMARY KEY,
    png_path TEXT NOT NULL,

    CONSTRAINT fk_objet FOREIGN KEY (objet_id) REFERENCES objet(identifiant) ON DELETE CASCADE
);

CREATE TABLE titre (
    objet_id INTEGER PRIMARY KEY,
    nom TEXT NOT NULL,

    CONSTRAINT fk_objet FOREIGN KEY (objet_id) REFERENCES objet(identifiant) ON DELETE CASCADE
);

CREATE TABLE theme_profil (
    objet_id INTEGER PRIMARY KEY,
    theme_id INT UNIQUE NOT NULL,

    CONSTRAINT fk_objet FOREIGN KEY (objet_id) REFERENCES objet(identifiant) ON DELETE CASCADE
);

CREATE TABLE utilisateur (
    identifiant INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    pseudo TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    date_inscription DATE NOT NULL DEFAULT CURRENT_DATE,
    propoints INT CHECK (propoints >= 0) DEFAULT 0,
    proniveau INT CHECK (proniveau >= 0) DEFAULT 0,
    objet_actif INT,
    ajoute_cours BOOLEAN DEFAULT false,

    CONSTRAINT fk_objet_actif FOREIGN KEY (objet_actif) REFERENCES objet(identifiant)
);

CREATE TABLE annee_academique (
    numero INT PRIMARY KEY
);

CREATE TABLE cours (
    code INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom TEXT NOT NULL,
    faculte TEXT NOT NULL,
    numero INT NOT NULL,

    CONSTRAINT fk_numero FOREIGN KEY(numero) REFERENCES annee_academique(numero)
);

CREATE TABLE resume (
    identifiant INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titre TEXT NOT NULL,
    description TEXT NOT NULL,
    date_publication DATE NOT NULL DEFAULT CURRENT_DATE,
    version INTEGER NOT NULL,
    public BOOLEAN,
    auteur INT NOT NULL,
    cours INT NOT NULL,
    flagged BOOLEAN DEFAULT false,

    CONSTRAINT fk_auteur FOREIGN KEY (auteur) REFERENCES utilisateur(identifiant) ON DELETE CASCADE,
    CONSTRAINT fk_cours FOREIGN KEY(cours) REFERENCES cours(code) ON DELETE CASCADE
);

CREATE TABLE evalue (
    utilisateur_id INT NOT NULL,
    resume_id INT NOT NULL,
    note SMALLINT CHECK (note >= 0 AND note <= 20),
    commentaire TEXT NOT NULL,
    date DATE NOT NULL DEFAULT CURRENT_DATE,

    CONSTRAINT fk_utilisateur FOREIGN KEY (utilisateur_id) REFERENCES utilisateur(identifiant) ON DELETE CASCADE,
    CONSTRAINT fk_resume FOREIGN KEY (resume_id) REFERENCES resume(identifiant) ON DELETE CASCADE,

    PRIMARY KEY (utilisateur_id, resume_id)
);

CREATE TABLE point (
    identifiant INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    utilisateur_id INT NOT NULL,
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    nombre INT,

    CONSTRAINT fk_utilisateur FOREIGN KEY (utilisateur_id) REFERENCES utilisateur(identifiant) ON DELETE CASCADE
);

CREATE TABLE achete (
    utilisateur_id INT NOT NULL,
    objet_id INT NOT NULL,
    date DATE NOT NULL DEFAULT CURRENT_DATE,

    CONSTRAINT fk_utilisateur FOREIGN KEY (utilisateur_id) REFERENCES utilisateur(identifiant) ON DELETE CASCADE,
    CONSTRAINT fk_objet FOREIGN KEY (objet_id) REFERENCES objet(identifiant) ON DELETE CASCADE,

    PRIMARY KEY (utilisateur_id, objet_id)
);

CREATE TABLE leader_board (
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    periode TEXT NOT NULL,

    PRIMARY KEY (date, periode)
);

CREATE TABLE classe (
    utilisateur_id INT NOT NULL,
    date_leader_board DATE NOT NULL,
    periode_leader_board TEXT NOT NULL,
    rang INT NOT NULL CHECK (rang > 0),
    
    CONSTRAINT fk_utilisateur FOREIGN KEY (utilisateur_id) REFERENCES utilisateur(identifiant) ON DELETE CASCADE,
    
    CONSTRAINT fk_leader_board FOREIGN KEY (date_leader_board, periode_leader_board) REFERENCES leader_board(date, periode) ON DELETE CASCADE,

    CONSTRAINT uq_rang_classement UNIQUE (date_leader_board, periode_leader_board, rang)
);