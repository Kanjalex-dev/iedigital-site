# Pages d'Escapades (application iOS d'IE DIGITAL). Exécuté par build.py.
ESCAPADES_PAGES = [
    ("escapades.html", "Escapades"),
    ("escapades-assistance.html", "Escapades — Assistance"),
    ("escapades-confidentialite.html", "Escapades — Confidentialité"),
]
ESCAPADES_TITRES = {
    "escapades.html": "Escapades — IE DIGITAL",
    "escapades-assistance.html": "Assistance — Escapades",
    "escapades-confidentialite.html": "Confidentialité — Escapades",
}
ESCAPADES_BODIES = {}
ESCAPADES_BODIES["escapades.html"] = ("""
<p class="eyebrow">Application iOS</p>
<h1>Escapades</h1>
<p class="lede">Dis ton envie, Escapades compose l'escapade : le sport, le lieu, le bon
moment et la nuit sur place, au départ de chez toi.</p>

<section>
  <h2>En bref</h2>
  <dl class="facts">
    <div><dt>Plateforme</dt><dd>iPhone, iOS 18 et plus. Widget pour l'écran d'accueil.</dd></div>
    <div><dt>Pour qui</dt><dd>Les sportifs des Hauts-de-France et de Belgique : sorties locales dans le Nord et sur la Côte d'Opale, séjours en vol direct depuis Lille-Lesquin, Charleroi et Bruxelles, ou en train.</dd></div>
    <div><dt>Compte</dt><dd>Aucun. Pas de serveur Escapades, pas de publicité, pas de traceur.</dd></div>
    <div><dt>Données</dt><dd>Ton profil et tes escapades restent sur l'iPhone. IE DIGITAL ne reçoit rien.</dd></div>
    <div><dt>Formule</dt><dd>Gratuite.</dd></div>
    <div><dt>Éditeur</dt><dd>IE DIGITAL</dd></div>
  </dl>
</section>

<section>
  <h2>Aide et informations</h2>
  <ul>
    <li><a href="escapades-assistance.html">Assistance et questions fréquentes</a></li>
    <li><a href="escapades-confidentialite.html">Politique de confidentialité</a></li>
    <li><a href="mailto:contact@iedigital.fr?subject=Escapades%20%E2%80%94%20assistance">Nous écrire : contact@iedigital.fr</a></li>
  </ul>
</section>
""", "Escapades, application iOS éditée par IE DIGITAL : des sorties et des séjours sportifs composés pour toi, au départ de Lille et de la Belgique. Assistance et confidentialité.")

ESCAPADES_BODIES["escapades-assistance.html"] = ("""
<p class="eyebrow"><a href="escapades.html">Escapades</a></p>
<h1>Assistance</h1>
<p class="lede">Escapades, application iOS · IE DIGITAL</p>

<p class="note"><b>Nous écrire : <a href="mailto:contact@iedigital.fr?subject=Escapades%20%E2%80%94%20assistance">contact@iedigital.fr</a></b><br>
Réponse sous 3 jours ouvrés. Indiquez le modèle de votre iPhone, la version d'iOS et, si possible, une capture d'écran.</p>

<section class="faq">
<h2>Questions fréquentes</h2>

<details>
<summary>Faut-il créer un compte ?</summary>
<p>Non. Escapades fonctionne sans compte et sans serveur. Votre profil (lieu de départ, sports, niveau, matériel) et vos escapades restent sur votre iPhone. Détails dans la <a href="escapades-confidentialite.html">politique de confidentialité</a>.</p>
</details>

<details>
<summary>Je n'habite pas près de Lille</summary>
<p>Escapades est pensée pour les Hauts-de-France et la Belgique : les sorties locales couvrent le Nord et la Côte d'Opale, et les séjours partent de Lille-Lesquin, Charleroi et Bruxelles. Ailleurs, l'app reste utilisable pour les séjours, mais les sorties de proximité seront rares.</p>
</details>

<details>
<summary>Les prix sont-ils réels ?</summary>
<p>Par défaut, ce sont des estimations, et chaque séjour ouvre Google Flights, Skyscanner, Booking ou SNCF Connect déjà réglés sur vos dates. Si vous ajoutez votre propre clé SerpApi dans <i>Tes escapades › Réglages › Prix en direct</i>, les prix du jour s'affichent, marqués « Prix réel du jour ». L'app limite elle-même le nombre de recherches pour rester dans l'offre gratuite de SerpApi.</p>
</details>

<details>
<summary>D'où viennent la météo et le climat ?</summary>
<p>D'Open-Meteo : climat mois par mois (moyennes 2018-2025), température de la mer, houle, enneigement, et prévisions des prochains jours. Les jours fériés viennent de Nager.Date, les vacances scolaires du ministère de l'Éducation nationale.</p>
</details>

<details>
<summary>Le widget n'affiche rien</summary>
<p>Ouvrez l'app une fois après l'avoir installée, terminez le premier lancement, puis ajoutez le widget « Ta prochaine fenêtre ». Il se met à jour plusieurs fois par jour.</p>
</details>

<details>
<summary>La dictée ne marche pas</summary>
<p>Autorisez le micro et la reconnaissance vocale dans <i>Réglages › Escapades</i>. Le micro n'écoute que lorsque vous touchez le bouton micro.</p>
</details>

<details>
<summary>Comment tout effacer ?</summary>
<p>Dans <i>Tes escapades › Réglages</i>, touchez <i>Tout oublier</i>. Supprimer l'app a le même effet. Les événements ajoutés à votre calendrier et les listes créées dans Rappels restent dans ces apps.</p>
</details>
</section>
""", "Assistance de l'application Escapades : compte, prix, météo, widget, dictée, effacement, contact.")

ESCAPADES_BODIES["escapades-confidentialite.html"] = ("""
<p class="eyebrow"><a href="escapades.html">Escapades</a></p>
<h1>Politique de confidentialité</h1>
<p class="lede">Escapades, application iOS · version du 29 novembre 2026</p>

<div class="note" style="margin-bottom:32px">
<p style="margin:0"><b>En bref.</b> Escapades n'a ni compte, ni serveur, ni outil de mesure d'audience, ni publicité. Votre profil et vos escapades restent sur votre iPhone. IE DIGITAL, l'éditeur, ne reçoit aucune de vos données et ne peut pas y accéder. Pour composer une escapade, l'app interroge des services publics de météo et d'information, sans jamais leur transmettre votre identité.</p>
</div>

<h2>1. Qui est responsable</h2>
<p>L'éditeur d'Escapades est <b>IE DIGITAL</b>, SARL à associé unique immatriculée au RCS de Lille Métropole sous le numéro 822 744 116, dont le siège est au 31 rue du Président Kennedy, 59237 Verlinghem, France. Directeur de la publication : Alexandre Elard, gérant. Contact : <a href="mailto:contact@iedigital.fr">contact@iedigital.fr</a>. IE DIGITAL ne reçoit aucune donnée issue de l'application et n'a pas désigné de délégué à la protection des données ; pour toute question, écrivez à cette adresse.</p>

<h2>2. Les données conservées sur l'iPhone</h2>
<ul>
<li><b>Profil</b> : nom et coordonnées approximatives de votre lieu de départ, sports, niveau, matériel, préférence pour les départs de Belgique, rappel de la veille. Sert à composer vos escapades.</li>
<li><b>Escapades</b> : celles que vous gardez, cochez ou comparez, et les dernières recommandations de l'accueil.</li>
<li><b>Clés de prix</b> : la clé SerpApi ou Travelpayouts que vous avez choisi d'ajouter, et un compteur mensuel de recherches.</li>
<li><b>Prix relevés</b> : gardés 24 heures dans le cache de l'app.</li>
</ul>
<p>Le widget lit une copie de votre lieu de départ et de votre sport principal, dans un espace partagé entre l'app et son widget, sur l'iPhone.</p>
<p>Escapades ne vous demande ni nom, ni adresse électronique, ni numéro de téléphone, et n'utilise ni votre position GPS ni Apple Santé.</p>

<h2>3. Les services interrogés</h2>
<p>Pour fonctionner, l'app interroge les services ci-dessous directement depuis votre iPhone. Ils reçoivent ce qui est nécessaire à la réponse, sans votre identité ; ils peuvent voir l'adresse IP de votre connexion, comme tout site web.</p>
<ul>
<li><b>Open-Meteo</b> (open-meteo.com) : coordonnées de votre lieu de départ et des destinations, pour la météo, la mer et la neige.</li>
<li><b>Wikipédia</b> (Wikimedia Foundation) : nom des destinations, pour leur résumé et leur photo.</li>
<li><b>open.er-api.com</b> : code des devises, pour le taux de change.</li>
<li><b>Nager.Date</b> et <b>data.education.gouv.fr</b> : année et pays, pour les jours fériés et les vacances scolaires.</li>
<li><b>Apple</b> : l'adresse que vous saisissez au premier lancement (pour la situer sur la carte), les recherches de lieux sur la carte, et la dictée. La reconnaissance vocale se fait sur l'iPhone quand iOS le permet ; sinon, l'audio de votre envie est traité par Apple. La compréhension de l'envie par Apple Intelligence se fait sur l'iPhone.</li>
<li><b>SerpApi</b> et <b>Travelpayouts</b>, uniquement si vous ajoutez votre propre clé : aéroports, villes et dates du séjour, pour le prix du jour. Ces services relèvent de votre propre compte chez eux.</li>
</ul>
<p>Les liens « Voir les vols », « Voir les hôtels » ou « Voir les trains » ouvrent Google Flights, Skyscanner, Booking, Aviasales ou SNCF Connect dans Safari avec la destination et les dates. Ce qui se passe ensuite relève de ces sites.</p>

<h2>4. Calendrier, Rappels, notifications, partage</h2>
<ul>
<li><b>Calendrier</b> : accès en écriture seule, uniquement quand vous touchez « Ajouter au calendrier ». Escapades ne lit pas votre agenda.</li>
<li><b>Rappels</b> : uniquement quand vous créez la liste du sac.</li>
<li><b>Notifications</b> : rappel de la veille, fenêtres météo et baisses de prix, programmés sur l'iPhone, sans serveur.</li>
<li><b>Partage</b> : le texte d'une escapade ne sort que si vous le partagez vous-même avec la feuille de partage d'iOS.</li>
</ul>

<h2>5. Mesure d'audience, publicité, traceurs</h2>
<p>Escapades ne contient aucun outil de mesure d'audience, aucune publicité, aucun traceur et aucun kit tiers. Si vous avez accepté dans iOS de partager vos analyses avec les développeurs, Apple peut transmettre à IE DIGITAL des rapports de plantage et des statistiques non nominatives ; vous pouvez modifier ce choix dans <i>Réglages › Confidentialité et sécurité › Analyse et améliorations</i>.</p>

<h2>6. Durée de conservation et effacement</h2>
<ul>
<li>Profil, escapades et clés : sur votre iPhone, jusqu'à ce que vous les effaciez.</li>
<li>Prix relevés : 24 heures.</li>
<li><i>Tes escapades › Réglages › Tout oublier</i> supprime les données d'Escapades ; supprimer l'app a le même effet.</li>
<li>Les courriels échangés avec IE DIGITAL sont conservés au plus 3 ans après le dernier échange.</li>
</ul>

<h2>7. Vos droits</h2>
<p>Vous disposez d'un droit d'accès, de rectification, d'effacement, de limitation, de portabilité et d'opposition. Comme IE DIGITAL ne détient aucune de vos données d'Escapades, vous les exercez directement dans l'app. Pour toute autre demande, écrivez à <a href="mailto:contact@iedigital.fr">contact@iedigital.fr</a> ; une réponse vous sera apportée sous un mois. Vous pouvez introduire une réclamation auprès de la CNIL, 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07 (<a href="https://www.cnil.fr">www.cnil.fr</a>).</p>

<h2>8. Évolution de cette politique</h2>
<p>Toute modification importante vous sera signalée dans l'app avant de s'appliquer. La date de version figure en tête de cette page.</p>

<h2>Mentions légales</h2>
<ul>
<li><b>Éditeur</b> : IE DIGITAL, SARL à associé unique, RCS Lille Métropole 822 744 116, TVA intracommunautaire FR42 822 744 116. Siège : 31 rue du Président Kennedy, 59237 Verlinghem, France. E-mail : <a href="mailto:contact@iedigital.fr">contact@iedigital.fr</a>. Voir aussi les <a href="https://iedigital.fr/mentions-legales.html">mentions légales</a>.</li>
<li><b>Directeur de la publication</b> : Alexandre Elard, gérant.</li>
<li><b>Hébergeur de cette page</b> : GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</li>
<li><b>Distribution de l'application</b> : App Store, exploité par Apple Distribution International Ltd., Hollyhill Industrial Estate, Hollyhill, Cork, Irlande.</li>
</ul>
""", "Politique de confidentialité de l'application Escapades : aucun compte, aucune donnée transmise à l'éditeur, profil conservé sur votre iPhone.")
