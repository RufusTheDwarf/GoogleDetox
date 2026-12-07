# GoogleDetox // Guide français

[Accueil](../README.md) · [English](guide-en.md) · [Checklist](checklist.md)

Tu n'as pas besoin de supprimer Google pour réduire certaines collectes facultatives. Le but est de choisir, pas de désactiver tout ce qui porte le nom Google. Les intitulés ci-dessous sont des repères : utilise la recherche des Paramètres si ton constructeur les déplace.

## 1. Préparation

1. Note le modèle, la version Android et le niveau du correctif de sécurité dans Paramètres > À propos du téléphone.
2. Vérifie les mises à jour, ta sauvegarde, les codes de récupération et l'accès à ton compte. Assure-toi de pouvoir retrouver contacts, photos et données importantes.
3. Note la valeur initiale de chaque réglage. Ne supprime aucune donnée à ce stade. Change un réglage à la fois.

## 2. Compte Google

### Publicité personnalisée

Ouvre [My Ad Center](https://myadcenter.google.com/) avec le compte concerné, puis désactive la personnalisation si tu le souhaites. Les annonces ne disparaissent pas. Les réglages peuvent affecter plusieurs appareils connectés au même compte.

### Activité Web et applications

Ouvre [les commandes d'activité](https://myaccount.google.com/activitycontrols). Choisis Activité sur le Web et les applications, puis désactive l'enregistrement futur ou règle une suppression automatique. Certaines recommandations et fonctions personnalisées peuvent changer. L'arrêt de l'enregistrement ne supprime pas automatiquement toutes les données antérieures ni toutes les collectes techniques.

### Historique YouTube et Timeline

Dans les commandes d'activité, examine l'historique YouTube. Pour Timeline, ouvre Maps > profil > Vos trajets, puis examine ses réglages. Les options varient selon le compte et la migration des données sur l'appareil. Ne supprime pas l'historique si tu souhaites le conserver.

### Applications connectées

Consulte [les connexions tierces](https://myaccount.google.com/connections). Retire uniquement les accès dont tu n'as plus besoin. Une application utilisant la connexion Google peut perdre l'accès : vérifie une autre méthode de connexion avant de la révoquer.

Pour les anciennes données, [Google Takeout](https://takeout.google.com/) permet d'exporter les données disponibles. La suppression d'historique est potentiellement irréversible ; elle est facultative et ne fait pas partie du parcours de base.

## 3. Appareil

### Utilisation et diagnostics

Dans Paramètres, recherche « utilisation et diagnostics ». Sur certains appareils, le réglage se trouve dans Google > Tous les services. Désactive le partage facultatif si tu le souhaites. Les services essentiels restent accessibles selon Google. Ce réglage ne contrôle pas toutes les collectes de l'appareil ou du constructeur.

### Permissions

Dans Paramètres > Applications > application concernée > Autorisations, examine localisation, microphone, caméra et contacts. Choisis « uniquement pendant l'utilisation » ou « ne pas autoriser » quand la fonction n'est pas nécessaire. Teste ensuite l'application. Pour une vue globale, cherche « gestionnaire d'autorisations » ou « tableau de bord de confidentialité ».

### Localisation

Gère les droits de localisation par application. Une carte peut avoir besoin de la position précise, contrairement à de nombreux jeux. Ne désactive pas globalement les fonctions d'urgence ou de récupération pour suivre ce guide.

### Sécurité

Conserve Play Protect, les mises à jour Android et Google Play, le verrouillage de l'écran et une solution de sauvegarde. Ne désactive pas les services Google Play, le gestionnaire de permissions, le programme d'installation ou le fournisseur WebView actif. Un avertissement de sécurité mérite d'être compris, pas ignoré.

## 4. Applications

Dans Paramètres > Applications, examine les applications que tu n'utilises pas. Si le bouton Désactiver est proposé, commence par une application autonome facultative. Par exemple, YouTube ou Google TV uniquement si tu ne les utilises pas et n'en dépends pas. Certains appareils ne proposent pas ces options. Ne force pas la désactivation avec ADB. Une désactivation peut aussi retirer des mises à jour ou affecter les données locales selon l'appareil.

Après chaque changement, teste les appels, SMS, notifications, accès aux comptes, navigation, authentification bancaire et fonctions nécessaires. Si quelque chose ne fonctionne plus, restaure le dernier réglage selon le [guide de récupération](recovery.md).

## 5. Suite

Complète la [checklist](checklist.md) ou ouvre `offline/index.html` depuis le ZIP. Tu peux aussi effectuer un inventaire [ADB facultatif](adb.md), sans modification de l'appareil.

La prochaine étape est [FirstAPK](https://github.com/RufusTheDwarf/FirstAPK). Aucune désactivation de Play Protect n'est nécessaire pour passer au chapitre suivant.

[Sources officielles](sources.md) · [Notes par constructeur](devices.md)
