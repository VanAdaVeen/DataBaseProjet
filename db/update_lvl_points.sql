UPDATE utilisateur
SET propoints = COALESCE((
    SELECT SUM(nombre) FROM point WHERE point.utilisateur_id = utilisateur.identifiant
), 0);

UPDATE utilisateur
SET proniveau = 1 + FLOOR(SQRT(
    COALESCE((
        SELECT SUM(nombre)
        FROM point
        WHERE point.utilisateur_id = utilisateur.identifiant
          AND nombre > 0
    ), 0) / 50.0
));