"""Textes des pages légales du site Trackcover (confidentialité et conditions d'utilisation), en 5 langues.

Utilisé par construire.py. Dans les textes, {CONF} et {CGU} sont remplacés par l'adresse de la page
de la même langue, et {GPOL} par le lien vers les règles Google sur les données utilisateur.
Les sections sont des paires (titre, contenu HTML).

Décisions du 13/12/2026 (Radouane) : âge minimum 15 ans ; pages en 5 langues ; clause de transfert
en cas de rachat incluse. Textes rédigés par Claude, à faire relire par un avocat avant l'ouverture
publique (point juridique déjà prévu dans la roadmap).
"""

MAJ_CGU = {"fr": "13 décembre 2026", "en": "13 December 2026", "es": "13 de diciembre de 2026",
           "pt": "13 de dezembro de 2026", "de": "13. Dezember 2026"}
# 15/12/2026 : questions facultatives de la liste d'attente (seule la page Confidentialité change).
MAJ_CONF = {"fr": "15 décembre 2026", "en": "15 December 2026", "es": "15 de diciembre de 2026",
            "pt": "15 de dezembro de 2026", "de": "15. Dezember 2026"}

CHEMINS = {
    "fr": {"conf": "/confidentialite/", "cgu": "/conditions/"},
    "en": {"conf": "/en/privacy/", "cgu": "/en/terms/"},
    "es": {"conf": "/es/privacidad/", "cgu": "/es/condiciones/"},
    "pt": {"conf": "/pt/privacidade/", "cgu": "/pt/termos/"},
    "de": {"conf": "/de/datenschutz/", "cgu": "/de/nutzungsbedingungen/"},
}

FOURNISSEURS = ('<a href="https://myaccount.google.com/permissions">Google</a>, '
                '<a href="https://account.live.com/consent/Manage">Microsoft</a>, '
                '<a href="https://login.yahoo.com/myaccount/security/">Yahoo / AOL</a>')


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def p(texte):
    return f"<p>{texte}</p>"


TEXTES = {}

# ---------------------------------------------------------------- français
TEXTES["fr"] = {
    "ui": {"conf": "Confidentialité", "cgu": "Conditions d'utilisation", "accueil": "Accueil",
           "maj": "Dernière mise à jour : {date}", "langue": "Langue"},
    "conf": {
        "titre": "Confidentialité",
        "desc": "Ce que Trackcover lit dans vos mails, ce qu'il garde et ce qu'il n'en fait jamais.",
        "intro": "Trackcover vous montre, au même endroit, vos achats faits en ligne et le suivi de vos colis. Pour cela, Trackcover lit les mails de commande et de livraison des boîtes que vous choisissez de connecter. Cette page dit ce que Trackcover lit, ce qu'il garde, ce qu'il n'en fait jamais, et comment tout arrêter.",
        "sections": [
            ("Ce que Trackcover lit", ul(
                "Seulement les boîtes que vous connectez vous-même, après l'écran d'autorisation de votre fournisseur (Google, Microsoft, Yahoo / AOL) ou avec le mot de passe que vous donnez pour une boîte IMAP (La Poste…).",
                "Un accès en <b>lecture seule</b> : Trackcover n'envoie, ne supprime et ne modifie jamais un mail.",
                "Parmi vos mails, seulement ceux qui concernent une commande, un envoi ou une livraison.",
                "Pour vous connecter à Trackcover avec Google ou Microsoft : votre nom, votre adresse et l'identifiant de votre compte, jamais l'accès à vos mails.")),
            ("Ce que Trackcover garde", ul(
                "Les informations tirées des mails de commande : marchand, numéro de commande, articles, montant, dates, numéro de suivi, transporteur, étapes de livraison, et la boîte d'où vient chaque mail.",
                "Le <b>contenu des mails n'est pas conservé</b>.",
                "Les clés d'accès à vos boîtes (jetons, mot de passe IMAP), <b>chiffrées</b>.",
                "Les comptes Google ou Microsoft avec lesquels vous vous connectez à Trackcover, et vos sessions ouvertes.")),
            ("Ce que Trackcover n'en fait jamais", ul(
                "Les données issues de vos boîtes servent uniquement à vous afficher vos achats et vos colis.",
                "Elles ne sont ni vendues ni transmises à des tiers, et ne servent pas à la publicité.",
                "Aucune personne ne lit vos mails : le traitement est automatique.",
                "Vous ne voyez que vos données ; une boîte partagée entre deux comptes n'ouvre jamais les autres boîtes de l'autre compte.",
                "L'utilisation et le transfert vers toute autre application des informations reçues des API Google respectent les <a href=\"{GPOL}\">règles sur les données utilisateur des services d'API Google</a>, y compris les exigences d'utilisation limitée (« Limited Use »).")),
            ("Comment Trackcover est financé", p(
                "Trackcover est gratuit et n'a aujourd'hui aucune source de revenu. Si cela change, vous en serez informé avant, et rien de ce qui est écrit ci-dessus ne changera sans votre accord.")),
            ("Vos choix", ul(
                "<b>Retirer l'accès</b> à une boîte : depuis votre fournisseur, à tout moment — " + FOURNISSEURS + " ; pour une boîte IMAP, en changeant le mot de passe donné à Trackcover.",
                "<b>Effacer vos données</b> : écrivez à l'adresse ci-dessous ; votre compte, vos boîtes, vos commandes et les clés d'accès sont effacés. Un bouton d'effacement dans l'application est en préparation.",
                "Vous disposez des droits d'accès, de rectification, d'effacement et d'opposition prévus par le RGPD, et pouvez saisir la CNIL (<a href=\"https://www.cnil.fr\">cnil.fr</a>).")),
            ("Sécurité", ul(
                "Clés d'accès chiffrées au repos, jamais écrites dans les journaux.",
                "Connexion à Trackcover protégée (session révocable, cookie inaccessible aux scripts).",
                "Le moins de données possible : seulement ce qu'il faut pour afficher vos achats.")),
            ("Âge minimum", p("Trackcover est réservé aux personnes de 15 ans et plus.")),
            ("Liste d'attente (site trackcover.app)", ul(
                "Si vous vous inscrivez à la liste d'attente, nous gardons votre adresse e-mail, la langue de la page et la date de votre accord. Si vous choisissez de répondre aux questions facultatives proposées juste après, nous gardons aussi vos réponses (messageries où vous recevez vos commandes, type de téléphone, pays, habitudes d'achat en ligne, comment vous avez connu Trackcover, envie de tester la bêta). Elles servent uniquement à préparer Trackcover et sa bêta.",
                "Elle sert uniquement à vous prévenir de l'ouverture de la bêta et du lancement de Trackcover. Aucune publicité, aucune revente, aucun partage.",
                "Vous confirmez votre inscription en cliquant sur le lien de l'e-mail de confirmation (double confirmation).",
                "Les inscriptions sont gérées pour notre compte par Brevo (Sendinblue SAS, France), qui les héberge dans l'Union européenne.",
                "Chaque e-mail contient un lien de désinscription. Vous pouvez aussi demander la suppression de votre adresse à contact@trackcover.app.",
                "Votre adresse est supprimée de la liste 3 ans après votre dernier contact avec nous (inscription, confirmation, clic sur un lien de nos e-mails ou message de votre part ; la simple ouverture d'un e-mail ne compte pas), ou plus tôt si vous vous désinscrivez. Seules des statistiques anonymes (nombre d'inscrits par langue et par mois) sont conservées ensuite.")),
            ("Contact", p(
                "Trackcover — Radouane El Harnafi, développeur indépendant, France.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a><br>Voir aussi les <a href=\"{CGU}\">conditions d'utilisation</a>.")),
        ],
    },
    "cgu": {
        "titre": "Conditions d'utilisation",
        "desc": "Les règles d'utilisation de l'application Trackcover et du site trackcover.app.",
        "intro": "Ces conditions s'appliquent à l'application Trackcover et au site trackcover.app. En créant un compte Trackcover, vous les acceptez. Elles complètent la page <a href=\"{CONF}\">Confidentialité</a>, qui dit ce que Trackcover lit, garde et n'en fait jamais.",
        "sections": [
            ("Le service", p(
                "Trackcover vous montre au même endroit vos achats faits en ligne et le suivi de vos colis, à partir des mails de commande et de livraison des boîtes que vous connectez. Trackcover est édité par Radouane El Harnafi, développeur indépendant, France (<a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>).")),
            ("Une bêta, sur invitation", ul(
                "Trackcover est aujourd'hui en phase de test (bêta), ouverte sur invitation et gratuite.",
                "Le service peut contenir des erreurs, changer, être interrompu pour maintenance, ou s'arrêter. Nous vous prévenons à l'avance de tout arrêt définitif, sauf urgence liée à la sécurité.",
                "Vos retours nous aident : vous pouvez les envoyer à contact@trackcover.app.")),
            ("Votre compte", ul(
                "Trackcover est réservé aux personnes de 15 ans et plus.",
                "Vous vous connectez avec un compte Google ou Microsoft. Vous êtes responsable de l'usage de votre compte et devez nous prévenir si vous pensez que quelqu'un d'autre l'utilise.",
                "Vous ne connectez que des boîtes aux lettres qui vous appartiennent ou que vous êtes autorisé à utiliser.")),
            ("Ce que Trackcover affiche", ul(
                "Les achats, les colis et les étapes de livraison sont reconstitués automatiquement à partir de vos mails et des informations des transporteurs. Ils peuvent être incomplets ou inexacts.",
                "Une livraison déduite, sans confirmation du transporteur ou du marchand, est signalée comme telle.",
                "Trackcover n'est partie à aucun de vos achats et ne remplace ni le marchand ni le transporteur : pour une réclamation, un retour ou un remboursement, adressez-vous à eux, dans leurs délais.")),
            ("Ce qui n'est pas permis", ul(
                "Tenter d'accéder aux données d'un autre utilisateur ou aux systèmes de Trackcover sans autorisation.",
                "Perturber le service, le surcharger ou en extraire les données de façon automatisée.",
                "Utiliser Trackcover pour une activité illégale ou pour lire les mails d'une personne sans son accord.")),
            ("Prix", p(
                "Trackcover est gratuit pendant la bêta. Si des offres payantes sont proposées plus tard, elles seront présentées à l'avance, avec leur prix, et ne s'appliqueront à vous qu'avec votre accord.")),
            ("Vos données, nos contenus", ul(
                "Vos données restent les vôtres. Trackcover les utilise uniquement pour vous rendre le service, comme décrit dans la page <a href=\"{CONF}\">Confidentialité</a>.",
                "Le nom Trackcover, le logo, le site et l'application appartiennent à leur éditeur ; vous pouvez les utiliser pour votre usage personnel du service.")),
            ("Responsabilité", ul(
                "Trackcover est fourni avec soin, mais sans garantie d'exactitude ni de disponibilité permanente, en particulier pendant la bêta.",
                "Dans les limites permises par la loi, l'éditeur n'est pas responsable des dommages indirects, ni des conséquences d'une information inexacte ou manquante (par exemple un délai de réclamation dépassé).",
                "Rien dans ces conditions ne limite les droits que la loi vous donne comme consommateur.")),
            ("Arrêter Trackcover", ul(
                "Vous pouvez arrêter à tout moment : retirez l'accès à vos boîtes et demandez l'effacement de vos données (voir <a href=\"{CONF}\">Confidentialité</a>, « Vos choix »).",
                "L'éditeur peut suspendre ou fermer un compte qui ne respecte pas ces conditions, après vous avoir prévenu, sauf urgence.")),
            ("Si Trackcover change de mains", p(
                "En cas de cession, de fusion ou de transfert de l'activité Trackcover, votre compte et vos données peuvent être transférés au repreneur, qui devra respecter la page Confidentialité. Vous en serez informé avant le transfert et pourrez fermer votre compte et faire effacer vos données avant qu'il ait lieu.")),
            ("Modifications", p(
                "Ces conditions peuvent évoluer. Toute modification importante vous sera annoncée à l'avance, par e-mail ou dans l'application. Si vous n'êtes pas d'accord, vous pouvez fermer votre compte avant son entrée en vigueur.")),
            ("Droit applicable", p(
                "Ces conditions sont soumises au droit français. En cas de désaccord, écrivez-nous d'abord à contact@trackcover.app : nous chercherons une solution amiable. Si vous résidez dans un autre pays de l'Union européenne, vous gardez la protection des règles impératives de votre pays.")),
            ("Contact", p(
                "Trackcover — Radouane El Harnafi, développeur indépendant, France.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>")),
        ],
    },
}

# ---------------------------------------------------------------- english
TEXTES["en"] = {
    "ui": {"conf": "Privacy", "cgu": "Terms of use", "accueil": "Home",
           "maj": "Last updated: {date}", "langue": "Language"},
    "conf": {
        "titre": "Privacy",
        "desc": "What Trackcover reads in your emails, what it keeps and what it never does with them.",
        "intro": "Trackcover shows you, in one place, the orders you placed online and the delivery status of your parcels. To do so, Trackcover reads the order and shipping emails of the mailboxes you choose to connect. This page explains what Trackcover reads, what it keeps, what it never does with it, and how to stop everything.",
        "sections": [
            ("What Trackcover reads", ul(
                "Only the mailboxes you connect yourself, through your provider's consent screen (Google, Microsoft, Yahoo / AOL) or with the password you provide for an IMAP mailbox.",
                "<b>Read-only</b> access: Trackcover never sends, deletes or changes an email.",
                "Among your emails, only those about an order, a shipment or a delivery.",
                "To sign in to Trackcover with Google or Microsoft: your name, email address and account identifier, never access to your emails.")),
            ("What Trackcover keeps", ul(
                "Details extracted from order emails: merchant, order number, items, amount, dates, tracking number, carrier, delivery steps, and the mailbox each email came from.",
                "<b>Email content is not stored.</b>",
                "Access keys to your mailboxes (tokens, IMAP password), <b>encrypted</b>.",
                "The Google or Microsoft accounts you sign in with, and your open sessions.")),
            ("What Trackcover never does", ul(
                "Data from your mailboxes is used only to show you your orders and parcels.",
                "It is not sold or shared with third parties, and not used for advertising.",
                "No person reads your emails: processing is automatic.",
                "You only see your own data; a mailbox shared by two accounts never opens the other account's mailboxes.",
                "Trackcover's use and transfer to any other app of information received from Google APIs will adhere to the <a href=\"{GPOL}\">Google API Services User Data Policy</a>, including the Limited Use requirements.")),
            ("How Trackcover is funded", p(
                "Trackcover is free and has no revenue today. If this changes, you will be told beforehand, and nothing written above will change without your consent.")),
            ("Your choices", ul(
                "<b>Revoke access</b> to a mailbox at any time from your provider: " + FOURNISSEURS + "; for an IMAP mailbox, change the password given to Trackcover.",
                "<b>Delete your data</b>: write to the address below; your account, mailboxes, orders and access keys are deleted. An in-app delete button is in preparation.",
                "You have the rights of access, rectification, erasure and objection under the GDPR, and may contact the French data protection authority (<a href=\"https://www.cnil.fr\">CNIL</a>).")),
            ("Security", ul(
                "Access keys encrypted at rest, never written to logs.",
                "Protected sign-in (revocable sessions, cookie not readable by scripts).",
                "As little data as possible: only what is needed to show your orders.")),
            ("Minimum age", p("Trackcover is for people aged 15 and over.")),
            ("Waitlist (trackcover.app website)", ul(
                "If you join the waitlist, we keep your email address, the language of the page and the date of your consent. If you choose to answer the optional questions shown right after, we also keep your answers (email services where you receive your orders, type of phone, country, online shopping habits, how you heard about Trackcover, interest in testing the beta). They are used only to prepare Trackcover and its beta.",
                "It is only used to tell you when the Trackcover beta and launch open. No advertising, no resale, no sharing.",
                "You confirm your sign-up by clicking the link in the confirmation email (double opt-in).",
                "Sign-ups are managed on our behalf by Brevo (Sendinblue SAS, France), which hosts them in the European Union.",
                "Every email includes an unsubscribe link. You can also ask for your address to be deleted at contact@trackcover.app.",
                "Your address is removed from the list 3 years after your last contact with us (sign-up, confirmation, clicking a link in our emails or a message from you; simply opening an email does not count), or earlier if you unsubscribe. Only anonymous statistics (number of sign-ups per language and per month) are kept afterwards.")),
            ("Contact", p(
                "Trackcover — Radouane El Harnafi, independent developer, France.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a><br>See also the <a href=\"{CGU}\">terms of use</a>.")),
        ],
    },
    "cgu": {
        "titre": "Terms of use",
        "desc": "The rules for using the Trackcover app and the trackcover.app website.",
        "intro": "These terms apply to the Trackcover app and the trackcover.app website. By creating a Trackcover account, you accept them. They complement the <a href=\"{CONF}\">Privacy</a> page, which explains what Trackcover reads, keeps and never does.",
        "sections": [
            ("The service", p(
                "Trackcover shows you, in one place, the orders you placed online and the tracking of your parcels, based on the order and shipping emails of the mailboxes you connect. Trackcover is published by Radouane El Harnafi, independent developer, France (<a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>).")),
            ("An invitation-only beta", ul(
                "Trackcover is currently in a test phase (beta), open by invitation and free of charge.",
                "The service may contain errors, change, be interrupted for maintenance, or stop. We will warn you in advance of any permanent shutdown, except in a security emergency.",
                "Your feedback helps: you can send it to contact@trackcover.app.")),
            ("Your account", ul(
                "Trackcover is for people aged 15 and over.",
                "You sign in with a Google or Microsoft account. You are responsible for the use of your account and must tell us if you believe someone else is using it.",
                "You only connect mailboxes that belong to you or that you are authorised to use.")),
            ("What Trackcover shows", ul(
                "Orders, parcels and delivery steps are rebuilt automatically from your emails and from carrier information. They may be incomplete or inaccurate.",
                "A delivery that is inferred, without confirmation from the carrier or the merchant, is labelled as such.",
                "Trackcover is not a party to any of your purchases and does not replace the merchant or the carrier: for a claim, a return or a refund, contact them, within their deadlines.")),
            ("What is not allowed", ul(
                "Trying to access another user's data or Trackcover's systems without permission.",
                "Disrupting or overloading the service, or extracting its data by automated means.",
                "Using Trackcover for an illegal activity or to read someone's emails without their consent.")),
            ("Price", p(
                "Trackcover is free during the beta. If paid plans are offered later, they will be presented in advance, with their price, and will only apply to you with your consent.")),
            ("Your data, our content", ul(
                "Your data remains yours. Trackcover uses it only to provide the service, as described on the <a href=\"{CONF}\">Privacy</a> page.",
                "The Trackcover name, logo, website and app belong to their publisher; you may use them for your personal use of the service.")),
            ("Liability", ul(
                "Trackcover is provided with care, but without any guarantee of accuracy or permanent availability, especially during the beta.",
                "To the extent permitted by law, the publisher is not liable for indirect damage, nor for the consequences of inaccurate or missing information (for example a missed claim deadline).",
                "Nothing in these terms limits the rights the law gives you as a consumer.")),
            ("Stopping Trackcover", ul(
                "You can stop at any time: revoke access to your mailboxes and ask for your data to be deleted (see <a href=\"{CONF}\">Privacy</a>, “Your choices”).",
                "The publisher may suspend or close an account that does not comply with these terms, after warning you, except in an emergency.")),
            ("If Trackcover changes hands", p(
                "If the Trackcover business is sold, merged or transferred, your account and data may be transferred to the new owner, who must comply with the Privacy page. You will be told before the transfer and may close your account and have your data deleted before it takes place.")),
            ("Changes", p(
                "These terms may change. Any significant change will be announced to you in advance, by email or in the app. If you disagree, you may close your account before it takes effect.")),
            ("Governing law", p(
                "These terms are governed by French law. If there is a disagreement, please write to us first at contact@trackcover.app and we will look for an amicable solution. If you live in another country of the European Union, you keep the protection of the mandatory rules of your country.")),
            ("Contact", p(
                "Trackcover — Radouane El Harnafi, independent developer, France.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>")),
        ],
    },
}

# ---------------------------------------------------------------- español (tú)
TEXTES["es"] = {
    "ui": {"conf": "Privacidad", "cgu": "Condiciones de uso", "accueil": "Inicio",
           "maj": "Última actualización: {date}", "langue": "Idioma"},
    "conf": {
        "titre": "Privacidad",
        "desc": "Lo que Trackcover lee en tus correos, lo que guarda y lo que nunca hace con ellos.",
        "intro": "Trackcover te muestra, en un solo lugar, tus compras en línea y el seguimiento de tus paquetes. Para ello, Trackcover lee los correos de pedido y de envío de los buzones que decides conectar. Esta página explica lo que Trackcover lee, lo que guarda, lo que nunca hace con ello y cómo pararlo todo.",
        "sections": [
            ("Lo que Trackcover lee", ul(
                "Solo los buzones que conectas tú mismo, tras la pantalla de autorización de tu proveedor (Google, Microsoft, Yahoo / AOL) o con la contraseña que das para un buzón IMAP.",
                "Un acceso de <b>solo lectura</b>: Trackcover nunca envía, borra ni modifica un correo.",
                "Entre tus correos, solo los que tratan de un pedido, un envío o una entrega.",
                "Para iniciar sesión en Trackcover con Google o Microsoft: tu nombre, tu dirección y el identificador de tu cuenta, nunca el acceso a tus correos.")),
            ("Lo que Trackcover guarda", ul(
                "La información sacada de los correos de pedido: comercio, número de pedido, artículos, importe, fechas, número de seguimiento, transportista, etapas de entrega y el buzón del que procede cada correo.",
                "El <b>contenido de los correos no se guarda</b>.",
                "Las claves de acceso a tus buzones (tokens, contraseña IMAP), <b>cifradas</b>.",
                "Las cuentas de Google o Microsoft con las que inicias sesión en Trackcover y tus sesiones abiertas.")),
            ("Lo que Trackcover nunca hace", ul(
                "Los datos de tus buzones solo sirven para mostrarte tus compras y tus paquetes.",
                "No se venden ni se ceden a terceros, y no se usan para publicidad.",
                "Ninguna persona lee tus correos: el tratamiento es automático.",
                "Solo ves tus propios datos; un buzón compartido entre dos cuentas nunca abre los demás buzones de la otra cuenta.",
                "El uso y la transferencia a cualquier otra aplicación de la información recibida de las API de Google respetan la <a href=\"{GPOL}\">Política de datos de usuario de los servicios de API de Google</a>, incluidos los requisitos de uso limitado («Limited Use»).")),
            ("Cómo se financia Trackcover", p(
                "Trackcover es gratuito y hoy no tiene ninguna fuente de ingresos. Si eso cambia, te avisaremos antes, y nada de lo escrito arriba cambiará sin tu consentimiento.")),
            ("Tus opciones", ul(
                "<b>Retirar el acceso</b> a un buzón: desde tu proveedor, en cualquier momento — " + FOURNISSEURS + "; para un buzón IMAP, cambiando la contraseña que diste a Trackcover.",
                "<b>Borrar tus datos</b>: escribe a la dirección de abajo; se borran tu cuenta, tus buzones, tus pedidos y las claves de acceso. Estamos preparando un botón de borrado en la aplicación.",
                "Tienes los derechos de acceso, rectificación, supresión y oposición previstos por el RGPD, y puedes acudir a la autoridad francesa de protección de datos (<a href=\"https://www.cnil.fr\">CNIL</a>) o a la de tu país.")),
            ("Seguridad", ul(
                "Claves de acceso cifradas en reposo, nunca escritas en los registros.",
                "Inicio de sesión protegido (sesión revocable, cookie inaccesible para los scripts).",
                "Los menos datos posibles: solo lo necesario para mostrar tus compras.")),
            ("Edad mínima", p("Trackcover está reservado a personas de 15 años o más.")),
            ("Lista de espera (sitio trackcover.app)", ul(
                "Si te apuntas a la lista de espera, guardamos tu dirección de correo, el idioma de la página y la fecha de tu consentimiento. Si decides responder a las preguntas opcionales que aparecen justo después, también guardamos tus respuestas (servicios de correo donde recibes tus pedidos, tipo de teléfono, país, hábitos de compra en línea, cómo conociste Trackcover, interés en probar la beta). Solo sirven para preparar Trackcover y su beta.",
                "Solo sirve para avisarte de la apertura de la beta y del lanzamiento de Trackcover. Sin publicidad, sin reventa, sin cesión.",
                "Confirmas tu inscripción haciendo clic en el enlace del correo de confirmación (doble confirmación).",
                "Las inscripciones las gestiona por nuestra cuenta Brevo (Sendinblue SAS, Francia), que las aloja en la Unión Europea.",
                "Cada correo incluye un enlace para darte de baja. También puedes pedir que borremos tu dirección en contact@trackcover.app.",
                "Tu dirección se borra de la lista 3 años después de tu último contacto con nosotros (inscripción, confirmación, clic en un enlace de nuestros correos o mensaje tuyo; abrir un correo no cuenta), o antes si te das de baja. Después solo se conservan estadísticas anónimas (número de inscritos por idioma y por mes).")),
            ("Contacto", p(
                "Trackcover — Radouane El Harnafi, desarrollador independiente, Francia.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a><br>Consulta también las <a href=\"{CGU}\">condiciones de uso</a>.")),
        ],
    },
    "cgu": {
        "titre": "Condiciones de uso",
        "desc": "Las normas de uso de la aplicación Trackcover y del sitio trackcover.app.",
        "intro": "Estas condiciones se aplican a la aplicación Trackcover y al sitio trackcover.app. Al crear una cuenta en Trackcover, las aceptas. Completan la página de <a href=\"{CONF}\">Privacidad</a>, que explica lo que Trackcover lee, guarda y nunca hace.",
        "sections": [
            ("El servicio", p(
                "Trackcover te muestra en un solo lugar tus compras en línea y el seguimiento de tus paquetes, a partir de los correos de pedido y de envío de los buzones que conectas. Trackcover lo publica Radouane El Harnafi, desarrollador independiente, Francia (<a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>).")),
            ("Una beta por invitación", ul(
                "Trackcover está hoy en fase de pruebas (beta), abierta por invitación y gratuita.",
                "El servicio puede contener errores, cambiar, interrumpirse por mantenimiento o terminar. Te avisaremos con antelación de cualquier cierre definitivo, salvo urgencia de seguridad.",
                "Tus comentarios nos ayudan: puedes enviarlos a contact@trackcover.app.")),
            ("Tu cuenta", ul(
                "Trackcover está reservado a personas de 15 años o más.",
                "Inicias sesión con una cuenta de Google o Microsoft. Eres responsable del uso de tu cuenta y debes avisarnos si crees que otra persona la está usando.",
                "Solo conectas buzones que te pertenecen o que estás autorizado a usar.")),
            ("Lo que muestra Trackcover", ul(
                "Las compras, los paquetes y las etapas de entrega se reconstruyen automáticamente a partir de tus correos y de la información de los transportistas. Pueden estar incompletos o ser inexactos.",
                "Una entrega deducida, sin confirmación del transportista ni del comercio, se indica como tal.",
                "Trackcover no es parte de ninguna de tus compras y no sustituye al comercio ni al transportista: para una reclamación, una devolución o un reembolso, dirígete a ellos, dentro de sus plazos.")),
            ("Lo que no está permitido", ul(
                "Intentar acceder a los datos de otro usuario o a los sistemas de Trackcover sin autorización.",
                "Perturbar o sobrecargar el servicio, o extraer sus datos de forma automatizada.",
                "Usar Trackcover para una actividad ilegal o para leer los correos de una persona sin su consentimiento.")),
            ("Precio", p(
                "Trackcover es gratuito durante la beta. Si más adelante se ofrecen planes de pago, se presentarán con antelación, con su precio, y solo se te aplicarán con tu consentimiento.")),
            ("Tus datos, nuestros contenidos", ul(
                "Tus datos siguen siendo tuyos. Trackcover solo los usa para prestarte el servicio, como se describe en la página de <a href=\"{CONF}\">Privacidad</a>.",
                "El nombre Trackcover, el logotipo, el sitio y la aplicación pertenecen a su editor; puedes usarlos para tu uso personal del servicio.")),
            ("Responsabilidad", ul(
                "Trackcover se ofrece con cuidado, pero sin garantía de exactitud ni de disponibilidad permanente, en especial durante la beta.",
                "En la medida en que lo permita la ley, el editor no responde de los daños indirectos ni de las consecuencias de una información inexacta o que falte (por ejemplo, un plazo de reclamación vencido).",
                "Nada en estas condiciones limita los derechos que la ley te reconoce como consumidor.")),
            ("Dejar Trackcover", ul(
                "Puedes dejarlo en cualquier momento: retira el acceso a tus buzones y pide que se borren tus datos (ver <a href=\"{CONF}\">Privacidad</a>, «Tus opciones»).",
                "El editor puede suspender o cerrar una cuenta que no respete estas condiciones, tras avisarte, salvo urgencia.")),
            ("Si Trackcover cambia de manos", p(
                "En caso de venta, fusión o transferencia de la actividad de Trackcover, tu cuenta y tus datos pueden transferirse al nuevo titular, que deberá respetar la página de Privacidad. Te informaremos antes de la transferencia y podrás cerrar tu cuenta y hacer borrar tus datos antes de que se produzca.")),
            ("Cambios", p(
                "Estas condiciones pueden cambiar. Cualquier cambio importante se te anunciará con antelación, por correo o en la aplicación. Si no estás de acuerdo, puedes cerrar tu cuenta antes de que entre en vigor.")),
            ("Ley aplicable", p(
                "Estas condiciones se rigen por la ley francesa. En caso de desacuerdo, escríbenos primero a contact@trackcover.app y buscaremos una solución amistosa. Si resides en otro país de la Unión Europea, conservas la protección de las normas imperativas de tu país.")),
            ("Contacto", p(
                "Trackcover — Radouane El Harnafi, desarrollador independiente, Francia.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>")),
        ],
    },
}

# ---------------------------------------------------------------- português (Portugal, registo formal)
TEXTES["pt"] = {
    "ui": {"conf": "Privacidade", "cgu": "Termos de utilização", "accueil": "Início",
           "maj": "Última atualização: {date}", "langue": "Idioma"},
    "conf": {
        "titre": "Privacidade",
        "desc": "O que o Trackcover lê nos seus e-mails, o que guarda e o que nunca faz com eles.",
        "intro": "O Trackcover mostra-lhe, num só sítio, as suas compras online e o seguimento das suas encomendas. Para isso, o Trackcover lê os e-mails de encomenda e de envio das caixas de correio que escolher ligar. Esta página explica o que o Trackcover lê, o que guarda, o que nunca faz com isso e como parar tudo.",
        "sections": [
            ("O que o Trackcover lê", ul(
                "Apenas as caixas de correio que liga por si, depois do ecrã de autorização do seu fornecedor (Google, Microsoft, Yahoo / AOL) ou com a palavra-passe que indica para uma caixa IMAP.",
                "Um acesso <b>só de leitura</b>: o Trackcover nunca envia, apaga ou altera um e-mail.",
                "Entre os seus e-mails, apenas os que dizem respeito a uma encomenda, um envio ou uma entrega.",
                "Para entrar no Trackcover com Google ou Microsoft: o seu nome, o seu endereço e o identificador da sua conta, nunca o acesso aos seus e-mails.")),
            ("O que o Trackcover guarda", ul(
                "As informações retiradas dos e-mails de encomenda: loja, número de encomenda, artigos, montante, datas, número de seguimento, transportadora, etapas de entrega e a caixa de onde vem cada e-mail.",
                "O <b>conteúdo dos e-mails não é guardado</b>.",
                "As chaves de acesso às suas caixas (tokens, palavra-passe IMAP), <b>cifradas</b>.",
                "As contas Google ou Microsoft com que entra no Trackcover e as suas sessões abertas.")),
            ("O que o Trackcover nunca faz", ul(
                "Os dados das suas caixas servem apenas para lhe mostrar as suas compras e encomendas.",
                "Não são vendidos nem transmitidos a terceiros, e não servem para publicidade.",
                "Nenhuma pessoa lê os seus e-mails: o tratamento é automático.",
                "Só vê os seus próprios dados; uma caixa partilhada entre duas contas nunca abre as outras caixas da outra conta.",
                "A utilização e a transferência para qualquer outra aplicação das informações recebidas das API Google respeitam a <a href=\"{GPOL}\">Política de dados do utilizador dos serviços de API Google</a>, incluindo os requisitos de utilização limitada («Limited Use»).")),
            ("Como o Trackcover é financiado", p(
                "O Trackcover é gratuito e hoje não tem nenhuma fonte de receita. Se isso mudar, será informado antes, e nada do que está escrito acima mudará sem o seu acordo.")),
            ("As suas escolhas", ul(
                "<b>Retirar o acesso</b> a uma caixa: a partir do seu fornecedor, a qualquer momento — " + FOURNISSEURS + "; para uma caixa IMAP, mudando a palavra-passe indicada ao Trackcover.",
                "<b>Apagar os seus dados</b>: escreva para o endereço abaixo; a sua conta, as suas caixas, as suas encomendas e as chaves de acesso são apagadas. Está em preparação um botão para apagar na aplicação.",
                "Tem os direitos de acesso, retificação, apagamento e oposição previstos no RGPD, e pode recorrer à autoridade francesa de proteção de dados (<a href=\"https://www.cnil.fr\">CNIL</a>) ou à do seu país.")),
            ("Segurança", ul(
                "Chaves de acesso cifradas em repouso, nunca escritas nos registos.",
                "Entrada protegida (sessão revogável, cookie inacessível aos scripts).",
                "O mínimo de dados possível: apenas o necessário para mostrar as suas compras.")),
            ("Idade mínima", p("O Trackcover destina-se a pessoas com 15 anos ou mais.")),
            ("Lista de espera (site trackcover.app)", ul(
                "Se se inscrever na lista de espera, guardamos o seu endereço de e-mail, o idioma da página e a data do seu consentimento. Se decidir responder às perguntas opcionais apresentadas logo a seguir, guardamos também as suas respostas (serviços de e-mail onde recebe as suas encomendas, tipo de telemóvel, país, hábitos de compra online, como conheceu o Trackcover, interesse em testar a beta). Servem apenas para preparar o Trackcover e a sua beta.",
                "Serve apenas para o avisar da abertura da beta e do lançamento do Trackcover. Sem publicidade, sem revenda, sem partilha.",
                "Confirma a inscrição clicando no link do e-mail de confirmação (dupla confirmação).",
                "As inscrições são geridas por nossa conta pela Brevo (Sendinblue SAS, França), que as aloja na União Europeia.",
                "Cada e-mail contém um link para cancelar a inscrição. Também pode pedir a eliminação do seu endereço em contact@trackcover.app.",
                "O seu endereço é eliminado da lista 3 anos depois do seu último contacto connosco (inscrição, confirmação, clique num link dos nossos e-mails ou mensagem sua; abrir um e-mail não conta), ou antes, se cancelar a inscrição. Depois, só se guardam estatísticas anónimas (número de inscritos por idioma e por mês).")),
            ("Contacto", p(
                "Trackcover — Radouane El Harnafi, programador independente, França.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a><br>Veja também os <a href=\"{CGU}\">termos de utilização</a>.")),
        ],
    },
    "cgu": {
        "titre": "Termos de utilização",
        "desc": "As regras de utilização da aplicação Trackcover e do site trackcover.app.",
        "intro": "Estes termos aplicam-se à aplicação Trackcover e ao site trackcover.app. Ao criar uma conta Trackcover, aceita-os. Completam a página de <a href=\"{CONF}\">Privacidade</a>, que explica o que o Trackcover lê, guarda e nunca faz.",
        "sections": [
            ("O serviço", p(
                "O Trackcover mostra-lhe num só sítio as suas compras online e o seguimento das suas encomendas, a partir dos e-mails de encomenda e de envio das caixas que liga. O Trackcover é publicado por Radouane El Harnafi, programador independente, França (<a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>).")),
            ("Uma beta por convite", ul(
                "O Trackcover está hoje em fase de testes (beta), aberta por convite e gratuita.",
                "O serviço pode conter erros, mudar, ser interrompido para manutenção ou terminar. Avisaremos com antecedência de qualquer encerramento definitivo, salvo urgência de segurança.",
                "Os seus comentários ajudam-nos: pode enviá-los para contact@trackcover.app.")),
            ("A sua conta", ul(
                "O Trackcover destina-se a pessoas com 15 anos ou mais.",
                "Entra com uma conta Google ou Microsoft. É responsável pela utilização da sua conta e deve avisar-nos se achar que outra pessoa a está a usar.",
                "Só liga caixas de correio que lhe pertencem ou que está autorizado a usar.")),
            ("O que o Trackcover mostra", ul(
                "As compras, as encomendas e as etapas de entrega são reconstituídas automaticamente a partir dos seus e-mails e das informações das transportadoras. Podem estar incompletas ou ser inexatas.",
                "Uma entrega deduzida, sem confirmação da transportadora ou da loja, é indicada como tal.",
                "O Trackcover não é parte em nenhuma das suas compras e não substitui a loja nem a transportadora: para uma reclamação, uma devolução ou um reembolso, contacte-as, dentro dos prazos delas.")),
            ("O que não é permitido", ul(
                "Tentar aceder aos dados de outro utilizador ou aos sistemas do Trackcover sem autorização.",
                "Perturbar ou sobrecarregar o serviço, ou extrair os seus dados de forma automatizada.",
                "Usar o Trackcover para uma atividade ilegal ou para ler os e-mails de alguém sem o seu acordo.")),
            ("Preço", p(
                "O Trackcover é gratuito durante a beta. Se mais tarde forem propostos planos pagos, serão apresentados com antecedência, com o respetivo preço, e só se aplicarão a si com o seu acordo.")),
            ("Os seus dados, os nossos conteúdos", ul(
                "Os seus dados continuam a ser seus. O Trackcover usa-os apenas para lhe prestar o serviço, como descrito na página de <a href=\"{CONF}\">Privacidade</a>.",
                "O nome Trackcover, o logótipo, o site e a aplicação pertencem ao seu editor; pode usá-los para a sua utilização pessoal do serviço.")),
            ("Responsabilidade", ul(
                "O Trackcover é fornecido com cuidado, mas sem garantia de exatidão nem de disponibilidade permanente, em especial durante a beta.",
                "Nos limites permitidos por lei, o editor não é responsável por danos indiretos, nem pelas consequências de uma informação inexata ou em falta (por exemplo, um prazo de reclamação ultrapassado).",
                "Nada nestes termos limita os direitos que a lei lhe confere como consumidor.")),
            ("Deixar o Trackcover", ul(
                "Pode parar a qualquer momento: retire o acesso às suas caixas e peça que os seus dados sejam apagados (ver <a href=\"{CONF}\">Privacidade</a>, «As suas escolhas»).",
                "O editor pode suspender ou encerrar uma conta que não respeite estes termos, depois de o avisar, salvo urgência.")),
            ("Se o Trackcover mudar de mãos", p(
                "Em caso de cessão, fusão ou transferência da atividade Trackcover, a sua conta e os seus dados podem ser transferidos para o novo titular, que terá de respeitar a página de Privacidade. Será informado antes da transferência e poderá encerrar a sua conta e mandar apagar os seus dados antes de ela acontecer.")),
            ("Alterações", p(
                "Estes termos podem mudar. Qualquer alteração importante ser-lhe-á anunciada com antecedência, por e-mail ou na aplicação. Se não concordar, pode encerrar a sua conta antes de ela entrar em vigor.")),
            ("Lei aplicável", p(
                "Estes termos regem-se pela lei francesa. Em caso de desacordo, escreva-nos primeiro para contact@trackcover.app e procuraremos uma solução amigável. Se residir noutro país da União Europeia, mantém a proteção das normas imperativas do seu país.")),
            ("Contacto", p(
                "Trackcover — Radouane El Harnafi, programador independente, França.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>")),
        ],
    },
}

# ---------------------------------------------------------------- deutsch (du, wie die Startseite)
TEXTES["de"] = {
    "ui": {"conf": "Datenschutz", "cgu": "Nutzungsbedingungen", "accueil": "Startseite",
           "maj": "Zuletzt aktualisiert: {date}", "langue": "Sprache"},
    "conf": {
        "titre": "Datenschutz",
        "desc": "Was Trackcover in deinen E-Mails liest, was es speichert und was es nie damit macht.",
        "intro": "Trackcover zeigt dir an einem Ort deine Online-Bestellungen und die Sendungsverfolgung deiner Pakete. Dafür liest Trackcover die Bestell- und Versand-E-Mails der Postfächer, die du verbindest. Diese Seite erklärt, was Trackcover liest, was es speichert, was es nie damit macht und wie du alles beendest.",
        "sections": [
            ("Was Trackcover liest", ul(
                "Nur die Postfächer, die du selbst verbindest, über den Zustimmungsbildschirm deines Anbieters (Google, Microsoft, Yahoo / AOL) oder mit dem Passwort, das du für ein IMAP-Postfach angibst.",
                "Ein Zugriff <b>nur zum Lesen</b>: Trackcover sendet, löscht oder ändert nie eine E-Mail.",
                "Von deinen E-Mails nur die, die eine Bestellung, einen Versand oder eine Zustellung betreffen.",
                "Zur Anmeldung bei Trackcover mit Google oder Microsoft: dein Name, deine Adresse und die Kennung deines Kontos, nie der Zugriff auf deine E-Mails.")),
            ("Was Trackcover speichert", ul(
                "Die aus Bestell-E-Mails gewonnenen Angaben: Händler, Bestellnummer, Artikel, Betrag, Daten, Sendungsnummer, Paketdienst, Zustellschritte und das Postfach, aus dem jede E-Mail stammt.",
                "Der <b>Inhalt der E-Mails wird nicht gespeichert</b>.",
                "Die Zugangsschlüssel zu deinen Postfächern (Tokens, IMAP-Passwort), <b>verschlüsselt</b>.",
                "Die Google- oder Microsoft-Konten, mit denen du dich bei Trackcover anmeldest, und deine offenen Sitzungen.")),
            ("Was Trackcover nie macht", ul(
                "Die Daten aus deinen Postfächern dienen nur dazu, dir deine Bestellungen und Pakete anzuzeigen.",
                "Sie werden weder verkauft noch an Dritte weitergegeben und nicht für Werbung genutzt.",
                "Kein Mensch liest deine E-Mails: Die Verarbeitung ist automatisch.",
                "Du siehst nur deine eigenen Daten; ein Postfach, das zwei Konten teilen, öffnet nie die anderen Postfächer des anderen Kontos.",
                "Die Nutzung und Übertragung von Informationen, die über Google-APIs empfangen werden, an andere Apps entspricht der <a href=\"{GPOL}\">Richtlinie zu Nutzerdaten für Google API-Dienste</a>, einschließlich der Anforderungen zur eingeschränkten Nutzung („Limited Use“).")),
            ("Wie Trackcover finanziert wird", p(
                "Trackcover ist kostenlos und hat heute keine Einnahmen. Wenn sich das ändert, erfährst du es vorher, und nichts von dem, was oben steht, ändert sich ohne deine Zustimmung.")),
            ("Deine Möglichkeiten", ul(
                "<b>Zugriff entziehen</b>: jederzeit bei deinem Anbieter — " + FOURNISSEURS + "; bei einem IMAP-Postfach, indem du das Passwort änderst, das du Trackcover gegeben hast.",
                "<b>Deine Daten löschen</b>: Schreib an die Adresse unten; dein Konto, deine Postfächer, deine Bestellungen und die Zugangsschlüssel werden gelöscht. Ein Löschknopf in der App ist in Vorbereitung.",
                "Du hast die Rechte auf Auskunft, Berichtigung, Löschung und Widerspruch nach der DSGVO und kannst dich an die französische Datenschutzbehörde (<a href=\"https://www.cnil.fr\">CNIL</a>) oder die Behörde deines Landes wenden.")),
            ("Sicherheit", ul(
                "Zugangsschlüssel im Ruhezustand verschlüsselt, nie in Protokolle geschrieben.",
                "Geschützte Anmeldung (widerrufbare Sitzung, Cookie für Skripte nicht lesbar).",
                "So wenig Daten wie möglich: nur, was nötig ist, um deine Bestellungen anzuzeigen.")),
            ("Mindestalter", p("Trackcover ist für Personen ab 15 Jahren.")),
            ("Warteliste (Website trackcover.app)", ul(
                "Wenn du dich für die Warteliste einträgst, speichern wir deine E-Mail-Adresse, die Sprache der Seite und das Datum deiner Einwilligung. Wenn du die freiwilligen Fragen beantwortest, die direkt danach erscheinen, speichern wir auch deine Antworten (E-Mail-Dienste, bei denen du deine Bestellungen erhältst, Art des Handys, Land, Online-Einkaufsgewohnheiten, wie du von Trackcover erfahren hast, Interesse an der Beta). Sie dienen nur dazu, Trackcover und die Beta vorzubereiten.",
                "Sie dient nur dazu, dich über den Start der Beta und von Trackcover zu informieren. Keine Werbung, kein Weiterverkauf, keine Weitergabe.",
                "Du bestätigst deine Anmeldung mit dem Link in der Bestätigungs-E-Mail (Double-Opt-in).",
                "Die Anmeldungen verwaltet in unserem Auftrag Brevo (Sendinblue SAS, Frankreich), das sie in der Europäischen Union speichert.",
                "Jede E-Mail enthält einen Abmeldelink. Du kannst die Löschung deiner Adresse auch unter contact@trackcover.app verlangen.",
                "Deine Adresse wird 3 Jahre nach deinem letzten Kontakt mit uns von der Liste gelöscht (Anmeldung, Bestätigung, Klick auf einen Link in unseren E-Mails oder eine Nachricht von dir; das bloße Öffnen einer E-Mail zählt nicht), oder früher, wenn du dich abmeldest. Danach bleiben nur anonyme Statistiken (Anzahl der Anmeldungen pro Sprache und Monat).")),
            ("Kontakt", p(
                "Trackcover — Radouane El Harnafi, unabhängiger Entwickler, Frankreich.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a><br>Siehe auch die <a href=\"{CGU}\">Nutzungsbedingungen</a>.")),
        ],
    },
    "cgu": {
        "titre": "Nutzungsbedingungen",
        "desc": "Die Regeln für die Nutzung der App Trackcover und der Website trackcover.app.",
        "intro": "Diese Bedingungen gelten für die App Trackcover und die Website trackcover.app. Mit dem Anlegen eines Trackcover-Kontos akzeptierst du sie. Sie ergänzen die Seite <a href=\"{CONF}\">Datenschutz</a>, die erklärt, was Trackcover liest, speichert und nie macht.",
        "sections": [
            ("Der Dienst", p(
                "Trackcover zeigt dir an einem Ort deine Online-Bestellungen und die Sendungsverfolgung deiner Pakete, auf Grundlage der Bestell- und Versand-E-Mails der Postfächer, die du verbindest. Trackcover wird herausgegeben von Radouane El Harnafi, unabhängiger Entwickler, Frankreich (<a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>).")),
            ("Eine Beta auf Einladung", ul(
                "Trackcover ist derzeit in einer Testphase (Beta), auf Einladung und kostenlos.",
                "Der Dienst kann Fehler enthalten, sich ändern, für Wartung unterbrochen werden oder eingestellt werden. Wir informieren dich vorab über eine endgültige Einstellung, außer bei einem Sicherheitsnotfall.",
                "Dein Feedback hilft uns: Du kannst es an contact@trackcover.app schicken.")),
            ("Dein Konto", ul(
                "Trackcover ist für Personen ab 15 Jahren.",
                "Du meldest dich mit einem Google- oder Microsoft-Konto an. Du bist für die Nutzung deines Kontos verantwortlich und sagst uns Bescheid, wenn du glaubst, dass jemand anderes es nutzt.",
                "Du verbindest nur Postfächer, die dir gehören oder die du nutzen darfst.")),
            ("Was Trackcover anzeigt", ul(
                "Bestellungen, Pakete und Zustellschritte werden automatisch aus deinen E-Mails und den Angaben der Paketdienste zusammengesetzt. Sie können unvollständig oder ungenau sein.",
                "Eine erschlossene Zustellung ohne Bestätigung durch den Paketdienst oder den Händler wird als solche gekennzeichnet.",
                "Trackcover ist an keinem deiner Käufe beteiligt und ersetzt weder den Händler noch den Paketdienst: Für eine Reklamation, Rücksendung oder Erstattung wende dich an sie, innerhalb ihrer Fristen.")),
            ("Was nicht erlaubt ist", ul(
                "Ohne Erlaubnis zu versuchen, auf die Daten anderer Nutzer oder die Systeme von Trackcover zuzugreifen.",
                "Den Dienst zu stören, zu überlasten oder seine Daten automatisiert auszulesen.",
                "Trackcover für illegale Zwecke zu nutzen oder um die E-Mails einer Person ohne ihr Einverständnis zu lesen.")),
            ("Preis", p(
                "Trackcover ist während der Beta kostenlos. Falls später kostenpflichtige Angebote kommen, werden sie vorab mit ihrem Preis vorgestellt und gelten für dich nur mit deiner Zustimmung.")),
            ("Deine Daten, unsere Inhalte", ul(
                "Deine Daten bleiben deine. Trackcover nutzt sie nur, um dir den Dienst zu erbringen, wie auf der Seite <a href=\"{CONF}\">Datenschutz</a> beschrieben.",
                "Der Name Trackcover, das Logo, die Website und die App gehören ihrem Herausgeber; du darfst sie für deine persönliche Nutzung des Dienstes verwenden.")),
            ("Haftung", ul(
                "Trackcover wird sorgfältig bereitgestellt, aber ohne Gewähr für Richtigkeit oder ständige Verfügbarkeit, besonders während der Beta.",
                "Soweit gesetzlich zulässig, haftet der Herausgeber nicht für indirekte Schäden und nicht für die Folgen ungenauer oder fehlender Angaben (zum Beispiel eine verpasste Reklamationsfrist).",
                "Nichts in diesen Bedingungen schränkt die Rechte ein, die dir das Gesetz als Verbraucher gibt.")),
            ("Trackcover beenden", ul(
                "Du kannst jederzeit aufhören: Entzieh den Zugriff auf deine Postfächer und verlange die Löschung deiner Daten (siehe <a href=\"{CONF}\">Datenschutz</a>, „Deine Möglichkeiten“).",
                "Der Herausgeber kann ein Konto, das gegen diese Bedingungen verstößt, nach vorheriger Warnung sperren oder schließen, außer im Notfall.")),
            ("Wenn Trackcover den Besitzer wechselt", p(
                "Bei Verkauf, Fusion oder Übertragung des Geschäfts von Trackcover können dein Konto und deine Daten an den neuen Inhaber übergehen, der die Seite Datenschutz einhalten muss. Du wirst vor der Übertragung informiert und kannst vorher dein Konto schließen und deine Daten löschen lassen.")),
            ("Änderungen", p(
                "Diese Bedingungen können sich ändern. Jede wichtige Änderung wird dir vorab per E-Mail oder in der App angekündigt. Wenn du nicht einverstanden bist, kannst du dein Konto schließen, bevor sie wirksam wird.")),
            ("Anwendbares Recht", p(
                "Für diese Bedingungen gilt französisches Recht. Bei Unstimmigkeiten schreib uns bitte zuerst an contact@trackcover.app, wir suchen eine gütliche Lösung. Wenn du in einem anderen Land der Europäischen Union wohnst, behältst du den Schutz der zwingenden Vorschriften deines Landes.")),
            ("Kontakt", p(
                "Trackcover — Radouane El Harnafi, unabhängiger Entwickler, Frankreich.<br><a href=\"mailto:contact@trackcover.app\">contact@trackcover.app</a>")),
        ],
    },
}
