# Mettre l'application en ligne gratuitement (Render + Neon)

Tout tourne sur les offres gratuites : le site et l'API sur **Render**, la base de données sur
**Neon**. Aucune carte bancaire n'est demandée. L'opération se fait depuis un téléphone.

## 1. La base de données (Neon)

1. Ouvrez [neon.tech](https://neon.tech) → **Sign up with GitHub**.
2. Créez un projet (nom : `physique-chimie`, région la plus proche).
3. Sur le tableau de bord, copiez la **Connection string** — elle ressemble à :
   `postgresql://user:password@ep-xxxx.neon.tech/neondb?sslmode=require`

## 2. Le site et l'API (Render)

1. Ouvrez [render.com](https://render.com) → **Sign up with GitHub** → autorisez l'accès au
   dépôt `Pct-6e-terminale-`.
2. Tableau de bord → **New +** → **Blueprint** → choisissez le dépôt.
   Render lit le fichier `render.yaml` et crée les deux services (`pct-api`, `pct-web`).
3. Render demande les valeurs manquantes. Remplissez ainsi :

   | Champ | Valeur |
   | --- | --- |
   | `DATABASE_URL` | la connection string Neon de l'étape 1, **en retirant la fin `?sslmode=require`** |
   | `MISTRAL_API_KEY` | votre clé API de [console.mistral.ai/api-keys](https://console.mistral.ai/api-keys) |
   | `PCT_ADMIN_CODE` | votre code vendeur secret (ex. `Vendeur2026!`) — ne le donnez à personne |
   | `CORS_ORIGIN` | laissez vide pour l'instant (étape 4) |
   | `VITE_API_URL` | laissez vide pour l'instant (étape 4) |

4. Cliquez **Apply**. Les deux services se construisent (5 à 10 minutes la première fois).
5. Quand les deux sont **Live**, notez leurs adresses :
   - API : `https://pct-api-xxxx.onrender.com`
   - Site : `https://pct-web-xxxx.onrender.com`

## 3. Relier le site et l'API

Chaque service doit connaître l'adresse de l'autre :

1. Sur Render, ouvrez `pct-api` → **Environment** → `CORS_ORIGIN` = l'adresse du **site**
   (ex. `https://pct-web-xxxx.onrender.com`) → **Save** (redéploiement automatique).
2. Ouvrez `pct-web` → **Environment** → `VITE_API_URL` = l'adresse de l'**API**
   (ex. `https://pct-api-xxxx.onrender.com`) → **Save**.
3. Attendez le redéploiement des deux, ouvrez l'adresse du **site** : l'écran d'accueil
   demande un code d'accès.

## 4. Vendre

1. Ouvrez `https://pct-web-xxxx.onrender.com/admin`, entrez votre `PCT_ADMIN_CODE`.
2. Générez des codes (nombre, durée en jours), copiez-les, vendez-les par Mobile Money.
3. Les élèves ouvrent l'adresse du site sur n'importe quel téléphone, entrent leur code :
   cours par niveau, solveur photo/PDF, historique.

## À savoir sur le gratuit

- **Mise en veille** : après 15 minutes sans visite, chaque service s'endort ; la première
  visite suivante met 30 à 60 secondes à répondre. Les visites d'élèves la réveillent.
- **Clé API Mistral** : chaque résolution consomme votre palier (gratuit, puis payant au
  token). Suivez la consommation sur la console Mistral.
- **Postgres Neon** : gratuit jusqu'à ~0,5 Go — des années de codes et d'historique.
- Pour un **nom de domaine** (ex. `monappli-pc.com`), ajoutez-le plus tard sur Render
  (Settings → Custom Domains).
