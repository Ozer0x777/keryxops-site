# Site KeryxOps

Site de présentation de Keryx, gestion des incidents de sécurité pour SOC Wazuh, open source :
https://github.com/Ozer0x777/keryx

Page statique (HTML et CSS), sans dépendance, sans outil de construction et sans ressource externe : ni police en
ligne, ni CDN, ni mesure d'audience.

## Contenu

| Fichier | Rôle |
|---|---|
| `index.html` | La page |
| `style.css` | Styles, aux couleurs de l'interface de Keryx |
| `assets/logo-keryxops.svg` | Logo pour fond sombre |
| `assets/logo-keryxops-clair.svg` | Logo pour fond clair (documents, PDF) |
| `assets/icone-keryxops.svg` | Icône seule (onglet, avatar) |
| `assets/captures/` | Captures de Keryx prises sur le banc d'essai : clients, équipements et alertes fictifs |
| `CNAME` | Domaine du site pour GitHub Pages |

## Voir en local

Ouvrir `index.html` dans un navigateur.

## Publier (GitHub Pages)

1. Réglages du dépôt, Pages : source « Deploy from a branch », branche `main`, dossier `/`.
2. Chez le registrar de `keryxops.fr` : enregistrements A et AAAA de l'apex vers les adresses de GitHub Pages
   (documentation GitHub « Managing a custom domain for your GitHub Pages site »), et `www` en CNAME vers
   `ozer0x777.github.io`.
3. Une fois le DNS vérifié par GitHub : cocher « Enforce HTTPS ».

Le site publié est public, même si le dépôt est privé.

## Contribuer

Mêmes règles que Keryx : commits signés (`git commit -s`, DCO), messages en français.
