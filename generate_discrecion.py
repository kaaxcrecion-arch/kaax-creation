#!/usr/bin/env python3
"""
Génère la page Espacios de Discreción en 7 langues
et met à jour la carte 04 sur toutes les homepages.
"""
import os, re

# ── Translations ────────────────────────────────────────────────────────────
langs = {
    'es': {
        'html_lang': 'es',
        'title': "Espacios de Discreción Integrados | Ka'ax Creación Riviera Maya",
        'meta_desc': "Compartimentos ocultos e invisibles integrados en cocinas y closets a medida. Ka'ax Creación — carpintería de lujo en Playa del Carmen.",
        'og_locale': 'es_MX',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/',
        'hreflang_self': 'es',
        'nav_logo_sub': 'Cocinas &amp; Closets · Riviera Maya',
        'nav': [
            ('Cocinas', '/cocinas-a-medida/'),
            ('Vestidores', '/closets-y-vestidores/'),
            ('Realizaciones', '/realizaciones/'),
            ('Zonas', '/zona/'),
            ('Nuestro ADN', '/nosotros/'),
            ('Blog', '/blog/'),
        ],
        'nav_cta_text': 'Presupuesto gratuito',
        'nav_cta_wa': 'Hola%20Ka%27ax%20Creaci%C3%B3n%2C%20me%20gustar%C3%ADa%20un%20presupuesto%20gratuito.',
        'mobile_cta': '💬 Presupuesto gratuito',
        'ticker': ['🔐 Espacios de discreción','🪵 Cocinas a medida','🪞 Vestidores de lujo','🔐 Compartimentos ocultos','🪵 Muebles a medida','✨ Acabados europeos','🔐 Cajones secretos integrados','🪞 Armarios a medida'],
        'hero_eyebrow': "Exclusividad Ka'ax Creación",
        'hero_h1': "Espacios de<br><em>Discreción Integrados</em>",
        'hero_sub': "Compartimentos ocultos diseñados e integrados de forma invisible en la carpintería de alta gama. Para lo que más valoras.",
        'hero_cta': 'Solicitar presupuesto →',
        'intro_eyebrow': "Nuestra firma exclusiva",
        'intro_h2': "Un secreto que solo<br><em>usted conoce</em>",
        'intro_body': "En Ka'ax Creación, cada mueble puede esconder un espacio seguro — invisible desde el exterior, accesible solo para usted. Integrado a la perfección en cocinas, closets, armarios o muebles de habitación, nuestros compartimentos de discreción protegen sus relojes de colección, joyas de familia, documentos y efectivo.",
        'gallery_cap': ['Mecanismo de apertura discreta', 'Interior del compartimento oculto', 'Acceso invisible desde fuera'],
        'feat_eyebrow': '¿Por qué elegirlo?',
        'feat_h2': "Invisible.<br><em>Seguro. Elegante.</em>",
        'feat_lead': "Ninguna caja fuerte visible, ninguna señal exterior. Solo carpintería perfecta que guarda su secreto.",
        'feats': [
            ('Invisible a simple vista', 'Mecanismo magnético o por presión — ningún indicio visible desde el exterior. Perfección visual total.'),
            ('Integrable en cualquier mueble', 'Cocina, vestidor, closet, recámara, oficina — integrable en cualquier proyecto a medida.'),
            ('Acabados de alta joyería', 'Interior forrado en tela, madera o terciopelo según sus preferencias. El interior también es un placer.'),
            ('Confidencialidad total', 'Solo usted conoce la ubicación. Nuestros artesanos siguen un protocolo estricto de discreción.'),
        ],
        'how_eyebrow': 'El proceso',
        'how_h2': '¿Cómo funciona?',
        'steps': [
            ('Consulta privada', 'Discutimos su proyecto en confidencialidad total — ubicación, dimensiones, contenido previsto.'),
            ('Diseño integrado', 'El compartimento se diseña a la vez que el mueble — invisible desde el plano, perfecto en la realidad.'),
            ('Fabricación artesanal', 'Nuestros artesanos fabrican e instalan con mecanismos premium. Ninguna traza visible.'),
            ('Solo usted lo sabe', 'Le entregamos las instrucciones de uso en privado. El secreto queda entre nosotros.'),
        ],
        'cta_eyebrow': 'Proyecto privado',
        'cta_h2': "¿Tiene algo que<br><em>proteger en privado?</em>",
        'cta_body': 'Hablemos de su proyecto en la más estricta confidencialidad. Presupuesto gratuito, sin compromiso.',
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Carpintería europea de lujo a medida, fabricada en Playa del Carmen. Formado por los Compagnons du Tour de France — Major de promoción 2023.",
        'footer_maya': "Ka'ax — «bosque · madera» en maya",
        'footer_services_title': 'Servicios',
        'footer_services': [
            ('Cocinas a medida', '/cocinas-a-medida/'),
            ('Vestidores &amp; Armarios', '/closets-y-vestidores/'),
            ('Espacios de discreción', '/espacios-de-discrecion/'),
            ('Realizaciones', '/realizaciones/'),
        ],
        'footer_contact_title': 'Contacto',
        'footer_copy': '© 2026 Ka\'ax Creación · Playa del Carmen, México',
        'footer_tagline': 'Carpintería europea artesanal a medida',
        'breadcrumb_home': 'Inicio',
        'breadcrumb_page': 'Espacios de Discreción',
        'lang_active_text': 'Español',
        'wa_text': '5219841361214',
        'wa_msg': 'Hola%20Ka%27ax%20Creaci%C3%B3n%2C%20me%20gustar%C3%ADa%20informaci%C3%B3n%20sobre%20espacios%20de%20discreci%C3%B3n.',
    },
    'fr': {
        'html_lang': 'fr',
        'title': "Espaces de Discrétion Intégrés | Ka'ax Creación Riviera Maya",
        'meta_desc': "Compartiments cachés et invisibles intégrés dans les cuisines et dressings sur mesure. Ka'ax Creación — menuiserie de luxe à Playa del Carmen.",
        'og_locale': 'fr_FR',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/fr/',
        'hreflang_self': 'fr',
        'nav_logo_sub': 'Cuisines &amp; Dressings · Riviera Maya',
        'nav': [
            ('Cuisines', '/cocinas-a-medida/fr/'),
            ('Dressings', '/closets-y-vestidores/fr/'),
            ('Réalisations', '/realizaciones/fr/'),
            ('Zones', '/zona/fr/'),
            ('Notre ADN', '/nosotros/fr/'),
            ('Blog', '/fr/blog/'),
        ],
        'nav_cta_text': 'Devis gratuit',
        'nav_cta_wa': 'Bonjour%20Ka%27ax%20Cr%C3%A9ation%2C%20je%20souhaite%20un%20devis%20gratuit.',
        'mobile_cta': '💬 Devis gratuit',
        'ticker': ['🔐 Espaces de discrétion','🪵 Cuisines sur mesure','🪞 Dressings de luxe','🔐 Compartiments cachés','🪵 Meubles sur mesure','✨ Finitions européennes','🔐 Tiroirs secrets intégrés','🪞 Armoires encastrées'],
        'hero_eyebrow': "Exclusivité Ka'ax Creación",
        'hero_h1': "Espaces de<br><em>Discrétion Intégrés</em>",
        'hero_sub': "Compartiments cachés conçus et intégrés de manière invisible dans la menuiserie haut de gamme. Pour ce que vous avez de plus précieux.",
        'hero_cta': 'Demander un devis →',
        'intro_eyebrow': "Notre signature exclusive",
        'intro_h2': "Un secret que seul<br><em>vous connaissez</em>",
        'intro_body': "Chez Ka'ax Creación, chaque meuble peut dissimuler un espace sécurisé — invisible de l'extérieur, accessible uniquement par vous. Intégré à la perfection dans les cuisines, dressings, armoires ou meubles de chambre, nos compartiments de discrétion protègent vos montres de collection, bijoux de famille, documents et liquidités.",
        'gallery_cap': ["Mécanisme d'ouverture discret", 'Intérieur du compartiment caché', 'Accès invisible de l\'extérieur'],
        'feat_eyebrow': 'Pourquoi le choisir ?',
        'feat_h2': "Invisible.<br><em>Sécurisé. Élégant.</em>",
        'feat_lead': "Aucun coffre-fort apparent, aucun signe extérieur. Juste une menuiserie parfaite qui garde votre secret.",
        'feats': [
            ('Invisible à l\'œil nu', 'Mécanisme magnétique ou par pression — aucun indice visible depuis l\'extérieur. Perfection visuelle totale.'),
            ('Intégrable dans tout meuble', 'Cuisine, dressing, chambre, bureau — intégrable dans tout projet sur mesure.'),
            ('Finitions haute joaillerie', 'Intérieur habillé de tissu, bois ou velours selon vos préférences. L\'intérieur aussi est un plaisir.'),
            ('Confidentialité totale', 'Vous seul connaissez l\'emplacement. Nos artisans suivent un protocole strict de discrétion.'),
        ],
        'how_eyebrow': 'Le processus',
        'how_h2': 'Comment ça marche ?',
        'steps': [
            ('Consultation privée', 'Nous discutons de votre projet en toute confidentialité — emplacement, dimensions, contenu prévu.'),
            ('Design intégré', 'Le compartiment est conçu en même temps que le meuble — invisible au plan, parfait dans la réalité.'),
            ('Fabrication artisanale', 'Nos artisans fabriquent et installent avec des mécanismes premium. Aucune trace visible.'),
            ('Vous seul le savez', 'Nous vous remettons les instructions d\'utilisation en privé. Le secret reste entre nous.'),
        ],
        'cta_eyebrow': 'Projet privé',
        'cta_h2': "Avez-vous quelque chose<br><em>à protéger en privé ?</em>",
        'cta_body': 'Parlons de votre projet dans la plus stricte confidentialité. Devis gratuit, sans engagement.',
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Menuiserie européenne de luxe sur mesure, fabriquée à Playa del Carmen. Formé par les Compagnons du Tour de France — Major de promotion 2023.",
        'footer_maya': "Ka'ax — «forêt · bois» en maya",
        'footer_services_title': 'Services',
        'footer_services': [
            ('Cuisines sur mesure', '/cocinas-a-medida/fr/'),
            ('Dressings &amp; Armoires', '/closets-y-vestidores/fr/'),
            ('Espaces de discrétion', '/espacios-de-discrecion/fr/'),
            ('Réalisations', '/realizaciones/fr/'),
        ],
        'footer_contact_title': 'Contact',
        'footer_copy': "© 2026 Ka'ax Creación · Playa del Carmen, Mexique",
        'footer_tagline': 'Menuiserie européenne artisanale sur mesure',
        'breadcrumb_home': 'Accueil',
        'breadcrumb_page': 'Espaces de Discrétion',
        'lang_active_text': 'Français',
        'wa_text': '5219841361214',
        'wa_msg': 'Bonjour%20Ka%27ax%20Cr%C3%A9ation%2C%20je%20souhaite%20des%20informations%20sur%20les%20espaces%20de%20discr%C3%A9tion.',
    },
    'en': {
        'html_lang': 'en',
        'title': "Integrated Hidden Compartments | Ka'ax Creación Riviera Maya",
        'meta_desc': "Invisible hidden compartments integrated in custom kitchens and closets. Ka'ax Creación — luxury carpentry in Playa del Carmen, Mexico.",
        'og_locale': 'en_US',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/en/',
        'hreflang_self': 'en',
        'nav_logo_sub': 'Kitchens &amp; Closets · Riviera Maya',
        'nav': [
            ('Kitchens', '/cocinas-a-medida/en/'),
            ('Closets', '/closets-y-vestidores/en/'),
            ('Portfolio', '/realizaciones/en/'),
            ('Areas', '/zona/en/'),
            ('Our DNA', '/nosotros/en/'),
            ('Blog', '/en/blog/'),
        ],
        'nav_cta_text': 'Free quote',
        'nav_cta_wa': 'Hello%20Ka%27ax%20Creaci%C3%B3n%2C%20I%27d%20like%20a%20free%20quote.',
        'mobile_cta': '💬 Free quote',
        'ticker': ['🔐 Hidden compartments','🪵 Custom kitchens','🪞 Luxury closets','🔐 Secret spaces','🪵 Custom furniture','✨ European finishes','🔐 Integrated secret drawers','🪞 Built-in wardrobes'],
        'hero_eyebrow': "Ka'ax Creación exclusive",
        'hero_h1': "Integrated<br><em>Hidden Compartments</em>",
        'hero_sub': "Secret compartments designed and invisibly integrated into luxury custom carpentry. For what you value most.",
        'hero_cta': 'Request a quote →',
        'intro_eyebrow': "Our exclusive signature",
        'intro_h2': "A secret that only<br><em>you know</em>",
        'intro_body': "At Ka'ax Creación, every piece of furniture can hide a secure space — invisible from the outside, accessible only to you. Perfectly integrated into kitchens, closets, wardrobes or bedroom furniture, our discretion compartments protect your watch collection, family jewels, important documents and cash.",
        'gallery_cap': ['Discreet opening mechanism', 'Inside the hidden compartment', 'Invisible access from outside'],
        'feat_eyebrow': 'Why choose it?',
        'feat_h2': "Invisible.<br><em>Secure. Elegant.</em>",
        'feat_lead': "No visible safe, no external sign. Just perfect carpentry that keeps your secret.",
        'feats': [
            ('Invisible to the eye', 'Magnetic or push-to-open mechanism — no visible clue from the outside. Total visual perfection.'),
            ('Fits any piece of furniture', 'Kitchen, closet, bedroom, office — integrable into any custom project.'),
            ('High-jewellery finishes', 'Interior lined with fabric, wood or velvet to your taste. The inside is a pleasure too.'),
            ('Total confidentiality', 'Only you know the location. Our craftsmen follow a strict discretion protocol.'),
        ],
        'how_eyebrow': 'The process',
        'how_h2': 'How does it work?',
        'steps': [
            ('Private consultation', 'We discuss your project in total confidentiality — location, dimensions, intended contents.'),
            ('Integrated design', 'The compartment is designed alongside the furniture — invisible on the plan, perfect in reality.'),
            ('Artisan crafting', 'Our craftsmen build and install with premium mechanisms. No visible trace.'),
            ('Only you know', 'We hand over the instructions privately. The secret stays between us.'),
        ],
        'cta_eyebrow': 'Private project',
        'cta_h2': "Do you have something<br><em>to protect privately?</em>",
        'cta_body': "Let's talk about your project in the strictest confidence. Free quote, no commitment.",
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Luxury European custom carpentry, crafted in Playa del Carmen. Trained by the Compagnons du Tour de France — Top of class 2023.",
        'footer_maya': "Ka'ax — «forest · wood» in Maya",
        'footer_services_title': 'Services',
        'footer_services': [
            ('Custom kitchens', '/cocinas-a-medida/en/'),
            ('Closets &amp; Wardrobes', '/closets-y-vestidores/en/'),
            ('Hidden compartments', '/espacios-de-discrecion/en/'),
            ('Portfolio', '/realizaciones/en/'),
        ],
        'footer_contact_title': 'Contact',
        'footer_copy': "© 2026 Ka'ax Creación · Playa del Carmen, Mexico",
        'footer_tagline': 'Artisan European custom carpentry',
        'breadcrumb_home': 'Home',
        'breadcrumb_page': 'Hidden Compartments',
        'lang_active_text': 'English',
        'wa_text': '5219841361214',
        'wa_msg': 'Hello%20Ka%27ax%20Creaci%C3%B3n%2C%20I%27d%20like%20information%20about%20hidden%20compartments.',
    },
    'de': {
        'html_lang': 'de',
        'title': "Geheime Verstecke in Möbeln | Ka'ax Creación Riviera Maya",
        'meta_desc': "Unsichtbare, integrierte Geheimfächer in maßgefertigten Küchen und Kleiderschränken. Ka'ax Creación — Luxus-Tischlerei in Playa del Carmen.",
        'og_locale': 'de_DE',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/de/',
        'hreflang_self': 'de',
        'nav_logo_sub': 'Küchen &amp; Kleiderschränke · Riviera Maya',
        'nav': [
            ('Küchen', '/cocinas-a-medida/de/'),
            ('Kleiderschränke', '/closets-y-vestidores/de/'),
            ('Referenzen', '/realizaciones/de/'),
            ('Gebiete', '/zona/de/'),
            ('Über uns', '/nosotros/de/'),
            ('Blog', '/de/blog/'),
        ],
        'nav_cta_text': 'Kostenlos anfragen',
        'nav_cta_wa': 'Hallo%20Ka%27ax%20Creaci%C3%B3n%2C%20ich%20m%C3%B6chte%20ein%20kostenloses%20Angebot.',
        'mobile_cta': '💬 Kostenlos anfragen',
        'ticker': ['🔐 Geheimfächer','🪵 Maßküchen','🪞 Luxus-Kleiderschränke','🔐 Versteckte Räume','🪵 Maßmöbel','✨ Europäische Oberflächen','🔐 Integrierte Geheimschubfächer','🪞 Einbauschränke'],
        'hero_eyebrow': "Ka'ax Creación — Exklusiv",
        'hero_h1': "Integrierte<br><em>Geheime Verstecke</em>",
        'hero_sub': "Geheime Fächer, unsichtbar in Luxus-Maßmöbeln integriert. Für das, was Ihnen am wertvollsten ist.",
        'hero_cta': 'Angebot anfragen →',
        'intro_eyebrow': "Unsere exklusive Signatur",
        'intro_h2': "Ein Geheimnis, das nur<br><em>Sie kennen</em>",
        'intro_body': "Bei Ka'ax Creación kann jedes Möbelstück einen sicheren Raum verbergen — von außen unsichtbar, nur für Sie zugänglich. Perfekt integriert in Küchen, Kleiderschränke oder Schlafzimmermöbel schützen unsere Diskretion-Fächer Ihre Uhren, Familienschmuck, wichtige Dokumente und Bargeld.",
        'gallery_cap': ['Diskreter Öffnungsmechanismus', 'Inneres des verborgenen Fachs', 'Von außen unsichtbarer Zugang'],
        'feat_eyebrow': 'Warum es wählen?',
        'feat_h2': "Unsichtbar.<br><em>Sicher. Elegant.</em>",
        'feat_lead': "Kein sichtbarer Tresor, kein äußeres Zeichen. Nur perfekte Tischlerei, die Ihr Geheimnis bewahrt.",
        'feats': [
            ('Unsichtbar für das Auge', 'Magnet- oder Druckmechanismus — kein sichtbarer Hinweis von außen. Totale visuelle Perfektion.'),
            ('In jedes Möbel integrierbar', 'Küche, Kleiderschrank, Schlafzimmer, Büro — integrierbar in jedes maßgefertigte Projekt.'),
            ('Hochwertige Innenausstattung', 'Innenraum mit Stoff, Holz oder Samt ausgekleidet. Auch innen ein Genuss.'),
            ('Totale Vertraulichkeit', 'Nur Sie kennen den Standort. Unsere Handwerker befolgen ein striktes Diskreitionsprotokoll.'),
        ],
        'how_eyebrow': 'Der Prozess',
        'how_h2': 'Wie funktioniert es?',
        'steps': [
            ('Private Beratung', 'Wir besprechen Ihr Projekt vertraulich — Standort, Abmessungen, geplanter Inhalt.'),
            ('Integriertes Design', 'Das Fach wird zusammen mit dem Möbel entworfen — unsichtbar im Plan, perfekt in der Realität.'),
            ('Handwerkliche Fertigung', 'Unsere Handwerker bauen und installieren mit Premium-Mechanismen. Keine sichtbaren Spuren.'),
            ('Nur Sie wissen es', 'Wir übergeben die Bedienungsanleitung diskret. Das Geheimnis bleibt unter uns.'),
        ],
        'cta_eyebrow': 'Privates Projekt',
        'cta_h2': "Haben Sie etwas,<br><em>das Sie schützen möchten?</em>",
        'cta_body': 'Sprechen wir über Ihr Projekt in strikter Vertraulichkeit. Kostenloses Angebot, unverbindlich.',
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Europäische Luxus-Tischlerei nach Maß, gefertigt in Playa del Carmen. Ausgebildet von den Compagnons du Tour de France — Jahrgangsbester 2023.",
        'footer_maya': "Ka'ax — «Wald · Holz» auf Maya",
        'footer_services_title': 'Leistungen',
        'footer_services': [
            ('Maßküchen', '/cocinas-a-medida/de/'),
            ('Kleiderschränke', '/closets-y-vestidores/de/'),
            ('Geheimfächer', '/espacios-de-discrecion/de/'),
            ('Referenzen', '/realizaciones/de/'),
        ],
        'footer_contact_title': 'Kontakt',
        'footer_copy': "© 2026 Ka'ax Creación · Playa del Carmen, Mexiko",
        'footer_tagline': 'Europäische handwerkliche Maßtischlerei',
        'breadcrumb_home': 'Startseite',
        'breadcrumb_page': 'Geheimfächer',
        'lang_active_text': 'Deutsch',
        'wa_text': '5219841361214',
        'wa_msg': 'Hallo%20Ka%27ax%20Creaci%C3%B3n%2C%20ich%20m%C3%B6chte%20Infos%20zu%20Geheimf%C3%A4chern.',
    },
    'it': {
        'html_lang': 'it',
        'title': "Vani Segreti Integrati nei Mobili | Ka'ax Creación Riviera Maya",
        'meta_desc': "Scompartimenti nascosti e invisibili integrati in cucine e armadi su misura. Ka'ax Creación — falegnameria di lusso a Playa del Carmen.",
        'og_locale': 'it_IT',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/it/',
        'hreflang_self': 'it',
        'nav_logo_sub': 'Cucine &amp; Cabine Armadio · Riviera Maya',
        'nav': [
            ('Cucine', '/cocinas-a-medida/it/'),
            ('Armadi', '/closets-y-vestidores/it/'),
            ('Realizzazioni', '/realizaciones/it/'),
            ('Zone', '/zona/it/'),
            ('Il nostro DNA', '/nosotros/it/'),
            ('Blog', '/it/blog/'),
        ],
        'nav_cta_text': 'Preventivo gratuito',
        'nav_cta_wa': 'Salve%20Ka%27ax%20Creaci%C3%B3n%2C%20vorrei%20un%20preventivo%20gratuito.',
        'mobile_cta': '💬 Preventivo gratuito',
        'ticker': ['🔐 Vani segreti','🪵 Cucine su misura','🪞 Cabine armadio di lusso','🔐 Spazi nascosti','🪵 Mobili su misura','✨ Finiture europee','🔐 Cassetti segreti integrati','🪞 Armadi a muro'],
        'hero_eyebrow': "Esclusiva Ka'ax Creación",
        'hero_h1': "Vani Segreti<br><em>Integrati nei Mobili</em>",
        'hero_sub': "Scompartimenti nascosti progettati e integrati in modo invisibile nella falegnameria di lusso. Per ciò che hai di più prezioso.",
        'hero_cta': 'Richiedi un preventivo →',
        'intro_eyebrow': "La nostra firma esclusiva",
        'intro_h2': "Un segreto che solo<br><em>tu conosci</em>",
        'intro_body': "Da Ka'ax Creación, ogni mobile può nascondere uno spazio sicuro — invisibile dall'esterno, accessibile solo a voi. Integrato alla perfezione in cucine, cabine armadio o mobili da camera, i nostri scompartimenti proteggono orologi da collezione, gioielli di famiglia, documenti importanti e contanti.",
        'gallery_cap': ['Meccanismo di apertura discreto', 'Interno dello scomparto nascosto', 'Accesso invisibile dall\'esterno'],
        'feat_eyebrow': 'Perché sceglierlo?',
        'feat_h2': "Invisibile.<br><em>Sicuro. Elegante.</em>",
        'feat_lead': "Nessuna cassaforte visibile, nessun segno esteriore. Solo una falegnameria perfetta che custodisce il vostro segreto.",
        'feats': [
            ('Invisibile a occhio nudo', 'Meccanismo magnetico o a pressione — nessun indizio visibile dall\'esterno. Perfezione visiva totale.'),
            ('Integrabile in qualsiasi mobile', 'Cucina, cabina armadio, camera da letto, ufficio — integrabile in qualsiasi progetto su misura.'),
            ('Finiture alta gioielleria', 'Interno rivestito in tessuto, legno o velluto secondo le vostre preferenze.'),
            ('Totale riservatezza', 'Solo voi conoscete la posizione. I nostri artigiani seguono un rigoroso protocollo di discrezione.'),
        ],
        'how_eyebrow': 'Il processo',
        'how_h2': 'Come funziona?',
        'steps': [
            ('Consulenza privata', 'Discutiamo il vostro progetto in totale riservatezza — posizione, dimensioni, contenuto previsto.'),
            ('Design integrato', 'Lo scomparto viene progettato insieme al mobile — invisibile sul progetto, perfetto nella realtà.'),
            ('Lavorazione artigianale', 'I nostri artigiani realizzano e installano con meccanismi premium. Nessuna traccia visibile.'),
            ('Solo voi lo sapete', 'Vi consegniamo le istruzioni d\'uso in privato. Il segreto rimane tra noi.'),
        ],
        'cta_eyebrow': 'Progetto privato',
        'cta_h2': "Avete qualcosa<br><em>da proteggere in privato?</em>",
        'cta_body': 'Parliamo del vostro progetto nella massima riservatezza. Preventivo gratuito, senza impegno.',
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Falegnameria europea di lusso su misura, realizzata a Playa del Carmen. Formato dai Compagnons du Tour de France — Primo della promozione 2023.",
        'footer_maya': "Ka'ax — «foresta · legno» in maya",
        'footer_services_title': 'Servizi',
        'footer_services': [
            ('Cucine su misura', '/cocinas-a-medida/it/'),
            ('Cabine armadio', '/closets-y-vestidores/it/'),
            ('Vani segreti', '/espacios-de-discrecion/it/'),
            ('Realizzazioni', '/realizaciones/it/'),
        ],
        'footer_contact_title': 'Contatto',
        'footer_copy': "© 2026 Ka'ax Creación · Playa del Carmen, Messico",
        'footer_tagline': 'Falegnameria artigianale europea su misura',
        'breadcrumb_home': 'Home',
        'breadcrumb_page': 'Vani Segreti',
        'lang_active_text': 'Italiano',
        'wa_text': '5219841361214',
        'wa_msg': 'Salve%20Ka%27ax%20Creaci%C3%B3n%2C%20vorrei%20informazioni%20sui%20vani%20segreti.',
    },
    'pt': {
        'html_lang': 'pt',
        'title': "Espaços Secretos Integrados em Móveis | Ka'ax Creación Riviera Maya",
        'meta_desc': "Compartimentos ocultos e invisíveis integrados em cozinhas e roupeiros sob medida. Ka'ax Creación — carpintaria de luxo em Playa del Carmen.",
        'og_locale': 'pt_BR',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/pt/',
        'hreflang_self': 'pt',
        'nav_logo_sub': 'Cozinhas &amp; Roupeiros · Riviera Maya',
        'nav': [
            ('Cozinhas', '/cocinas-a-medida/pt/'),
            ('Roupeiros', '/closets-y-vestidores/pt/'),
            ('Realizações', '/realizaciones/pt/'),
            ('Zonas', '/zona/pt/'),
            ('Nosso DNA', '/nosotros/pt/'),
            ('Blog', '/pt/blog/'),
        ],
        'nav_cta_text': 'Orçamento grátis',
        'nav_cta_wa': 'Ol%C3%A1%20Ka%27ax%20Creaci%C3%B3n%2C%20gostaria%20de%20um%20or%C3%A7amento%20gratuito.',
        'mobile_cta': '💬 Orçamento grátis',
        'ticker': ['🔐 Espaços secretos','🪵 Cozinhas sob medida','🪞 Roupeiros de luxo','🔐 Compartimentos ocultos','🪵 Móveis sob medida','✨ Acabamentos europeus','🔐 Gavetas secretas integradas','🪞 Armários embutidos'],
        'hero_eyebrow': "Exclusividade Ka'ax Creación",
        'hero_h1': "Espaços Secretos<br><em>Integrados</em>",
        'hero_sub': "Compartimentos ocultos projetados e integrados de forma invisível em carpintaria de alto padrão. Para o que você tem de mais valioso.",
        'hero_cta': 'Solicitar orçamento →',
        'intro_eyebrow': "Nossa assinatura exclusiva",
        'intro_h2': "Um segredo que só<br><em>você conhece</em>",
        'intro_body': "Na Ka'ax Creación, cada móvel pode esconder um espaço seguro — invisível por fora, acessível somente por você. Integrado perfeitamente em cozinhas, roupeiros, armários ou móveis de quarto, nossos compartimentos protegem seus relógios de coleção, joias de família, documentos importantes e dinheiro.",
        'gallery_cap': ['Mecanismo de abertura discreto', 'Interior do compartimento oculto', 'Acesso invisível por fora'],
        'feat_eyebrow': 'Por que escolher?',
        'feat_h2': "Invisível.<br><em>Seguro. Elegante.</em>",
        'feat_lead': "Nenhum cofre visível, nenhum sinal externo. Apenas carpintaria perfeita que guarda o seu segredo.",
        'feats': [
            ('Invisível a olho nu', 'Mecanismo magnético ou por pressão — nenhum indício visível do exterior. Perfeição visual total.'),
            ('Integrável em qualquer móvel', 'Cozinha, roupeiro, quarto, escritório — integrável em qualquer projeto sob medida.'),
            ('Acabamentos de alta joalheria', 'Interior revestido em tecido, madeira ou veludo conforme suas preferências.'),
            ('Confidencialidade total', 'Só você conhece a localização. Nossos artesãos seguem um protocolo rigoroso de discrição.'),
        ],
        'how_eyebrow': 'O processo',
        'how_h2': 'Como funciona?',
        'steps': [
            ('Consulta privada', 'Discutimos seu projeto em total confidencialidade — localização, dimensões, conteúdo previsto.'),
            ('Design integrado', 'O compartimento é projetado junto com o móvel — invisível no plano, perfeito na realidade.'),
            ('Fabricação artesanal', 'Nossos artesãos fabricam e instalam com mecanismos premium. Nenhum rastro visível.'),
            ('Só você sabe', 'Entregamos as instruções de uso em privado. O segredo fica entre nós.'),
        ],
        'cta_eyebrow': 'Projeto privado',
        'cta_h2': "Tem algo que precisa<br><em>proteger em privado?</em>",
        'cta_body': 'Vamos conversar sobre seu projeto em total confidencialidade. Orçamento grátis, sem compromisso.',
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Carpintaria europeia de luxo sob medida, fabricada em Playa del Carmen. Formado pelos Compagnons du Tour de France — Primeiro da turma 2023.",
        'footer_maya': "Ka'ax — «floresta · madeira» em maia",
        'footer_services_title': 'Serviços',
        'footer_services': [
            ('Cozinhas sob medida', '/cocinas-a-medida/pt/'),
            ('Roupeiros &amp; Armários', '/closets-y-vestidores/pt/'),
            ('Espaços secretos', '/espacios-de-discrecion/pt/'),
            ('Realizações', '/realizaciones/pt/'),
        ],
        'footer_contact_title': 'Contato',
        'footer_copy': "© 2026 Ka'ax Creación · Playa del Carmen, México",
        'footer_tagline': 'Carpintaria artesanal europeia sob medida',
        'breadcrumb_home': 'Início',
        'breadcrumb_page': 'Espaços Secretos',
        'lang_active_text': 'Português',
        'wa_text': '5219841361214',
        'wa_msg': 'Ol%C3%A1%20Ka%27ax%20Creaci%C3%B3n%2C%20gostaria%20de%20informa%C3%A7%C3%B5es%20sobre%20espa%C3%A7os%20secretos.',
    },
    'ru': {
        'html_lang': 'ru',
        'title': "Встроенные Скрытые Пространства | Ka'ax Creación Ривьера Майя",
        'meta_desc': "Невидимые скрытые отсеки, встроенные в кухни и гардеробные на заказ. Ka'ax Creación — мебель класса люкс в Плая-дель-Кармен.",
        'og_locale': 'ru_RU',
        'canonical': 'https://kaaxcreacion.com/espacios-de-discrecion/ru/',
        'hreflang_self': 'ru',
        'nav_logo_sub': 'Кухни &amp; Гардеробные · Ривьера Майя',
        'nav': [
            ('Кухни', '/cocinas-a-medida/ru/'),
            ('Гардеробные', '/closets-y-vestidores/ru/'),
            ('Портфолио', '/realizaciones/ru/'),
            ('Зоны', '/zona/ru/'),
            ('О нас', '/nosotros/ru/'),
            ('Блог', '/ru/blog/'),
        ],
        'nav_cta_text': 'Бесплатный расчёт',
        'nav_cta_wa': '%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%2C%20%D1%85%D0%BE%D1%87%D1%83%20%D0%B1%D0%B5%D1%81%D0%BF%D0%BB%D0%B0%D1%82%D0%BD%D1%8B%D0%B9%20%D1%80%D0%B0%D1%81%D1%87%D1%91%D1%82.',
        'mobile_cta': '💬 Бесплатный расчёт',
        'ticker': ['🔐 Скрытые пространства','🪵 Кухни на заказ','🪞 Гардеробные класса люкс','🔐 Тайники в мебели','🪵 Мебель на заказ','✨ Европейские материалы','🔐 Встроенные тайники','🪞 Встроенные шкафы'],
        'hero_eyebrow': "Эксклюзив Ka'ax Creación",
        'hero_h1': "Встроенные<br><em>Скрытые Тайники</em>",
        'hero_sub': "Секретные отсеки, незаметно встроенные в мебель ручной работы класса люкс. Для того, что вам дорого.",
        'hero_cta': 'Запросить расчёт →',
        'intro_eyebrow': "Наша эксклюзивная подпись",
        'intro_h2': "Секрет, который знаете<br><em>только вы</em>",
        'intro_body': "В Ka'ax Creación каждый предмет мебели может скрывать надёжное пространство — невидимое снаружи, доступное только вам. Встроенное в кухни, гардеробные или спальные гарнитуры, наши скрытые секции защищают коллекционные часы, фамильные украшения, важные документы и наличные.",
        'gallery_cap': ['Дискретный механизм открытия', 'Внутри скрытого отсека', 'Доступ незаметен снаружи'],
        'feat_eyebrow': 'Почему выбирают нас?',
        'feat_h2': "Невидимо.<br><em>Надёжно. Элегантно.</em>",
        'feat_lead': "Никакого видимого сейфа, никаких внешних признаков. Только идеальная мебель, хранящая ваш секрет.",
        'feats': [
            ('Невидимо для глаза', 'Магнитный механизм или нажатие — никаких видимых признаков снаружи. Полное визуальное совершенство.'),
            ('Встраивается в любую мебель', 'Кухня, гардеробная, спальня, кабинет — встраивается в любой проект на заказ.'),
            ('Отделка высокого ювелирного уровня', 'Внутренняя обивка из ткани, дерева или бархата по вашему выбору.'),
            ('Полная конфиденциальность', 'Только вы знаете местоположение. Наши мастера соблюдают строгий протокол тайны.'),
        ],
        'how_eyebrow': 'Процесс',
        'how_h2': 'Как это работает?',
        'steps': [
            ('Частная консультация', 'Обсуждаем ваш проект в полной конфиденциальности — местоположение, размеры, содержимое.'),
            ('Интегрированный дизайн', 'Отсек проектируется вместе с мебелью — невидимый на чертеже, совершенный в реальности.'),
            ('Ручная работа', 'Наши мастера изготавливают и устанавливают с премиальными механизмами. Никаких следов.'),
            ('Только вы знаете', 'Инструкции по использованию передаём лично. Секрет остаётся между нами.'),
        ],
        'cta_eyebrow': 'Частный проект',
        'cta_h2': "Есть что-то ценное,<br><em>что нужно защитить?</em>",
        'cta_body': 'Поговорим о вашем проекте в строжайшей конфиденциальности. Бесплатный расчёт, без обязательств.',
        'cta_wa': '📱 +52 984 136 12 14 · WhatsApp',
        'footer_desc': "Мебель европейского класса люкс на заказ, изготовленная в Плая-дель-Кармен. Подготовлен мастерами Compagnons du Tour de France — лучший выпускник 2023.",
        'footer_maya': "Ka'ax — «лес · дерево» на языке майя",
        'footer_services_title': 'Услуги',
        'footer_services': [
            ('Кухни на заказ', '/cocinas-a-medida/ru/'),
            ('Гардеробные', '/closets-y-vestidores/ru/'),
            ('Скрытые тайники', '/espacios-de-discrecion/ru/'),
            ('Портфолио', '/realizaciones/ru/'),
        ],
        'footer_contact_title': 'Контакты',
        'footer_copy': "© 2026 Ka'ax Creación · Плая-дель-Кармен, Мексика",
        'footer_tagline': 'Европейская мебель ручной работы на заказ',
        'breadcrumb_home': 'Главная',
        'breadcrumb_page': 'Скрытые тайники',
        'lang_active_text': 'Русский',
        'wa_text': '5219841361214',
        'wa_msg': '%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%2C%20%D1%85%D0%BE%D1%87%D1%83%20%D1%83%D0%B7%D0%BD%D0%B0%D1%82%D1%8C%20%D0%BE%20%D1%81%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D1%85%20%D0%BE%D1%82%D1%81%D0%B5%D0%BA%D0%B0%D1%85.',
    },
}

FLAG_ES = '<span style="display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:inline-block;width:7px;height:14px;background:#006847"></span><span style="display:inline-block;width:7px;height:14px;background:#fff"></span><span style="display:inline-block;width:7px;height:14px;background:#CE1126"></span></span>'
FLAG_EN = '<span style="display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:inline-block;width:6px;height:14px;background:#3C3B6E;flex-shrink:0"></span><span style="display:inline-flex;flex-direction:column;width:15px;height:14px;flex-shrink:0"><span style="display:block;height:3.5px;background:#B22234"></span><span style="display:block;height:3.5px;background:#fff"></span><span style="display:block;height:3.5px;background:#B22234"></span><span style="display:block;height:3.5px;background:#fff"></span></span></span>'
FLAG_FR = '<span style="display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:inline-block;width:7px;height:14px;background:#002395"></span><span style="display:inline-block;width:7px;height:14px;background:#fff"></span><span style="display:inline-block;width:7px;height:14px;background:#ED2939"></span></span>'
FLAG_IT = '<span style="display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:inline-block;width:7px;height:14px;background:#009246"></span><span style="display:inline-block;width:7px;height:14px;background:#fff"></span><span style="display:inline-block;width:7px;height:14px;background:#CE2B37"></span></span>'
FLAG_DE = '<span style="display:inline-flex;flex-direction:column;width:21px;height:14px;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:block;width:21px;height:4px;background:#000"></span><span style="display:block;width:21px;height:4px;background:#D00"></span><span style="display:block;width:21px;height:4px;background:#FFCE00"></span></span>'
FLAG_RU = '<span style="display:inline-flex;flex-direction:column;width:21px;height:14px;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:block;width:21px;height:4px;background:#fff"></span><span style="display:block;width:21px;height:4px;background:#1C3578"></span><span style="display:block;width:21px;height:4px;background:#E4181C"></span></span>'
FLAG_PT = '<span style="display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.15);border-radius:1px;overflow:hidden;flex-shrink:0"><span style="display:inline-block;width:7px;height:14px;background:#006600"></span><span style="display:inline-block;width:7px;height:14px;background:#FF0000"></span><span style="display:inline-block;width:7px;height:14px;background:#FFD700"></span></span>'

LANG_FLAGS = {'es': FLAG_ES, 'en': FLAG_EN, 'fr': FLAG_FR, 'it': FLAG_IT, 'de': FLAG_DE, 'ru': FLAG_RU, 'pt': FLAG_PT}
LANG_NAMES = {'es': 'Español', 'en': 'English', 'fr': 'Français', 'it': 'Italiano', 'de': 'Deutsch', 'ru': 'Русский', 'pt': 'Português'}
LANG_CODES = {'es': 'ES', 'en': 'EN', 'fr': 'FR', 'it': 'IT', 'de': 'DE', 'ru': 'RU', 'pt': 'PT'}

def lang_dropdown_items(current_lang, depth):
    # depth=1 → ../ , depth=2 → ../../
    base = '../' * depth
    items = []
    for lc, lname in LANG_NAMES.items():
        if lc == 'es':
            href = f'{base}../espacios-de-discrecion/'
        else:
            href = f'{base}../espacios-de-discrecion/{lc}/'
        active = ' active-lang' if lc == current_lang else ''
        items.append(f'<a href="{href}" class="lang-dropdown-item{active}">{LANG_FLAGS[lc]}<span class="name">{lname}</span></a>')
        if lc == 'es':
            items.append('<div class="lang-dropdown-divider"></div>')
    return '\n        '.join(items)

def ticker_html(items):
    doubled = items * 2
    spans = ''.join(f'<span class="ticker-item">{it}<span class="ticker-dot"></span></span>' for it in doubled)
    return f'<div class="ticker-wrap" aria-hidden="true"><div class="ticker-track">{spans}</div></div>'

def nav_html(t, depth):
    base = '../' * depth
    links = '\n      '.join(f'<li><a href="{href}">{label}</a></li>' for label, href in t['nav'])
    mobile_links = '\n  '.join(f'<a href="{href}">{label}</a>' for label, href in t['nav'])
    dd_items = lang_dropdown_items(t['html_lang'], depth)
    current_flag = LANG_FLAGS[t['html_lang']]
    current_code = LANG_CODES[t['html_lang']]
    home = f'{base}../' if depth > 0 else '../'
    return f'''<nav id="navbar">
  <a href="{home}" class="nav-logo" aria-label="Ka'ax Creación — página de inicio">KA'AX <span>CREACIÓN</span><sub>{t["nav_logo_sub"]}</sub></a>
  <ul class="nav-links" role="list">
      {links}
  </ul>
  <div style="display:flex;align-items:center;gap:10px">
    <button class="nav-hamburger" id="navHamburger" aria-label="Menú" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    <div class="lang-select-wrap">
      <button class="lang-select-btn" id="langBtn" aria-label="Seleccionar idioma" aria-expanded="false">
        {current_flag}
        <span class="lang-code">{current_code}</span>
        <span class="chevron">▼</span>
      </button>
      <div class="lang-dropdown" id="langDropdown">
        {dd_items}
      </div>
    </div>
    <a href="https://wa.me/529841361214?text={t["nav_cta_wa"]}" target="_blank" rel="noopener" class="nav-cta">{t["nav_cta_text"]}</a>
  </div>
</nav>
<div class="nav-mobile-menu" id="navMobileMenu" role="navigation">
  {mobile_links}
  <a href="https://wa.me/529841361214?text={t["nav_cta_wa"]}" class="nav-mobile-cta" target="_blank" rel="noopener">{t["mobile_cta"]}</a>
</div>'''

def feat_items_html(feats):
    out = []
    for title, desc in feats:
        out.append(f'''<div class="feat-item">
          <div class="feat-icon">◆</div>
          <div>
            <div class="feat-title">{title}</div>
            <div class="feat-desc">{desc}</div>
          </div>
        </div>''')
    return '\n        '.join(out)

def step_html(steps):
    out = []
    for i, (title, desc) in enumerate(steps, 1):
        out.append(f'''<div class="step">
      <div class="step-num">0{i}</div>
      <div class="step-title">{title}</div>
      <div class="step-desc">{desc}</div>
    </div>''')
    return '\n    '.join(out)

def footer_services_html(services):
    return '\n    '.join(f'<li><a href="{href}">{name}</a></li>' for name, href in services)

def hreflang_tags(slug='espacios-de-discrecion'):
    tags = [f'<link rel="alternate" hreflang="x-default" href="https://kaaxcreacion.com/{slug}/">']
    for lc in ['es','en','fr','it','de','ru','pt']:
        if lc == 'es':
            href = f'https://kaaxcreacion.com/{slug}/'
        else:
            href = f'https://kaaxcreacion.com/{slug}/{lc}/'
        tags.append(f'<link rel="alternate" hreflang="{lc}" href="{href}">')
    return '\n'.join(tags)

def build_page(lang_code, t, depth):
    """depth: 1 for ES (espacios-de-discrecion/), 2 for others (espacios-de-discrecion/fr/)"""
    base = '../' * depth
    img_base = f'{base}../images/'

    return f'''<!DOCTYPE html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t["title"]}</title>
<meta name="description" content="{t["meta_desc"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["meta_desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="{t["canonical"]}">
<meta property="og:image" content="https://kaaxcreacion.com/images/cachette-02.png">
<meta property="og:locale" content="{t["og_locale"]}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{t["canonical"]}">
{hreflang_tags()}
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=Inter:wght@300;400;500&display=swap');
  :root{{--noir:#0D0D0D;--or:#C9A84C;--or-clair:#E8C97A;--creme:#FAF7F0;--vert:#2D4A3E;--gris:#8C8070;--gris-clair:#1A1A1A}}
  *{{margin:0;padding:0;box-sizing:border-box}}html{{scroll-behavior:smooth}}
  body{{background:var(--noir);color:var(--creme);font-family:'Inter',sans-serif;overflow-x:hidden}}
  :focus-visible{{outline:2px solid var(--or);outline-offset:3px}}
  /* NAV */
  .ticker-wrap{{background:var(--or);padding:12px 0;overflow:hidden;width:100%;position:relative;z-index:10}}
  .ticker-track{{display:flex;white-space:nowrap;animation:ticker-scroll 55s linear infinite}}
  .ticker-track:hover{{animation-play-state:paused}}
  .ticker-item{{display:inline-flex;align-items:center;gap:10px;padding:0 40px;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:var(--noir);font-weight:500;flex-shrink:0}}
  .ticker-dot{{width:4px;height:4px;background:var(--noir);border-radius:50%;opacity:.35}}
  @keyframes ticker-scroll{{0%{{transform:translateX(0)}}100%{{transform:translateX(-50%)}}}}
  #navbar{{position:fixed;top:0;width:100%;z-index:100;padding:20px 60px;display:flex;justify-content:space-between;align-items:center;background:linear-gradient(to bottom,rgba(13,13,13,.95),transparent);transition:all .3s}}
  #navbar.scrolled{{background:rgba(13,13,13,.97);backdrop-filter:blur(10px)}}
  .nav-logo{{font-family:'Cormorant Garamond',serif;font-size:22px;font-weight:300;letter-spacing:4px;color:var(--creme);text-decoration:none}}
  .nav-logo span{{color:var(--or)}}
  .nav-logo sub{{display:block;font-size:9px;letter-spacing:2.5px;opacity:.45;font-family:'Inter',sans-serif;text-transform:uppercase;margin-top:2px}}
  .nav-links{{display:flex;gap:28px;list-style:none}}
  .nav-links a{{color:var(--creme);text-decoration:none;font-size:11px;letter-spacing:2px;text-transform:uppercase;opacity:.75;transition:opacity .2s,color .2s}}
  .nav-links a:hover,.nav-links a.active{{opacity:1;color:var(--or)}}
  .nav-cta{{background:var(--or);color:var(--noir);padding:10px 20px;font-size:11px;letter-spacing:2px;text-transform:uppercase;font-weight:600;text-decoration:none;white-space:nowrap;transition:opacity .2s}}
  .nav-cta:hover{{opacity:.85}}
  .nav-hamburger{{display:none;flex-direction:column;gap:5px;background:none;border:none;cursor:pointer;padding:4px}}
  .nav-hamburger span{{display:block;width:22px;height:1.5px;background:var(--creme);transition:all .3s}}
  .nav-hamburger.open span:nth-child(1){{transform:translateY(6.5px) rotate(45deg)}}
  .nav-hamburger.open span:nth-child(2){{opacity:0}}
  .nav-hamburger.open span:nth-child(3){{transform:translateY(-6.5px) rotate(-45deg)}}
  .lang-select-wrap{{position:relative}}
  .lang-select-btn{{background:none;border:1px solid rgba(201,168,76,.3);color:var(--creme);padding:6px 10px;font-size:11px;letter-spacing:1px;cursor:pointer;display:flex;align-items:center;gap:6px;transition:border-color .2s}}
  .lang-select-btn:hover{{border-color:var(--or)}}
  .lang-code{{font-weight:500}}
  .chevron{{font-size:9px;transition:transform .2s}}
  .lang-select-btn.open .chevron{{transform:rotate(180deg)}}
  .lang-dropdown{{display:none;position:absolute;top:calc(100% + 8px);right:0;background:rgba(13,13,13,.98);border:1px solid rgba(201,168,76,.2);backdrop-filter:blur(12px);min-width:160px;z-index:200;padding:8px 0}}
  .lang-dropdown.open{{display:block}}
  .lang-dropdown-item{{display:flex;align-items:center;gap:10px;padding:10px 16px;text-decoration:none;color:var(--creme);font-size:12px;letter-spacing:1px;transition:background .15s,color .15s}}
  .lang-dropdown-item:hover{{background:rgba(201,168,76,.1);color:var(--or)}}
  .active-lang{{color:var(--or)}}
  .lang-dropdown-divider{{height:1px;background:rgba(201,168,76,.15);margin:4px 0}}
  .nav-mobile-menu{{display:none;position:fixed;top:60px;left:0;right:0;background:rgba(13,13,13,.98);backdrop-filter:blur(12px);border-bottom:1px solid rgba(201,168,76,.2);padding:20px 24px;z-index:99;flex-direction:column;gap:4px}}
  .nav-mobile-menu.open{{display:flex}}
  .nav-mobile-menu a{{color:var(--creme);text-decoration:none;font-size:13px;letter-spacing:2px;text-transform:uppercase;opacity:.75;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.05);display:block}}
  .nav-mobile-menu a:last-child{{border-bottom:none}}
  .nav-mobile-menu a:hover{{opacity:1;color:var(--or)}}
  .nav-mobile-cta{{margin-top:12px;padding:12px 24px;border:1px solid var(--or);color:var(--or);text-align:center;font-size:11px;letter-spacing:2px;text-transform:uppercase;text-decoration:none;display:block}}
  /* HERO */
  .hero{{height:85vh;position:relative;display:flex;align-items:center;justify-content:center;overflow:hidden}}
  .hero-bg{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(13,13,13,.35),rgba(13,13,13,.7))}}
  .hero-bg-img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center;z-index:-1}}
  .hero-content{{position:relative;z-index:2;text-align:center;padding:0 40px;max-width:800px}}
  .hero-eyebrow{{font-size:11px;letter-spacing:4px;text-transform:uppercase;color:var(--or);margin-bottom:24px}}
  .hero h1{{font-family:'Cormorant Garamond',serif;font-size:clamp(2.4rem,6vw,5rem);font-weight:300;line-height:1.1;letter-spacing:-.01em}}
  .hero h1 em{{font-style:italic;color:var(--or-clair)}}
  .hero-sub{{margin-top:24px;font-size:17px;opacity:.75;line-height:1.65}}
  .hero-cta{{display:inline-flex;align-items:center;gap:12px;margin-top:40px;background:var(--or);color:var(--noir);padding:16px 36px;font-size:11px;letter-spacing:3px;text-transform:uppercase;font-weight:600;text-decoration:none;transition:opacity .2s}}
  .hero-cta:hover{{opacity:.85}}
  /* BREADCRUMB */
  .breadcrumb{{padding:20px 60px;font-size:12px;letter-spacing:1px;opacity:.5;background:var(--gris-clair)}}
  .breadcrumb a{{color:inherit;text-decoration:none}}
  .breadcrumb a:hover{{color:var(--or);opacity:1}}
  /* INTRO */
  .intro{{padding:100px 60px;max-width:900px;margin:0 auto;text-align:center}}
  .section-eyebrow{{font-size:11px;letter-spacing:4px;text-transform:uppercase;color:var(--or);margin-bottom:16px}}
  .section-title{{font-family:'Cormorant Garamond',serif;font-size:clamp(1.8rem,3vw,2.8rem);font-weight:300;line-height:1.2;margin-bottom:24px}}
  .section-title em{{font-style:italic;color:var(--or-clair)}}
  .section-body{{font-size:17px;line-height:1.75;opacity:.75;max-width:680px;margin:0 auto}}
  /* GALLERY */
  .gallery{{padding:0 60px 100px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:4px;max-width:1300px;margin:0 auto}}
  .gallery-item{{position:relative;overflow:hidden;aspect-ratio:3/4}}
  .gallery-item img{{width:100%;height:100%;object-fit:cover;transition:transform .6s ease}}
  .gallery-item:hover img{{transform:scale(1.05)}}
  .gallery-caption{{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(13,13,13,.9));padding:24px 20px 20px;font-size:11px;letter-spacing:2px;text-transform:uppercase;opacity:0;transition:opacity .3s}}
  .gallery-item:hover .gallery-caption{{opacity:1}}
  /* FEATURES */
  .features{{padding:100px 60px;background:var(--gris-clair)}}
  .features-inner{{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:start}}
  .feat-list{{display:flex;flex-direction:column;margin-top:32px}}
  .feat-item{{display:flex;align-items:flex-start;gap:20px;padding:24px 0;border-bottom:1px solid rgba(201,168,76,.15)}}
  .feat-item:last-child{{border-bottom:none}}
  .feat-icon{{width:36px;height:36px;border:1px solid var(--or);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12px;color:var(--or);flex-shrink:0;margin-top:3px}}
  .feat-title{{font-size:14px;letter-spacing:1px;font-weight:500;margin-bottom:6px;text-transform:uppercase}}
  .feat-desc{{font-size:13px;opacity:.6;line-height:1.6}}
  .features-right{{display:flex;flex-direction:column;gap:4px}}
  /* HOW */
  .how{{padding:100px 60px;max-width:1200px;margin:0 auto}}
  .how-title{{text-align:center;margin-bottom:60px}}
  .how-steps{{display:grid;grid-template-columns:repeat(4,1fr);gap:40px}}
  .step{{text-align:center}}
  .step-num{{font-family:'Cormorant Garamond',serif;font-size:60px;font-weight:300;color:rgba(201,168,76,.2);line-height:1}}
  .step-title{{font-size:12px;letter-spacing:2px;font-weight:500;margin:16px 0 10px;text-transform:uppercase;color:var(--or)}}
  .step-desc{{font-size:13px;opacity:.6;line-height:1.6}}
  /* CTA */
  .cta-block{{padding:120px 60px;background:var(--vert);text-align:center}}
  .cta-block h2{{font-family:'Cormorant Garamond',serif;font-size:clamp(2rem,4vw,3.2rem);font-weight:300;margin-bottom:20px}}
  .cta-block h2 em{{font-style:italic;color:var(--or-clair)}}
  .cta-block p{{opacity:.75;margin-bottom:40px;font-size:17px;max-width:560px;margin-left:auto;margin-right:auto;line-height:1.65}}
  .cta-wa{{display:inline-flex;align-items:center;gap:12px;background:var(--or);color:var(--noir);padding:18px 44px;font-size:12px;letter-spacing:3px;text-transform:uppercase;font-weight:700;text-decoration:none;transition:opacity .2s}}
  .cta-wa:hover{{opacity:.85}}
  /* FOOTER */
  footer{{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:48px;padding:80px 60px;background:var(--gris-clair)}}
  .footer-logo{{font-family:'Cormorant Garamond',serif;font-size:24px;font-weight:300;letter-spacing:4px;color:var(--creme);margin-bottom:8px}}
  .footer-logo span{{color:var(--or)}}
  .footer-maya{{font-size:11px;letter-spacing:2px;opacity:.4;text-transform:uppercase;margin-bottom:16px}}
  .footer-desc{{font-size:13px;opacity:.55;line-height:1.6}}
  .footer-col h4{{font-size:11px;letter-spacing:2px;text-transform:uppercase;color:var(--or);margin-bottom:16px}}
  .footer-col ul{{list-style:none;display:flex;flex-direction:column;gap:10px}}
  .footer-col ul li a{{color:var(--creme);text-decoration:none;font-size:13px;opacity:.55;transition:opacity .2s}}
  .footer-col ul li a:hover{{opacity:1;color:var(--or)}}
  .footer-bottom{{padding:20px 60px;border-top:1px solid rgba(201,168,76,.1);display:flex;justify-content:space-between;align-items:center;font-size:11px;opacity:.4;letter-spacing:1px;background:var(--gris-clair)}}
  /* REVEAL */
  .reveal{{opacity:0;transform:translateY(24px);transition:opacity .7s ease,transform .7s ease}}
  .reveal.visible{{opacity:1;transform:none}}
  /* RESPONSIVE */
  @media(max-width:1024px){{#navbar{{padding:16px 30px}}.nav-links{{gap:16px}}.features-inner{{grid-template-columns:1fr;gap:48px}}.how-steps{{grid-template-columns:repeat(2,1fr)}}.gallery{{padding:0 30px 60px}}.intro{{padding:60px 30px}}.features{{padding:60px 30px}}.how{{padding:60px 30px}}.cta-block{{padding:80px 30px}}footer{{grid-template-columns:1fr 1fr;gap:40px;padding:60px 30px}}.footer-bottom{{padding:16px 30px}}}}
  @media(max-width:768px){{#navbar{{padding:10px 14px;gap:6px}}.nav-logo{{font-size:16px;letter-spacing:2px}}.nav-logo sub{{display:none}}.nav-links{{display:none}}.nav-cta{{display:none}}.nav-hamburger{{display:flex}}.hero{{height:75vh}}.hero h1{{font-size:2.2rem}}.gallery{{grid-template-columns:1fr;padding:0 20px 60px}}.gallery-item{{aspect-ratio:4/3}}.features-inner{{grid-template-columns:1fr}}.how-steps{{grid-template-columns:1fr 1fr}}.breadcrumb{{padding:16px 20px}}.intro{{padding:60px 20px}}.features{{padding:60px 20px}}.how{{padding:60px 20px}}.cta-block{{padding:60px 20px}}footer{{grid-template-columns:1fr;gap:32px;padding:40px 20px}}.footer-bottom{{padding:16px 20px;flex-direction:column;gap:6px;text-align:center}}}}
</style>
</head>
<body>

{nav_html(t, depth)}

{ticker_html(t["ticker"])}

<section class="hero">
  <img class="hero-bg-img" src="{img_base}cachette-02.png" alt="Espacio secreto en mueble Ka'ax Creación" loading="eager">
  <div class="hero-bg"></div>
  <div class="hero-content">
    <div class="hero-eyebrow">{t["hero_eyebrow"]}</div>
    <h1>{t["hero_h1"]}</h1>
    <p class="hero-sub">{t["hero_sub"]}</p>
    <a href="https://wa.me/{t["wa_text"]}?text={t["wa_msg"]}" class="hero-cta" target="_blank" rel="noopener">{t["hero_cta"]}</a>
  </div>
</section>

<nav class="breadcrumb" aria-label="Breadcrumb">
  <a href="{('../' * depth) + '../'}">{t["breadcrumb_home"]}</a><span> › </span><span>{t["breadcrumb_page"]}</span>
</nav>

<section class="intro reveal">
  <div class="section-eyebrow">{t["intro_eyebrow"]}</div>
  <h2 class="section-title">{t["intro_h2"]}</h2>
  <p class="section-body">{t["intro_body"]}</p>
</section>

<div class="gallery">
  <div class="gallery-item reveal">
    <img src="{img_base}cachette-01.png" alt="{t["gallery_cap"][0]}" loading="lazy">
    <div class="gallery-caption">{t["gallery_cap"][0]}</div>
  </div>
  <div class="gallery-item reveal">
    <img src="{img_base}cachette-02.png" alt="{t["gallery_cap"][1]}" loading="lazy">
    <div class="gallery-caption">{t["gallery_cap"][1]}</div>
  </div>
  <div class="gallery-item reveal">
    <img src="{img_base}cachette-03.png" alt="{t["gallery_cap"][2]}" loading="lazy">
    <div class="gallery-caption">{t["gallery_cap"][2]}</div>
  </div>
</div>

<section class="features">
  <div class="features-inner">
    <div class="reveal">
      <div class="section-eyebrow">{t["feat_eyebrow"]}</div>
      <h2 class="section-title" style="font-size:2rem;margin-bottom:12px">{t["feat_h2"]}</h2>
      <p style="opacity:.7;line-height:1.75;font-size:15px">{t["feat_lead"]}</p>
      <div class="feat-list">
        {feat_items_html(t["feats"])}
      </div>
    </div>
    <div class="features-right reveal">
      <div style="overflow:hidden;margin-bottom:4px">
        <img src="{img_base}cachette-03.png" style="width:100%;aspect-ratio:4/3;object-fit:cover;display:block" alt="" loading="lazy">
      </div>
      <div style="overflow:hidden">
        <img src="{img_base}cachette-01.png" style="width:100%;aspect-ratio:16/9;object-fit:cover;display:block" alt="" loading="lazy">
      </div>
    </div>
  </div>
</section>

<section class="how">
  <div class="how-title reveal">
    <div class="section-eyebrow">{t["how_eyebrow"]}</div>
    <h2 class="section-title">{t["how_h2"]}</h2>
  </div>
  <div class="how-steps">
    {step_html(t["steps"])}
  </div>
</section>

<section class="cta-block">
  <div class="section-eyebrow" style="color:var(--or-clair)">{t["cta_eyebrow"]}</div>
  <h2>{t["cta_h2"]}</h2>
  <p>{t["cta_body"]}</p>
  <a href="https://wa.me/{t["wa_text"]}?text={t["wa_msg"]}" class="cta-wa" target="_blank" rel="noopener">{t["cta_wa"]}</a>
</section>

<footer>
  <div>
    <div class="footer-logo">KA'AX <span>CREACIÓN</span></div>
    <div class="footer-maya">{t["footer_maya"]}</div>
    <p class="footer-desc">{t["footer_desc"]}</p>
  </div>
  <div class="footer-col"><h4>{t["footer_services_title"]}</h4><ul>
    {footer_services_html(t["footer_services"])}
  </ul></div>
  <div class="footer-col"><h4>Blog</h4><ul>
    <li><a href="/blog/cocinas-integrales-playa-del-carmen.html">Cocinas Integrales PDC</a></li>
    <li><a href="/blog/vestidores-a-medida-playa-del-carmen.html">Vestidores a Medida</a></li>
    <li><a href="/blog/maderas-clima-tropical-riviera-maya.html">Maderas Tropicales</a></li>
  </ul></div>
  <div class="footer-col"><h4>{t["footer_contact_title"]}</h4><ul>
    <li><a href="https://wa.me/529841361214" target="_blank" rel="noopener">💬 +52 984 136 12 14</a></li>
    <li><a href="{('../' * depth) + '../contacto/' if depth < 2 else '../../contacto/'}">Presupuesto</a></li>
    <li>Instagram @kaaxcreation</li>
  </ul></div>
</footer>
<div class="footer-bottom">
  <span>{t["footer_copy"]}</span>
  <span>{t["footer_tagline"]}</span>
</div>

<script>
  window.addEventListener('scroll',()=>{{
    document.getElementById('navbar').classList.toggle('scrolled', window.scrollY > 50);
  }});
  const obs = new IntersectionObserver(entries=>{{
    entries.forEach(e=>{{ if(e.isIntersecting) e.target.classList.add('visible') }});
  }},{{threshold:.1}});
  document.querySelectorAll('.reveal').forEach(r=>obs.observe(r));
  // Lang dropdown
  const langBtn = document.getElementById('langBtn');
  const langDD = document.getElementById('langDropdown');
  if(langBtn && langDD){{
    langBtn.addEventListener('click', e=>{{
      e.stopPropagation();
      const isOpen = langDD.classList.toggle('open');
      langBtn.classList.toggle('open', isOpen);
      langBtn.setAttribute('aria-expanded', isOpen);
    }});
    document.addEventListener('click', ()=>{{
      langDD.classList.remove('open');
      langBtn.classList.remove('open');
      langBtn.setAttribute('aria-expanded','false');
    }});
  }}
  // Hamburger
  const ham = document.getElementById('navHamburger');
  const mob = document.getElementById('navMobileMenu');
  if(ham && mob){{
    ham.addEventListener('click', ()=>{{
      const isOpen = mob.classList.toggle('open');
      ham.classList.toggle('open', isOpen);
      ham.setAttribute('aria-expanded', isOpen);
    }});
  }}
</script>
</body>
</html>'''

# ── Generate all pages ───────────────────────────────────────────────────────
root = os.path.dirname(os.path.abspath(__file__))
base_dir = os.path.join(root, 'espacios-de-discrecion')
os.makedirs(base_dir, exist_ok=True)

# ES (depth=1 → ../ goes to site root)
es_html = build_page('es', langs['es'], depth=1)
with open(os.path.join(base_dir, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(es_html)
print(f"✓ espacios-de-discrecion/index.html ({len(es_html)} chars)")

# Other langs (depth=2 → ../../ goes to site root)
for lc in ['fr','en','de','it','pt','ru']:
    lang_dir = os.path.join(base_dir, lc)
    os.makedirs(lang_dir, exist_ok=True)
    html = build_page(lc, langs[lc], depth=2)
    path = os.path.join(lang_dir, 'index.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"✓ espacios-de-discrecion/{lc}/index.html ({len(html)} chars)")

print("\nAll pages generated ✓")
