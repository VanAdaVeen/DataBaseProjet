-- ============================================================
-- Initialisation à partir des fichiers du dossier data/ :
--   recompenses.xml    -> objet / badge / titre / theme_profil
--   cours.csv          -> annee_academique / cours
--   utilisateurs (xml) -> utilisateur / resume / achete
--   commentaires.json  -> evalue
-- Données ignorées (incompatibles avec le schéma) :
--   - resume de xavier_lewis (cours vide)
--   - achats "Contributeur passif", "Thème sombre", "Maître savoir"
--     (objets inexistants ; "Maître savoir" est traité comme
--     "Maître du savoir" pour le titreActif de claire_hernandez)
--   - codes de cours typés (INOH307, PHYS20) corrigés en INFOH307
--     et PHYS201 d'après les titres des résumés.
-- ============================================================

-- ---------- Années académiques ----------
INSERT INTO annee_academique (numero) VALUES (1), (2), (3);

-- ---------- Objets (recompenses.xml) ----------
INSERT INTO objet (nom, description, prix) VALUES
    ('Débutant',              'Attribué aux nouveaux contributeurs', 50),    -- 1
    ('Apprenti',              'Premier niveau de contribution',      100),   -- 2
    ('Contributeur actif',    'Publie régulièrement des résumés',    200),   -- 3
    ('Contributeur expert',   'Publie des résumés de qualité',       500),   -- 4
    ('Expert SQL',            'Maîtrise des bases de données',       1000),  -- 5
    ('Top Contributeur',      'Parmi les meilleurs utilisateurs',    1500),  -- 6
    ('Maître du savoir',      'Expert académique reconnu',           2000),  -- 7
    ('Légende du campus',     'Statut exceptionnel',                 3000),  -- 8
    ('Profil sombre',         'Thème sombre pour le profil',         300),   -- 9
    ('Profil clair',          'Thème clair alternatif',              300),   -- 10
    ('Thème nuit',            'Interface nocturne',                  400),   -- 11
    ('Thème pastel',          'Couleurs douces',                     400),   -- 12
    ('Icône étoile',          'Icône spéciale',                      150),   -- 13
    ('Icône flamme',          'Activité élevée',                     200),   -- 14
    ('Icône trophée',         'Symbole de réussite',                 250),   -- 15
    ('Icône livre',           'Passion pour l''étude',               150),   -- 16
    ('Icône cerveau',         'Intellect élevé',                     300),   -- 17
    ('Badge bronze',          'Badge bronze',                        400),   -- 18
    ('Badge argent',          'Badge argent',                        800),   -- 19
    ('Badge or',              'Badge or',                            1200),  -- 20
    ('Badge diamant',         'Badge premium',                       2000),  -- 21
    ('Cadre simple',          'Cadre basique',                       100),   -- 22
    ('Cadre premium',         'Cadre avancé',                        600),   -- 23
    ('Cadre doré',            'Cadre luxueux',                       1200),  -- 24
    ('Effet brillant',        'Effet visuel',                        700),   -- 25
    ('Effet feu',             'Effet animé',                         900),   -- 26
    ('Effet glace',           'Effet givré',                         900),   -- 27
    ('Titre étudiant modèle', 'Utilisateur exemplaire',              800),   -- 28
    ('Titre mentor',          'Aide les autres',                     1200),  -- 29
    ('Titre professeur',      'Très expérimenté',                    2000),  -- 30
    ('Badge IA',              'Spécialiste IA',                      1100),  -- 31
    ('Badge math',            'Expert mathématiques',                900),   -- 32
    ('Badge physique',        'Expert physique',                     900),   -- 33
    ('Badge économie',        'Expert économie',                     900),   -- 34
    ('Icône fusée',           'Progression rapide',                  300),   -- 35
    ('Icône éclair',          'Réactivité',                          300),   -- 36
    ('Icône cible',           'Précision',                           300),   -- 37
    ('Thème sombre premium',  'Thème sombre avancé',                 800),   -- 38
    ('Thème néon',            'Couleurs flashy',                     900),   -- 39
    ('Titre VIP',             'Utilisateur premium',                 2500),  -- 40
    ('Titre élite',           'Top utilisateurs',                    3000),  -- 41
    ('Badge participation',   'Participation active',                150),   -- 42
    ('Badge fidélité',        'Utilisateur régulier',                300),   -- 43
    ('Cadre arc-en-ciel',     'Cadre coloré',                        700),   -- 44
    ('Effet holographique',   'Effet futuriste',                     1000);  -- 45

-- ---------- Spécialisations ----------
INSERT INTO badge (objet_id, png_path) VALUES
    (1,  '/badges/debutant.png'),
    (2,  '/badges/apprenti.png'),
    (3,  '/badges/contributeur_actif.png'),
    (4,  '/badges/contributeur_expert.png'),
    (5,  '/badges/expert_sql.png'),
    (18, '/badges/bronze.png'),
    (19, '/badges/argent.png'),
    (20, '/badges/or.png'),
    (21, '/badges/diamant.png'),
    (31, '/badges/ia.png'),
    (32, '/badges/math.png'),
    (33, '/badges/physique.png'),
    (34, '/badges/economie.png'),
    (42, '/badges/participation.png'),
    (43, '/badges/fidelite.png');

INSERT INTO titre (objet_id, nom) VALUES
    (6,  'Top Contributeur'),
    (7,  'Maître du savoir'),
    (8,  'Légende du campus'),
    (28, 'Titre étudiant modèle'),
    (29, 'Titre mentor'),
    (30, 'Titre professeur'),
    (40, 'Titre VIP'),
    (41, 'Titre élite');

INSERT INTO theme_profil (objet_id, theme_id) VALUES
    (9,  1),
    (10, 2),
    (11, 3),
    (12, 4),
    (38, 5),
    (39, 6);

-- ---------- Cours (cours.csv) ----------
-- L'année académique est déduite du premier chiffre du suffixe du code
-- (ex. INFOH303 -> année 3). Les "credits" du CSV ne figurent pas
-- dans le schéma et sont donc ignorés.
INSERT INTO cours (nom, faculte, numero) VALUES
    ('Introduction à la programmation', 'Informatique',   1),  -- 1  INFOH100
    ('Algorithmique',                   'Informatique',   1),  -- 2  INFOH101
    ('Structures de données',           'Informatique',   1),  -- 3  INFOH102
    ('Programmation orientée objet',    'Informatique',   2),  -- 4  INFOH200
    ('Programmation avancée',           'Informatique',   2),  -- 5  INFOH201
    ('Développement web',               'Informatique',   2),  -- 6  INFOH202
    ('Bases de données avancées',       'Informatique',   2),  -- 7  INFOH203
    ('Systèmes d''exploitation',        'Informatique',   3),  -- 8  INFOH300
    ('Réseaux informatiques',           'Informatique',   3),  -- 9  INFOH301
    ('Sécurité informatique',           'Informatique',   3),  -- 10 INFOH302
    ('Bases de données',                'Informatique',   3),  -- 11 INFOH303
    ('Génie logiciel',                  'Informatique',   3),  -- 12 INFOH304
    ('Architecture des ordinateurs',    'Informatique',   3),  -- 13 INFOH305
    ('Compilation',                     'Informatique',   3),  -- 14 INFOH306
    ('Programmation concurrente',       'Informatique',   3),  -- 15 INFOH307
    ('Cloud computing',                 'Informatique',   3),  -- 16 INFOH308
    ('Big Data',                        'Informatique',   3),  -- 17 INFOH309
    ('Machine learning',                'Informatique',   3),  -- 18 INFOH310
    ('Intelligence artificielle',       'Informatique',   3),  -- 19 INFOH311
    ('Vision par ordinateur',           'Informatique',   3),  -- 20 INFOH312
    ('Mathématiques discrètes',         'Mathématiques',  1),  -- 21 MATH100
    ('Analyse 1',                       'Mathématiques',  1),  -- 22 MATH101
    ('Analyse 2',                       'Mathématiques',  1),  -- 23 MATH102
    ('Algèbre linéaire',                'Mathématiques',  2),  -- 24 MATH200
    ('Probabilités',                    'Mathématiques',  2),  -- 25 MATH201
    ('Statistiques',                    'Mathématiques',  2),  -- 26 MATH202
    ('Optimisation',                    'Mathématiques',  2),  -- 27 MATH203
    ('Processus stochastiques',         'Mathématiques',  2),  -- 28 MATH204
    ('Physique générale',               'Sciences',       1),  -- 29 PHYS100
    ('Mécanique',                       'Sciences',       1),  -- 30 PHYS101
    ('Électricité et magnétisme',       'Sciences',       1),  -- 31 PHYS102
    ('Thermodynamique',                 'Sciences',       2),  -- 32 PHYS200
    ('Optique',                         'Sciences',       2),  -- 33 PHYS201
    ('Introduction à l''économie',      'Économie',       1),  -- 34 ECON100
    ('Microéconomie',                   'Économie',       1),  -- 35 ECON101
    ('Macroéconomie',                   'Économie',       1),  -- 36 ECON102
    ('Économie internationale',         'Économie',       2),  -- 37 ECON200
    ('Économétrie',                     'Économie',       2),  -- 38 ECON201
    ('Anglais académique',              'Langues',        1),  -- 39 LANG100
    ('Communication écrite',            'Langues',        1),  -- 40 LANG101
    ('Communication orale',             'Langues',        1),  -- 41 LANG102
    ('Anglais avancé',                  'Langues',        2),  -- 42 LANG200
    ('Rédaction scientifique',          'Langues',        2),  -- 43 LANG201
    ('Introduction au management',      'Gestion',        1),  -- 44 MGMT100
    ('Gestion de projet',               'Gestion',        2),  -- 45 MGMT200
    ('Entrepreneuriat',                 'Gestion',        2),  -- 46 MGMT201
    ('Management stratégique',          'Gestion',        2);  -- 47 MGMT202

-- ---------- Utilisateurs (utilisateurs.xml) ----------
-- Les mots de passe ne figurent pas dans la source : on utilise un
-- hash placeholder (64 zéros). Les niveaux/points vides sont mis à 0.
INSERT INTO utilisateur (pseudo, email, password, date_inscription, propoints, proniveau) VALUES
    ('alice_dupont',     'alice.dupont@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-16', 1250, 5),
    ('benoit_martin',    'benoit.martin@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-18', 870,  4),
    ('camille_leroy',    'camille.leroy@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-19', 2100, 7),
    ('david_nguyen',     'david.nguyen@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-21', 430,  2),
    ('emma_bernard',     'emma.bernard@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-23', 3200, 9),
    ('felix_moreau',     'felix.moreau@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-24', 180,  1),
    ('giulia_ferrari',   'giulia.ferrari@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-25', 1580, 6),
    ('hugo_petit',       'hugo.petit@univ.be',       '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-26', 650,  3),
    ('isabelle_lambert', 'isabelle.lambert@univ.be', '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-27', 2750, 8),
    ('julien_simon',     'julien.simon@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-28', 320,  2),
    ('karine_dubois',    'karine.dubois@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-29', 1900, 6),
    ('lucas_henry',      'lucas.henry@univ.be',      '0000000000000000000000000000000000000000000000000000000000000000', '2026-01-30', 540,  3),
    ('marie_thomas',     'marie.thomas@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-01', 1100, 4),
    ('nicolas_robert',   'nicolas.robert@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-02', 75,   1),
    ('olivia_richard',   'olivia.richard@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-03', 760,  3),
    ('pierre_blanc',     'pierre.blanc@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-04', 1450, 5),
    ('quentin_garcia',   'quentin.garcia@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-05', 230,  1),
    ('rachel_martinez',  'rachel.martinez@univ.be',  '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-06', 2300, 7),
    ('samuel_wilson',    'samuel.wilson@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-07', 490,  2),
    ('therese_anderson', 'therese.anderson@univ.be', '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-08', 1700, 6),
    ('ugo_taylor',       'ugo.taylor@univ.be',       '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-09', 140,  1),
    ('valerie_jackson',  'valerie.jackson@univ.be',  '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-10', 980,  4),
    ('william_clark',    'william.clark@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-11', 2050, 7),
    ('xavier_lewis',     'xavier.lewis@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-12', 390,  2),
    ('yasmine_hall',     'yasmine.hall@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-13', 1350, 5),
    ('zachary_allen',    'zachary.allen@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-14', 610,  3),
    ('amandine_scott',   'amandine.scott@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-15', 1650, 6),
    ('baptiste_young',   'baptiste.young@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-16', 90,   1),
    ('claire_hernandez', 'claire.hernandez@univ.be', '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-17', 1820, 6),
    ('damien_king',      'damien.king@univ.be',      '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-18', 700,  3),
    ('elena_wright',     'elena.wright@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-19', 2450, 8),
    ('florian_lopez',    'florian.lopez@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-20', 280,  1),
    ('gaelle_hill',      'gaelle.hill@univ.be',      '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-21', 1200, 5),
    ('hadrien_green',    'hadrien.green@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-22', 1050, 4),
    ('ines_adams',       'ines.adams@univ.be',       '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-23', 55,   1),
    ('jerome_baker',     'jerome.baker@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-24', 1480, 0),
    ('laura_campbell',   'laura.campbell@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-25', 410,  2),
    ('mathieu_mitchell', 'mathieu.mitchell@univ.be', '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-26', 2180, 0),
    ('noemie_perez',     'noemie.perez@univ.be',     '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-27', 330,  2),
    ('oscar_roberts',    'oscar.roberts@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-02-28', 0,    6),
    ('pauline_turner',   'pauline.turner@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-01', 120,  1),
    ('romain_phillips',  'romain.phillips@univ.be',  '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-02', 900,  4),
    ('sarah_evans',      'sarah.evans@univ.be',      '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-04', 2900, 9),
    ('titouan_morgan',   'titouan.morgan@univ.be',   '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-05', 560,  3),
    ('ulrike_cooper',    'ulrike.cooper@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-06', 1550, 5),
    ('victor_reed',      'victor.reed@univ.be',      '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-07', 200,  1),
    ('wendy_cook',       'wendy.cook@univ.be',       '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-08', 1300, 5),
    ('xavier_bailey',    'xavier.bailey@univ.be',    '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-09', 840,  3),
    ('yoann_bell',       'yoann.bell@univ.be',       '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-10', 2600, 8),
    ('zoe_murphy',       'zoe.murphy@univ.be',       '0000000000000000000000000000000000000000000000000000000000000000', '2026-03-11', 460,  2);

INSERT INTO utilisateur (pseudo, email, password, ajoute_cours) VALUES
    ('georges_derbaix',  'georges.derbaix@ulb.be',    '982d887c9cf8e9d4af2c5c21b8eb0c1b9e583d1122bb451ced89ea7a692e293f', true),
    ('carmel_tayoux',    'carmel.tayoux@ulb.be',     '5dd5e78da61bec0cdfdad9103e208725b6991fcd5d88878f16d7d3ba037973b0', true),
    ('denis_houyoux',    'denis.houyoux@ulb.be',      '40f81f5b5031a90363b01058a86e1206f0596c0643941b72501c1d938de15a1d', true);

-- ---------- Mise à jour des objets actifs (titreActif) ----------
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 1;   -- Top Contributeur
UPDATE utilisateur SET objet_actif = 28 WHERE identifiant = 2;   -- Titre étudiant modèle
UPDATE utilisateur SET objet_actif = 7  WHERE identifiant = 3;   -- Maître du savoir
UPDATE utilisateur SET objet_actif = 8  WHERE identifiant = 5;   -- Légende du campus
UPDATE utilisateur SET objet_actif = 29 WHERE identifiant = 7;   -- Titre mentor
UPDATE utilisateur SET objet_actif = 40 WHERE identifiant = 9;   -- Titre VIP
UPDATE utilisateur SET objet_actif = 7  WHERE identifiant = 11;  -- Maître du savoir
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 13;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 29 WHERE identifiant = 16;  -- Titre mentor
UPDATE utilisateur SET objet_actif = 30 WHERE identifiant = 18;  -- Titre professeur
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 20;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 28 WHERE identifiant = 22;  -- Titre étudiant modèle
UPDATE utilisateur SET objet_actif = 7  WHERE identifiant = 23;  -- Maître du savoir
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 25;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 29 WHERE identifiant = 27;  -- Titre mentor
UPDATE utilisateur SET objet_actif = 7  WHERE identifiant = 29;  -- "Maître savoir" -> Maître du savoir
UPDATE utilisateur SET objet_actif = 40 WHERE identifiant = 31;  -- Titre VIP
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 33;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 28 WHERE identifiant = 34;  -- Titre étudiant modèle
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 36;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 7  WHERE identifiant = 38;  -- Maître du savoir
UPDATE utilisateur SET objet_actif = 29 WHERE identifiant = 40;  -- Titre mentor
UPDATE utilisateur SET objet_actif = 28 WHERE identifiant = 42;  -- Titre étudiant modèle
UPDATE utilisateur SET objet_actif = 41 WHERE identifiant = 43;  -- Titre élite
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 45;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 6  WHERE identifiant = 47;  -- Top Contributeur
UPDATE utilisateur SET objet_actif = 40 WHERE identifiant = 49;  -- Titre VIP

-- ---------- Résumés ----------
INSERT INTO resume (titre, description, date_publication, version, public, auteur, cours) VALUES
    ('Introduction aux bases de données',                'Introduction aux bases de données',                '2026-02-01', 1, true, 1,  11),
    ('Résumé probabilités',                              'Résumé probabilités',                              '2026-02-10', 1, true, 1,  25),
    ('Fondamentaux du machine learning',                 'Fondamentaux du machine learning',                 '2026-02-05', 1, true, 2,  18),
    ('Introduction à l''IA',                             'Introduction à l''IA',                             '2026-02-20', 1, true, 2,  19),
    ('Mathématiques discrètes - résumé complet',         'Mathématiques discrètes - résumé complet',         '2026-01-26', 1, true, 3,  21),
    ('Algèbre linéaire synthèse',                        'Algèbre linéaire synthèse',                        '2026-02-03', 1, true, 3,  24),
    ('Optimisation - méthodes principales',              'Optimisation - méthodes principales',              '2026-02-15', 1, true, 3,  27),
    ('Bases de la programmation',                        'Bases de la programmation',                        '2026-02-08', 1, true, 4,  1),
    ('Introduction à l''économie - fiche synthèse',      'Introduction à l''économie - fiche synthèse',      '2026-01-29', 1, true, 5,  34),
    ('Microéconomie complète',                           'Microéconomie complète',                           '2026-02-06', 1, true, 5,  35),
    ('Économétrie - méthodes et applications',           'Économétrie - méthodes et applications',           '2026-02-22', 1, true, 5,  38),
    ('Anglais académique - notes de cours',              'Anglais académique - notes de cours',              '2026-02-12', 1, true, 6,  39),
    ('Physique générale - synthèse',                     'Physique générale - synthèse',                     '2026-02-02', 1, true, 7,  29),
    ('Mécanique classique',                              'Mécanique classique',                              '2026-02-14', 1, true, 7,  30),
    ('Thermodynamique résumé',                           'Thermodynamique résumé',                           '2026-02-25', 1, true, 7,  32),
    ('Introduction au management',                       'Introduction au management',                       '2026-02-09', 1, true, 8,  44),
    ('Gestion de projet - méthodes agiles',              'Gestion de projet - méthodes agiles',              '2026-02-19', 1, true, 8,  45),
    ('Sécurité informatique - concepts clés',            'Sécurité informatique - concepts clés',            '2026-01-31', 1, true, 9,  10),
    ('Cloud computing synthèse',                         'Cloud computing synthèse',                         '2026-02-11', 1, true, 9,  16),
    ('Big Data - technologies et usages',                'Big Data - technologies et usages',                '2026-02-23', 1, true, 9,  17),
    ('Algorithmique de base',                            'Algorithmique de base',                            '2026-02-16', 1, true, 10, 2),
    ('Anglais avancé - grammaire et style',              'Anglais avancé - grammaire et style',              '2026-02-04', 1, true, 11, 42),
    ('Rédaction scientifique - guide pratique',          'Rédaction scientifique - guide pratique',          '2026-02-17', 1, true, 11, 43),
    ('POO - concepts fondamentaux',                      'POO - concepts fondamentaux',                      '2026-02-07', 1, true, 12, 4),
    ('Développement web - HTML/CSS/JS',                  'Développement web - HTML/CSS/JS',                  '2026-02-18', 1, true, 12, 6),
    ('Analyse 1 - intégrales et dérivées',               'Analyse 1 - intégrales et dérivées',               '2026-02-13', 1, true, 13, 22),
    ('Analyse 2 - suites et séries',                     'Analyse 2 - suites et séries',                     '2026-02-24', 1, true, 13, 23),
    ('Entrepreneuriat - de l''idée au projet',           'Entrepreneuriat - de l''idée au projet',           '2026-02-21', 1, true, 15, 46),
    ('Management stratégique synthèse',                  'Management stratégique synthèse',                  '2026-02-28', 1, true, 15, 47),
    ('Systèmes d''exploitation - processus et mémoire',  'Systèmes d''exploitation - processus et mémoire',  '2026-02-10', 1, true, 16, 8),
    ('Réseaux - protocoles essentiels',                  'Réseaux - protocoles essentiels',                  '2026-02-20', 1, true, 16, 9),
    ('Électricité et magnétisme - fiches',               'Électricité et magnétisme - fiches',               '2026-02-26', 1, true, 17, 31),
    ('Génie logiciel - design patterns',                 'Génie logiciel - design patterns',                 '2026-02-08', 1, true, 18, 12),
    ('Compilation - analyseurs et grammaires',           'Compilation - analyseurs et grammaires',           '2026-02-15', 1, true, 18, 14),
    ('Programmation concurrente - threads et locks',     'Programmation concurrente - threads et locks',     '2026-02-27', 1, true, 18, 15),
    ('Macroéconomie - indicateurs clés',                 'Macroéconomie - indicateurs clés',                 '2026-02-22', 1, true, 19, 36),
    ('Vision par ordinateur - réseaux de neurones',      'Vision par ordinateur - réseaux de neurones',      '2026-02-12', 1, true, 20, 20),
    ('Intelligence artificielle avancée',                'Intelligence artificielle avancée',                '2026-02-23', 1, true, 20, 19),
    ('Communication écrite - conseils pratiques',        'Communication écrite - conseils pratiques',        '2026-03-01', 1, true, 21, 40),
    ('Statistiques - estimateurs et tests',              'Statistiques - estimateurs et tests',              '2026-02-16', 1, true, 22, 28),
    ('Processus stochastiques - chaînes de Markov',      'Processus stochastiques - chaînes de Markov',      '2026-02-26', 1, true, 22, 26),
    ('Bases de données avancées - optimisation',         'Bases de données avancées - optimisation',         '2026-02-14', 1, true, 23, 7),
    ('SQL avancé - requêtes complexes',                  'SQL avancé - requêtes complexes',                  '2026-02-24', 1, true, 23, 11),
    ('Architecture des ordinateurs - pipeline',          'Architecture des ordinateurs - pipeline',          '2026-03-04', 1, true, 23, 13),
    ('Optique - ondes et lentilles',                     'Optique - ondes et lentilles',                     '2026-02-18', 1, true, 25, 33),
    ('Électromagnétisme - loi de Gauss',                 'Électromagnétisme - loi de Gauss',                 '2026-02-28', 1, true, 25, 31),
    ('Structures de données - arbres et graphes',        'Structures de données - arbres et graphes',        '2026-03-03', 1, true, 26, 3),
    ('Programmation avancée - récursivité',              'Programmation avancée - récursivité',              '2026-03-08', 1, true, 26, 5),
    ('Communication orale - prise de parole en public',  'Communication orale - prise de parole en public',  '2026-02-19', 1, true, 27, 41),
    ('Rédaction scientifique - structure d''un article', 'Rédaction scientifique - structure d''un article', '2026-03-01', 1, true, 27, 43),
    ('Microéconomie - offre et demande',                 'Microéconomie - offre et demande',                 '2026-02-21', 1, true, 29, 35),
    ('Macroéconomie - modèle IS-LM',                     'Macroéconomie - modèle IS-LM',                     '2026-03-05', 1, true, 29, 36),
    ('Économie internationale - balance des paiements',  'Économie internationale - balance des paiements',  '2026-03-11', 1, true, 29, 37),
    ('Architecture des ordinateurs - mémoire cache',     'Architecture des ordinateurs - mémoire cache',     '2026-03-06', 1, true, 30, 13),
    ('Machine learning - supervisé et non supervisé',    'Machine learning - supervisé et non supervisé',    '2026-02-25', 1, true, 31, 18),
    ('Vision par ordinateur - CNN avancés',              'Vision par ordinateur - CNN avancés',              '2026-03-07', 1, true, 31, 20),
    ('IA - planification et recherche heuristique',      'IA - planification et recherche heuristique',      '2026-03-13', 1, true, 31, 19),
    ('Maths discrètes - graphes et combinatoire',        'Maths discrètes - graphes et combinatoire',        '2026-03-09', 1, true, 32, 21),
    ('Gestion de projet - PRINCE2 et PMI',               'Gestion de projet - PRINCE2 et PMI',               '2026-02-27', 1, true, 33, 45),
    ('Management stratégique - analyse SWOT',            'Management stratégique - analyse SWOT',            '2026-03-10', 1, true, 33, 47),
    ('Physique générale - mécanique newtonienne',        'Physique générale - mécanique newtonienne',        '2026-03-04', 1, true, 34, 29),
    ('Thermodynamique - cycles et entropie',             'Thermodynamique - cycles et entropie',             '2026-03-12', 1, true, 34, 32),
    ('Sécurité - cryptographie et protocoles',           'Sécurité - cryptographie et protocoles',           '2026-03-05', 1, true, 36, 10),
    ('Réseaux - TCP/IP en profondeur',                   'Réseaux - TCP/IP en profondeur',                   '2026-03-14', 1, true, 36, 9),
    ('Anglais académique - vocabulaire essentiel',       'Anglais académique - vocabulaire essentiel',       '2026-03-09', 1, true, 37, 39),
    ('Probabilités - variables aléatoires continues',    'Probabilités - variables aléatoires continues',    '2026-03-07', 1, true, 38, 25),
    ('Statistiques - régression et corrélation',         'Statistiques - régression et corrélation',         '2026-03-15', 1, true, 38, 26),
    ('Optimisation - méthodes numériques',               'Optimisation - méthodes numériques',               '2026-03-21', 1, true, 38, 28),
    ('Management - théories classiques',                 'Management - théories classiques',                 '2026-03-13', 1, true, 39, 44),
    ('Big Data - Hadoop et Spark',                       'Big Data - Hadoop et Spark',                       '2026-03-10', 1, true, 40, 17),
    ('Cloud computing - AWS et Azure',                   'Cloud computing - AWS et Azure',                   '2026-03-17', 1, true, 40, 16),
    ('Microéconomie - élasticité',                       'Microéconomie - élasticité',                       '2026-03-18', 1, true, 41, 35),
    ('POO - héritage et polymorphisme',                  'POO - héritage et polymorphisme',                  '2026-03-11', 1, true, 42, 4),
    ('Programmation avancée - patrons de conception',    'Programmation avancée - patrons de conception',    '2026-03-19', 1, true, 42, 5),
    ('Génie logiciel - tests et qualité',                'Génie logiciel - tests et qualité',                '2026-03-08', 1, true, 43, 12),
    ('Systèmes d''exploitation - ordonnancement',        'Systèmes d''exploitation - ordonnancement',        '2026-03-16', 1, true, 43, 8),
    ('Programmation concurrente - deadlocks',            'Programmation concurrente - deadlocks',            '2026-03-22', 1, true, 43, 15),
    ('Analyse 1 - limites et continuité',                'Analyse 1 - limites et continuité',                '2026-03-14', 1, true, 44, 22),
    ('Mécanique - dynamique et cinématique',             'Mécanique - dynamique et cinématique',             '2026-03-12', 1, true, 45, 30),
    ('Optique - interférences et diffraction',           'Optique - interférences et diffraction',           '2026-03-20', 1, true, 45, 33),
    ('Entrepreneuriat - business model canvas',          'Entrepreneuriat - business model canvas',          '2026-03-17', 1, true, 46, 46),
    ('Économétrie - moindres carrés ordinaires',         'Économétrie - moindres carrés ordinaires',         '2026-03-15', 1, true, 47, 38),
    ('Économie internationale - commerce et tarifs',     'Économie internationale - commerce et tarifs',     '2026-03-23', 1, true, 47, 37),
    ('Structures de données - listes chaînées',          'Structures de données - listes chaînées',          '2026-03-18', 1, true, 48, 3),
    ('Programmation - fonctions et modules',             'Programmation - fonctions et modules',             '2026-03-24', 1, true, 48, 1),
    ('Compilation - automates et langages formels',      'Compilation - automates et langages formels',      '2026-03-16', 1, true, 49, 14),
    ('Architecture - jeux d''instructions RISC/CISC',    'Architecture - jeux d''instructions RISC/CISC',    '2026-03-22', 1, true, 49, 13),
    ('Systèmes d''exploitation - virtualisation',        'Systèmes d''exploitation - virtualisation',        '2026-03-27', 1, true, 49, 8),
    ('Communication orale - argumentation',              'Communication orale - argumentation',              '2026-03-21', 1, true, 50, 41);

-- ---------- Évaluations (commentaires.json) ----------
INSERT INTO evalue (utilisateur_id, resume_id, note, commentaire) VALUES
    (42, 1,  5, 'Très clair !'),
    (9,  2,  4, 'Bon résumé'),
    (3,  3,  4, 'Bien structuré'),
    (49, 4,  4, 'Très utile pour la révision'),
    (19, 5,  5, 'Exceptionnel, merci !'),
    (17, 6,  5, 'Le meilleur résumé du cours'),
    (16, 7,  4, 'Très complet'),
    (10, 8,  3, 'Correct mais peut être amélioré'),
    (49, 8,  4, 'Assez utile'),
    (8,  9,  5, 'Parfait, tout est expliqué'),
    (45, 10, 5, 'Incroyable travail'),
    (49, 11, 5, 'Je recommande vivement'),
    (36, 12, 3, 'Peut mieux faire'),
    (6,  13, 5, 'Résumé de grande qualité'),
    (39, 14, 4, 'Bien expliqué'),
    (29, 16, 4, 'Bonne synthèse'),
    (3,  17, 3, 'Manque quelques détails'),
    (2,  18, 5, 'Excellent travail'),
    (6,  19, 5, 'Très bien structuré'),
    (15, 20, 4, 'Recommandé'),
    (16, 21, 3, 'Correct'),
    (34, 21, 4, 'Agréable à lire'),
    (40, 22, 5, 'Magnifiquement rédigé'),
    (2,  23, 4, 'Très pédagogique'),
    (37, 24, 4, 'Bien fait'),
    (14, 25, 3, 'Pourrait être plus détaillé'),
    (47, 26, 4, 'Bon contenu'),
    (43, 27, 5, 'M''a aidée à passer l''exam'),
    (46, 28, 4, 'Très inspirant'),
    (36, 29, 4, 'Résumé clair et concis'),
    (28, 30, 5, 'Top, merci beaucoup'),
    (15, 31, 4, 'Bien rédigé'),
    (30, 32, 3, 'Basique mais utile'),
    (39, 33, 5, 'Incroyable maîtrise du sujet'),
    (19, 34, 5, 'Référence absolue'),
    (1,  35, 4, 'Très technique et complet'),
    (50, 36, 3, 'Acceptable'),
    (11, 36, 4, 'Bien pour débuter'),
    (46, 37, 5, 'Vraiment excellent'),
    (29, 38, 4, 'Très bien fait'),
    (23, 39, 3, 'Peut être amélioré'),
    (18, 40, 4, 'Bien structuré'),
    (10, 41, 4, 'Compréhensible et précis'),
    (14, 42, 5, 'Le must sur ce sujet'),
    (50, 43, 5, 'Parfaitement rédigé'),
    (6,  45, 4, 'Excellent pour réviser'),
    (26, 46, 5, 'Bravo, très pédagogique'),
    (7,  47, 4, 'Bien expliqué'),
    (23, 48, 3, 'Quelques imprécisions'),
    (23, 49, 4, 'Très bien présenté'),
    (40, 50, 5, 'Indispensable pour l''oral'),
    (17, 51, 5, 'Très clair et complet'),
    (3,  52, 4, 'Bon résumé'),
    (48, 54, 4, 'Bon niveau de détail'),
    (31, 54, 3, 'Satisfaisant'),
    (36, 55, 5, 'Absolument remarquable'),
    (8,  56, 5, 'Meilleur ressource du site'),
    (25, 57, 5, 'Passionnant et rigoureux'),
    (6,  58, 3, 'Passable'),
    (37, 59, 4, 'Pratique et bien organisé'),
    (19, 60, 4, 'Merci pour ce résumé'),
    (42, 61, 4, 'Solide et rigoureux'),
    (41, 62, 4, 'Très bien'),
    (24, 63, 5, 'Précis et très utile'),
    (38, 64, 4, 'Bon travail'),
    (13, 65, 3, 'Bien pour les débutants'),
    (47, 65, 4, 'Merci pour le partage'),
    (5,  66, 5, 'Brillant'),
    (3,  67, 5, 'Très haute qualité'),
    (44, 69, 3, 'Résumé correct'),
    (15, 70, 5, 'Moderne et très complet'),
    (19, 71, 4, 'Bien sourcé'),
    (6,  72, 3, 'Basique mais utile'),
    (15, 73, 4, 'Clair et structuré'),
    (7,  74, 4, 'Très utile pour le projet'),
    (25, 75, 5, 'Rien à redire, parfait'),
    (18, 76, 5, 'Référence pour tout le promo'),
    (30, 77, 5, 'Merci énormément'),
    (41, 78, 4, 'Bon début'),
    (24, 78, 3, 'Quelques erreurs mais utile'),
    (11, 79, 4, 'Bien rédigé et clair'),
    (24, 80, 4, 'Très bon résumé'),
    (23, 81, 3, 'Peut être développé davantage'),
    (14, 82, 4, 'Très complet'),
    (43, 83, 5, 'Excellent pour les révisions'),
    (18, 84, 4, 'Bien fait pour ce niveau'),
    (45, 85, 3, 'Correct mais incomplet'),
    (44, 86, 5, 'Très impressionnant'),
    (42, 87, 5, 'Super qualité'),
    (5,  88, 4, 'Complet et bien structuré'),
    (39, 89, 4, 'Agréable à lire'),
    (41, 89, 3, 'Bien pour une première fois');

-- ---------- Achats (utilisateurs.xml > <achats>) ----------
INSERT INTO achete (utilisateur_id, objet_id) VALUES
    (1, 6), (1, 23),
    (2, 31), (2, 28),
    (3, 7), (3, 32), (3, 24), (3, 25),
    (4, 3), (4, 13),
    (5, 8), (5, 34), (5, 41), (5, 45), (5, 39),
    (6, 1), (6, 22),
    (7, 29), (7, 33), (7, 26), (7, 15),
    (8, 3), (8, 42), (8, 16),
    (9, 40), (9, 20), (9, 24), (9, 38), (9, 27),
    (10, 2), (10, 42),
    (11, 7), (11, 44), (11, 12),
    (12, 3), (12, 35), (12, 43),
    (13, 6), (13, 5), (13, 17),
    (14, 1),
    (15, 4), (15, 37), (15, 9),
    (16, 29), (16, 19), (16, 11),
    (17, 2), (17, 36),
    (18, 30), (18, 21), (18, 45), (18, 24),
    (19, 3), (19, 42), (19, 10),
    (20, 6), (20, 31), (20, 26), (20, 38),
    (21, 1),
    (22, 28), (22, 32), (22, 17),
    (23, 7), (23, 5), (23, 20), (23, 25),
    (24, 3), (24, 16),
    (25, 6), (25, 33), (25, 12), (25, 44),
    (26, 4), (26, 35), (26, 43),
    (27, 29), (27, 23), (27, 27),
    (28, 1),
    (29, 7), (29, 34), (29, 39),
    (30, 4), (30, 18), (30, 15),
    (31, 40), (31, 31), (31, 21), (31, 45), (31, 38),
    (32, 2), (32, 22),
    (33, 6), (33, 14), (33, 42), (33, 9),
    (34, 28), (34, 18), (34, 37),
    (35, 1),
    (36, 6), (36, 19), (36, 25),
    (37, 3), (37, 16), (37, 42),
    (38, 7), (38, 32), (38, 20), (38, 11),
    (39, 2), (39, 42),
    (40, 29), (40, 19), (40, 26), (40, 23),
    (41, 1),
    (42, 28), (42, 18), (42, 14),
    (43, 41), (43, 21), (43, 24), (43, 45), (43, 39),
    (44, 3), (44, 13), (44, 43),
    (45, 6), (45, 33), (45, 44),
    (46, 2), (46, 22),
    (47, 6), (47, 34), (47, 12),
    (48, 4), (48, 17), (48, 18),
    (49, 40), (49, 20), (49, 27), (49, 24), (49, 38),
    (50, 13), (50, 10);

-- ---------- Historique des points ----------
-- Barème : 50 points par résumé publié (cf. publish_resume),
--          20 points par évaluation faite (cf. evaluate_resume).
-- Date de l'évaluation = date de publication du résumé évalué.

-- +50 par publication de résumé (auteur, date_publication)
INSERT INTO point (utilisateur_id, date, nombre) VALUES
    (1,  '2026-02-01', 50), (1,  '2026-02-10', 50),
    (2,  '2026-02-05', 50), (2,  '2026-02-20', 50),
    (3,  '2026-01-26', 50), (3,  '2026-02-03', 50), (3,  '2026-02-15', 50),
    (4,  '2026-02-08', 50),
    (5,  '2026-01-29', 50), (5,  '2026-02-06', 50), (5,  '2026-02-22', 50),
    (6,  '2026-02-12', 50),
    (7,  '2026-02-02', 50), (7,  '2026-02-14', 50), (7,  '2026-02-25', 50),
    (8,  '2026-02-09', 50), (8,  '2026-02-19', 50),
    (9,  '2026-01-31', 50), (9,  '2026-02-11', 50), (9,  '2026-02-23', 50),
    (10, '2026-02-16', 50),
    (11, '2026-02-04', 50), (11, '2026-02-17', 50),
    (12, '2026-02-07', 50), (12, '2026-02-18', 50),
    (13, '2026-02-13', 50), (13, '2026-02-24', 50),
    (15, '2026-02-21', 50), (15, '2026-02-28', 50),
    (16, '2026-02-10', 50), (16, '2026-02-20', 50),
    (17, '2026-02-26', 50),
    (18, '2026-02-08', 50), (18, '2026-02-15', 50), (18, '2026-02-27', 50),
    (19, '2026-02-22', 50),
    (20, '2026-02-12', 50), (20, '2026-02-23', 50),
    (21, '2026-03-01', 50),
    (22, '2026-02-16', 50), (22, '2026-02-26', 50),
    (23, '2026-02-14', 50), (23, '2026-02-24', 50), (23, '2026-03-04', 50),
    (25, '2026-02-18', 50), (25, '2026-02-28', 50),
    (26, '2026-03-03', 50), (26, '2026-03-08', 50),
    (27, '2026-02-19', 50), (27, '2026-03-01', 50),
    (29, '2026-02-21', 50), (29, '2026-03-05', 50), (29, '2026-03-11', 50),
    (30, '2026-03-06', 50),
    (31, '2026-02-25', 50), (31, '2026-03-07', 50), (31, '2026-03-13', 50),
    (32, '2026-03-09', 50),
    (33, '2026-02-27', 50), (33, '2026-03-10', 50),
    (34, '2026-03-04', 50), (34, '2026-03-12', 50),
    (36, '2026-03-05', 50), (36, '2026-03-14', 50),
    (37, '2026-03-09', 50),
    (38, '2026-03-07', 50), (38, '2026-03-15', 50), (38, '2026-03-21', 50),
    (39, '2026-03-13', 50),
    (40, '2026-03-10', 50), (40, '2026-03-17', 50),
    (41, '2026-03-18', 50),
    (42, '2026-03-11', 50), (42, '2026-03-19', 50),
    (43, '2026-03-08', 50), (43, '2026-03-16', 50), (43, '2026-03-22', 50),
    (44, '2026-03-14', 50),
    (45, '2026-03-12', 50), (45, '2026-03-20', 50),
    (46, '2026-03-17', 50),
    (47, '2026-03-15', 50), (47, '2026-03-23', 50),
    (48, '2026-03-18', 50), (48, '2026-03-24', 50),
    (49, '2026-03-16', 50), (49, '2026-03-22', 50), (49, '2026-03-27', 50),
    (50, '2026-03-21', 50);

-- +20 par évaluation publiée (évaluateur, date du résumé évalué)
INSERT INTO point (utilisateur_id, date, nombre) VALUES
    (42, '2026-02-01', 20),
    (9,  '2026-02-10', 20),
    (3,  '2026-02-05', 20),
    (49, '2026-02-20', 20),
    (19, '2026-01-26', 20),
    (17, '2026-02-03', 20),
    (16, '2026-02-15', 20),
    (10, '2026-02-08', 20),
    (49, '2026-02-08', 20),
    (8,  '2026-01-29', 20),
    (45, '2026-02-06', 20),
    (49, '2026-02-22', 20),
    (36, '2026-02-12', 20),
    (6,  '2026-02-02', 20),
    (39, '2026-02-14', 20),
    (29, '2026-02-09', 20),
    (3,  '2026-02-19', 20),
    (2,  '2026-01-31', 20),
    (6,  '2026-02-11', 20),
    (15, '2026-02-23', 20),
    (16, '2026-02-16', 20),
    (34, '2026-02-16', 20),
    (40, '2026-02-04', 20),
    (2,  '2026-02-17', 20),
    (37, '2026-02-07', 20),
    (14, '2026-02-18', 20),
    (47, '2026-02-13', 20),
    (43, '2026-02-24', 20),
    (46, '2026-02-21', 20),
    (36, '2026-02-28', 20),
    (28, '2026-02-10', 20),
    (15, '2026-02-20', 20),
    (30, '2026-02-26', 20),
    (39, '2026-02-08', 20),
    (19, '2026-02-15', 20),
    (1,  '2026-02-27', 20),
    (50, '2026-02-22', 20),
    (11, '2026-02-22', 20),
    (46, '2026-02-12', 20),
    (29, '2026-02-23', 20),
    (23, '2026-03-01', 20),
    (18, '2026-02-16', 20),
    (10, '2026-02-26', 20),
    (14, '2026-02-14', 20),
    (50, '2026-02-24', 20),
    (6,  '2026-02-18', 20),
    (26, '2026-02-28', 20),
    (7,  '2026-03-03', 20),
    (23, '2026-03-08', 20),
    (23, '2026-02-19', 20),
    (40, '2026-03-01', 20),
    (17, '2026-02-21', 20),
    (3,  '2026-03-05', 20),
    (48, '2026-03-06', 20),
    (31, '2026-03-06', 20),
    (36, '2026-02-25', 20),
    (8,  '2026-03-07', 20),
    (25, '2026-03-13', 20),
    (6,  '2026-03-09', 20),
    (37, '2026-02-27', 20),
    (19, '2026-03-10', 20),
    (42, '2026-03-04', 20),
    (41, '2026-03-12', 20),
    (24, '2026-03-05', 20),
    (38, '2026-03-14', 20),
    (13, '2026-03-09', 20),
    (47, '2026-03-09', 20),
    (5,  '2026-03-07', 20),
    (3,  '2026-03-15', 20),
    (44, '2026-03-13', 20),
    (15, '2026-03-10', 20),
    (19, '2026-03-17', 20),
    (6,  '2026-03-18', 20),
    (15, '2026-03-11', 20),
    (7,  '2026-03-19', 20),
    (25, '2026-03-08', 20),
    (18, '2026-03-16', 20),
    (30, '2026-03-22', 20),
    (41, '2026-03-14', 20),
    (24, '2026-03-14', 20),
    (11, '2026-03-12', 20),
    (24, '2026-03-20', 20),
    (23, '2026-03-17', 20),
    (14, '2026-03-15', 20),
    (43, '2026-03-23', 20),
    (18, '2026-03-18', 20),
    (45, '2026-03-24', 20),
    (44, '2026-03-16', 20),
    (42, '2026-03-22', 20),
    (5,  '2026-03-27', 20),
    (39, '2026-03-21', 20),
    (41, '2026-03-21', 20);

