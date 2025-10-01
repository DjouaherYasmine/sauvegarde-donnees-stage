import oracledb
import os
import shutil

# === 1. Connexion à Oracle ===
try:
    connection = oracledb.connect(
        user="C##PROJET",          # utilisateur Oracle
        password="projet1",        # mot de passe
        dsn="localhost:1521/FREE"  # hôte:port/service_name
    )
    print("[OK] Connexion Oracle réussie")
except Exception as e:
    print("[ERREUR] Connexion Oracle:", e)
    exit(1)

cursor = connection.cursor()

# === 2. Récupération des dossiers clôturés ===
try:
    cursor.execute("SELECT dossier_id FROM dossiers WHERE cloture = 'Y'")
    dossiers = cursor.fetchall()
    print(f"[INFO] {len(dossiers)} dossiers clôturés trouvés")
except Exception as e:
    print("[ERREUR] Requête SQL:", e)
    connection.close()
    exit(1)

# === 3. Déplacement des dossiers ===
base_dir = r"D:/production"   
archive_dir = r"D:/archived"

os.makedirs(archive_dir, exist_ok=True)

for (dossier_id,) in dossiers:  # chaque ligne = tuple (dossier_id,)
    source = os.path.join(base_dir, dossier_id)
    destination = os.path.join(archive_dir, dossier_id)

    if os.path.exists(source):
        try:
            shutil.move(source, destination)
            print(f"[OK] {dossier_id} déplacé vers archived")
        except Exception as e:
            print(f"[ERREUR] Impossible de déplacer {dossier_id}:", e)
    else:
        print(f"[WARN] {dossier_id} n'existe pas dans projet1")

# === 4. Fermeture connexion ===
cursor.close()
connection.close()
print("[FIN] Script terminé")
