# -*- coding: utf-8 -*-
"""All site text in English (en), Albanian (sq) and German (de).
[[double brackets]] = placeholder / guess, shown highlighted in the preview."""


def T(en, sq, de):
    return {"en": en, "sq": sq, "de": de}


SITE = {
    "name": "Metric Architecture Studio",
    "short": "Metric Arch Studio",
    "domain": "https://www.metricarchstudio.com",  # GUESS - confirm the real domain
    "city": "Prishtina", "country": "Kosovo", "cc": "XK", "postal": "10000",
    "street": "[[Street address, Prishtina]]",
    "phone": "[[+383 4X XXX XXX]]", "whatsapp": "[[+383 4X XXX XXX]]",
    "email": "[[info@metricarchstudio.com]]",
    "instagram": "https://www.instagram.com/metric.archstudio",
    "linkedin": "https://www.linkedin.com/in/arberie-imeri",
    "lat": 42.6629, "lng": 21.1655,
}

NAV = [  # key, label
    ("services", T("Services", "Shërbimet", "Leistungen")),
    ("projects", T("Projects", "Projektet", "Projekte")),
    ("about", T("Studio", "Studio", "Büro")),
    ("faq", T("FAQ", "Pyetje", "FAQ")),
]
CTA = T("Start a project", "Filloni projektin", "Projekt anfragen")

UI = {
    "preview": T("Preview draft", "Draft paraprak", "Entwurfsvorschau"),
    "preview2": T("= placeholder or guess to confirm before launch", "= provizore ose supozim, për t'u konfirmuar para publikimit", "= Platzhalter oder Annahme, vor dem Start bestätigen"),
    "slot": T("Photo slot · high-quality image, min. 3200 px wide", "Vend për foto · imazh me cilësi të lartë, min. 3200 px", "Bildplatz · hochwertiges Foto, min. 3200 px breit"),
    "render_note": T("Concept render · placeholder until real project photos arrive", "Render konceptual · provizor deri sa të vijnë fotot reale", "Konzept-Rendering · Platzhalter bis echte Projektfotos vorliegen"),
    "hero_alt": T("Modern two-storey villa at dusk with lit interiors and a pool", "Vilë moderne dykatëshe në muzg, me ambiente të ndriçuara dhe pishinë", "Moderne zweigeschossige Villa in der Abenddämmerung mit beleuchteten Innenräumen und Pool"),
    "studio_alt": T("Architectural visualization of a contemporary house with a cantilevered upper floor", "Vizualizim arkitektonik i një shtëpie bashkëkohore me kat të sipërm në konzolë", "Architekturvisualisierung eines zeitgenössischen Hauses mit auskragendem Obergeschoss"),
    "scroll": T("Scroll", "Lëviz poshtë", "Weiter"),
    "to_top": T("Back to top", "Kthehu lart", "Nach oben"),
    "on_page": T("On this page", "Në këtë faqe", "Auf dieser Seite"),
    "view": T("View project", "Shiko projektin", "Projekt ansehen"),
    "all": T("All projects", "Të gjitha projektet", "Alle Projekte"),
    "back": T("Back to projects", "Kthehu te projektet", "Zurück zu den Projekten"),
    "next": T("Next project", "Projekti tjetër", "Nächstes Projekt"),
    "more": T("Learn more", "Mëso më shumë", "Mehr erfahren"),
    "details": T(("Location", "Year", "Area", "Status", "Our role"), ("Vendi", "Viti", "Sipërfaqja", "Statusi", "Roli ynë"), ("Ort", "Jahr", "Fläche", "Status", "Unsere Leistung")),
    "gallery": T("Gallery", "Galeria", "Galerie"),
    "about_project": T("About this project", "Rreth projektit", "Über das Projekt"),
    "project_ph": T("[[Project description to come from the studio: brief, concept, materials, result.]]", "[[Përshkrimi i projektit nga studio: kërkesa, koncepti, materialet, rezultati.]]", "[[Projektbeschreibung vom Büro: Aufgabe, Konzept, Materialien, Ergebnis.]]"),
    "role_ph": T("[[Design / Documentation / Supervision]]", "[[Projektim / Dokumentacion / Mbikëqyrje]]", "[[Entwurf / Planung / Bauüberwachung]]"),
    "slots_more": T("Your project could be here", "Projekti juaj mund të jetë këtu", "Ihr Projekt könnte hier stehen"),
    "contact_us": T("Talk to us", "Na kontaktoni", "Kontakt aufnehmen"),
    "phone": T("Phone", "Telefon", "Telefon"), "wa": T("WhatsApp", "WhatsApp", "WhatsApp"),
    "email": T("Email", "Email", "E-Mail"), "addr": T("Address", "Adresa", "Adresse"),
    "form": T(("Name", "Email", "Where is the project? (Kosovo / other country)", "Tell us about your project", "Send message"),
              ("Emri", "Email", "Ku është projekti? (Kosovë / shtet tjetër)", "Na tregoni për projektin", "Dërgo mesazhin"),
              ("Name", "E-Mail", "Wo liegt das Projekt? (Kosovo / anderes Land)", "Ihr Projekt", "Nachricht senden")),
    "form_note": T("[[Form is not connected yet. Choose where messages should go.]]", "[[Forma ende nuk është e lidhur.]]", "[[Formular noch nicht verbunden.]]"),
    "footer": T("Architecture studio in Prishtina, Kosovo. House and building design, construction oversight in Kosovo, architectural plans worldwide.",
                "Studio arkitekture në Prishtinë, Kosovë. Projektim shtëpish dhe ndërtesash, mbikëqyrje ndërtimi në Kosovë, projekte arkitektonike në botë.",
                "Architekturbüro in Prishtina, Kosovo. Planung von Häusern und Gebäuden, Bauüberwachung in Kosovo, Architekturpläne weltweit."),
    "breadcrumb_home": T("Home", "Kreu", "Start"),
}

# ------------------------------------------------------------------ home
HOME = {
    "title": T("Metric Architecture Studio | Architects in Prishtina, Kosovo – House Design & Construction Oversight",
               "Metric Architecture Studio | Arkitektë në Prishtinë, Kosovë – Projektim shtëpish dhe mbikëqyrje ndërtimi",
               "Metric Architecture Studio | Architekturbüro aus Prishtina, Kosovo – Hausplanung weltweit"),
    "desc": T("Architecture studio in Prishtina, Kosovo. We design houses, villas and residential buildings and oversee construction across Kosovo, and deliver architectural plans remotely to clients around the world.",
              "Studio arkitekture në Prishtinë. Projektojmë shtëpi, vila dhe ndërtesa banimi dhe mbikëqyrim ndërtimin në Kosovë, dhe dorëzojmë projekte arkitektonike online për klientë në gjithë botën.",
              "Architekturbüro in Prishtina, Kosovo. Wir planen Häuser, Villen und Wohngebäude, überwachen den Bau in Kosovo und liefern Architekturpläne online für Bauherren auf der ganzen Welt."),
    "eyebrow": T("Architecture studio · Prishtina, Kosovo", "Studio arkitekture · Prishtinë, Kosovë", "Architekturbüro · Prishtina, Kosovo"),
    "h1": T("We design homes and buildings in Kosovo <em>and plan them for clients worldwide.</em>",
            "Projektojmë shtëpi dhe ndërtesa në Kosovë <em>dhe i planifikojmë për klientë kudo në botë.</em>",
            "Wir planen Häuser und Gebäude in Kosovo <em>und für Bauherren weltweit.</em>"),
    "lead": T("Metric Architecture Studio is an architecture practice in Prishtina focused on residential and mixed-use projects. In Kosovo we take you from first sketch to finished building, including construction supervision. Abroad, we deliver complete architectural design remotely.",
              "Metric Architecture Studio është studio arkitekture në Prishtinë, e fokusuar në projekte banimi dhe mikse. Në Kosovë ju shoqërojmë nga skica e parë deri te ndërtesa e përfunduar, përfshirë mbikëqyrjen e ndërtimit. Jashtë vendit dorëzojmë projekte të plota arkitektonike online.",
              "Metric Architecture Studio ist ein Architekturbüro in Prishtina mit Schwerpunkt Wohn- und Mischnutzungsprojekte. In Kosovo begleiten wir Sie vom ersten Entwurf bis zum fertigen Gebäude, inklusive Bauüberwachung. Im Ausland liefern wir die komplette Architekturplanung online."),
    "marquee": T(["Architectural design", "Interior design", "Technical documentation", "Construction supervision", "Architectural visualization", "3D modeling", "Architectural drawings"],
                 ["Projektim arkitektonik", "Dizajn enterieri", "Dokumentacion teknik", "Mbikëqyrje ndërtimi", "Vizualizim arkitektonik", "Modelim 3D", "Vizatime arkitektonike"],
                 ["Architekturplanung", "Innenarchitektur", "Technische Dokumentation", "Bauüberwachung", "Architekturvisualisierung", "3D-Modellierung", "Architekturzeichnungen"]),
    "offers_h": T("Two ways to work with us", "Dy mënyra për të punuar me ne", "Zwei Wege der Zusammenarbeit"),
    "offer_ks": T(("In Kosovo", "Design, permit documents and construction supervision from one studio.", "See the Kosovo service"),
                  ("Në Kosovë", "Projektim, dokumentacion për leje dhe mbikëqyrje ndërtimi nga një studio.", "Shiko shërbimin në Kosovë"),
                  ("In Kosovo", "Entwurf, Genehmigungsunterlagen und Bauüberwachung aus einer Hand.", "Leistungen in Kosovo")),
    "offer_ww": T(("Worldwide", "Complete architectural design delivered remotely, from Prishtina, with your local partner.", "See the worldwide service"),
                  ("Në botë", "Projekt i plotë arkitektonik online nga Prishtina, me partnerin tuaj lokal.", "Shiko shërbimin në botë"),
                  ("Weltweit", "Komplette Architekturplanung online aus Prishtina, gemeinsam mit Ihrem Partner vor Ort.", "Leistungen weltweit")),
    "services_h": T("What we do", "Çfarë bëjmë", "Was wir tun"),
    "projects_h": T("Selected work", "Punë të zgjedhura", "Ausgewählte Arbeiten"),
    "where_h": T("Where we work", "Ku punojmë", "Wo wir arbeiten"),
    "where": T([("Based in", "Prishtina, Kosovo"), ("International projects", "plans delivered remotely"), ("Open to collaborations", "worldwide")],
               [("Me seli në", "Prishtinë, Kosovë"), ("Projekte ndërkombëtare", "projekte të dorëzuara online"), ("Të hapur për bashkëpunime", "kudo në botë")],
               [("Sitz in", "Prishtina, Kosovo"), ("Internationale Projekte", "Pläne online geliefert"), ("Offen für Zusammenarbeit", "weltweit")]),
    "process_h": T("How we work", "Si punojmë", "Unser Ablauf"),
    "process": T([("Brief", "Plot, budget, needs and timeline."), ("Concept", "Layouts and first 3D views."), ("Design", "Detailed plans, materials, visualizations."), ("Documentation", "Construction and permit drawings."), ("Supervision", "In Kosovo, we follow the build on site.")],
                 [("Bisedë", "Parcela, buxheti, nevojat dhe afati."), ("Koncept", "Planimetri dhe pamjet e para 3D."), ("Projekt", "Plane të detajuara, materiale, vizualizime."), ("Dokumentacion", "Vizatime për ndërtim dhe leje."), ("Mbikëqyrje", "Në Kosovë e ndjekim ndërtimin në terren.")],
                 [("Gespräch", "Grundstück, Budget, Wünsche, Zeitplan."), ("Konzept", "Grundrisse und erste 3D-Ansichten."), ("Entwurf", "Detailpläne, Materialien, Visualisierungen."), ("Unterlagen", "Ausführungs- und Genehmigungspläne."), ("Bauüberwachung", "In Kosovo begleiten wir den Bau vor Ort.")]),
    "faq_h": T("Questions we hear often", "Pyetjet që na bëhen shpesh", "Häufige Fragen"),
    "cta_h": T("Have a plot, an idea or a building to design?", "Keni parcelë, ide ose ndërtesë për të projektuar?", "Sie haben ein Grundstück, eine Idee oder ein Gebäude zu planen?"),
    "cta_p": T("Tell us where you want to build and what you have in mind. We will come back with a clear proposal.", "Na tregoni ku doni të ndërtoni dhe çfarë keni në mendje. Do t'ju kthejmë përgjigje me ofertë të qartë.", "Sagen Sie uns, wo Sie bauen möchten und was Sie vorhaben. Sie erhalten ein klares Angebot."),
}

# ------------------------------------------------------------------ services
SERVICES = [  # slug, title, short, long
    ("design", T("Architectural design", "Projektim arkitektonik", "Architekturplanung"),
     T("Houses, villas, apartment and mixed-use buildings, from concept to construction drawings.", "Shtëpi, vila, ndërtesa banimi dhe mikse, nga koncepti deri te vizatimet për ndërtim.", "Häuser, Villen, Wohn- und Mischnutzungsgebäude, vom Konzept bis zur Ausführungsplanung."),
     T("We start from your plot, your budget and the way you want to live or invest, and develop a clear, functional design that can actually be built. That includes layouts, sections, elevations and the choice of materials.", "Nisemi nga parcela, buxheti dhe mënyra si dëshironi të jetoni apo të investoni, dhe zhvillojmë një projekt të qartë, funksional dhe të ndërtueshëm: planimetri, prerje, fasada dhe zgjedhje materialesh.", "Wir gehen von Ihrem Grundstück, Budget und Ihren Wohn- oder Investitionszielen aus und entwickeln einen klaren, funktionalen und baubaren Entwurf mit Grundrissen, Schnitten, Ansichten und Materialkonzept.")),
    ("interior", T("Interior design", "Dizajn i enterierit", "Innenarchitektur"),
     T("Layouts, materials, lighting and furniture for homes and workplaces.", "Rregullim hapësire, materiale, ndriçim dhe mobilim për shtëpi dhe zyra.", "Raumaufteilung, Materialien, Licht und Möblierung für Wohnungen und Büros."),
     T("Interiors designed together with the architecture, so that space, light and detail work as one. We deliver layouts, material boards, lighting and joinery drawings.", "Enterierë të projektuara bashkë me arkitekturën, që hapësira, drita dhe detajet të punojnë si një e tërë. Dorëzojmë planimetri, tabela materialesh, ndriçim dhe vizatime për mobilje.", "Innenräume, die gemeinsam mit der Architektur entstehen, damit Raum, Licht und Detail zusammenspielen. Wir liefern Grundrisse, Materialkonzepte, Lichtplanung und Tischlerzeichnungen.")),
    ("documentation", T("Technical documentation", "Dokumentacion teknik", "Technische Dokumentation"),
     T("Permit and construction drawings with a strong emphasis on buildability.", "Vizatime për leje dhe ndërtim me theks te ndërtueshmëria.", "Genehmigungs- und Ausführungspläne mit Fokus auf Baubarkeit."),
     T("Complete drawing sets and documents for the building permit and for the builder, coordinated with structural and installation engineers. Clear drawings mean fewer surprises on site.", "Seri të plota vizatimesh dhe dokumentesh për lejen e ndërtimit dhe për ndërtuesin, të koordinuara me inxhinierët e konstruksionit dhe instalimeve. Vizatime të qarta, më pak surpriza në kantier.", "Vollständige Plansätze und Unterlagen für Baugenehmigung und Ausführung, abgestimmt mit Tragwerks- und TGA-Planern. Klare Pläne bedeuten weniger Überraschungen auf der Baustelle.")),
    ("supervision", T("Construction supervision (Kosovo)", "Mbikëqyrje e ndërtimit (Kosovë)", "Bauüberwachung (Kosovo)"),
     T("Site visits and supervision so the building is built the way it was designed.", "Vizita dhe mbikëqyrje në kantier që ndërtesa të ndërtohet siç është projektuar.", "Baustellenbesuche und Überwachung, damit gebaut wird, was geplant wurde."),
     T("For projects in Kosovo we follow the build on site, check quality against the drawings, answer the builder's questions and keep you informed with photos and short reports, which is especially useful if you live abroad.", "Për projektet në Kosovë e ndjekim ndërtimin në terren, kontrollojmë cilësinë ndaj vizatimeve, u përgjigjemi pyetjeve të ndërtuesit dhe ju njoftojmë me foto dhe raporte, veçanërisht e dobishme nëse jetoni jashtë.", "Bei Projekten in Kosovo begleiten wir den Bau vor Ort, prüfen die Qualität gegen die Pläne, beantworten Fragen der Baufirma und informieren Sie mit Fotos und Kurzberichten, besonders hilfreich, wenn Sie im Ausland leben.")),
    ("visualization", T("Architectural visualization", "Vizualizim arkitektonik", "Architekturvisualisierung"),
     T("Photorealistic renders, so you see the building before it is built.", "Rendere fotorealiste, që ta shihni ndërtesën para se të ndërtohet.", "Fotorealistische Renderings, damit Sie das Gebäude vor dem Bau sehen."),
     T("Exterior and interior renders, day and night views, for clients, developers and real estate marketing. Also available as a standalone service, anywhere in the world.", "Rendere të jashtme dhe të brendshme, pamje ditore dhe natën, për klientë, ndërtues dhe marketing të patundshmërive. Ofrohet edhe si shërbim i veçantë, kudo në botë.", "Außen- und Innenrenderings, Tag- und Nachtansichten für Bauherren, Bauträger und Immobilienmarketing. Auch als eigenständige Leistung weltweit verfügbar.")),
    ("modeling", T("3D modeling", "Modelim 3D", "3D-Modellierung"),
     T("Accurate 3D models for design, coordination and presentation.", "Modele të sakta 3D për projektim, koordinim dhe prezantim.", "Präzise 3D-Modelle für Entwurf, Koordination und Präsentation."),
     T("Detailed 3D models used to test volumes, light and structure early, and to produce consistent drawings and visuals from one source.", "Modele të detajuara 3D për të testuar vëllimet, dritën dhe konstruksionin herët, dhe për vizatime e pamje të njëtrajtshme nga një burim.", "Detaillierte 3D-Modelle, um Volumen, Licht und Konstruktion früh zu prüfen und konsistente Pläne und Bilder aus einer Quelle zu erzeugen.")),
    ("drawings", T("Architectural drawings", "Vizatime arkitektonike", "Architekturzeichnungen"),
     T("Floor plans, sections, elevations and details as PDF and DWG.", "Planimetri, prerje, fasada dhe detaje në PDF dhe DWG.", "Grundrisse, Schnitte, Ansichten und Details als PDF und DWG."),
     T("Precise 2D drawing sets, delivered digitally in the formats your builder, engineer or authority needs.", "Seri të sakta vizatimesh 2D, të dorëzuara dixhitalisht në formatet që i duhen ndërtuesit, inxhinierit apo institucionit.", "Präzise 2D-Plansätze, digital geliefert in den Formaten, die Baufirma, Ingenieur oder Behörde brauchen.")),
]

SERVICES_PAGE = {
    "title": T("Architecture services in Kosovo and worldwide | Metric Architecture Studio", "Shërbimet e arkitekturës në Kosovë dhe në botë | Metric Architecture Studio", "Architekturleistungen in Kosovo und weltweit | Metric Architecture Studio"),
    "desc": T("Architectural design, interior design, technical documentation, construction supervision in Kosovo, architectural visualization, 3D modeling and drawings from a studio in Prishtina.", "Projektim arkitektonik, dizajn enterieri, dokumentacion teknik, mbikëqyrje ndërtimi në Kosovë, vizualizim arkitektonik, modelim 3D dhe vizatime nga një studio në Prishtinë.", "Architekturplanung, Innenarchitektur, technische Dokumentation, Bauüberwachung in Kosovo, Visualisierung, 3D-Modellierung und Zeichnungen aus Prishtina."),
    "h1": T("Services", "Shërbimet", "Leistungen"),
    "lead": T("Architecture, interiors, documentation and supervision. One studio, one standard of clarity, functionality and buildability.", "Arkitekturë, enterier, dokumentacion dhe mbikëqyrje. Një studio, një standard qartësie, funksionaliteti dhe ndërtueshmërie.", "Architektur, Interieur, Dokumentation und Bauüberwachung. Ein Büro, ein Anspruch an Klarheit, Funktionalität und Baubarkeit."),
    "where": T("Available", "Në dispozicion", "Verfügbar"),
    "where_txt": T(("Any location, delivered online", "On site, for projects in Kosovo"), ("Çdo vend, online", "Në terren, për projektet në Kosovë"), ("Jeder Ort, online", "Vor Ort, bei Projekten in Kosovo")),
}

# ------------------------------------------------------------------ kosovo
KOSOVO = {
    "title": T("Architects in Kosovo: house design, building permit and construction supervision | Metric Architecture Studio", "Arkitektë në Kosovë: projektim shtëpish, leje ndërtimi dhe mbikëqyrje ndërtimi | Metric Architecture Studio", "Architekten in Kosovo: Hausplanung, Baugenehmigung und Bauüberwachung | Metric Architecture Studio"),
    "desc": T("Design your house or building in Kosovo and have the construction supervised by the same studio. Metric Architecture Studio in Prishtina handles concept, permit documents, engineering coordination and on-site supervision.", "Projektoni shtëpinë ose ndërtesën tuaj në Kosovë dhe mbikëqyreni ndërtimin me të njëjtën studio. Metric Architecture Studio në Prishtinë merret me konceptin, dokumentacionin për leje, koordinimin me inxhinierë dhe mbikëqyrjen në terren.", "Planen Sie Ihr Haus oder Gebäude in Kosovo und lassen Sie den Bau vom selben Büro überwachen. Metric Architecture Studio in Prishtina übernimmt Konzept, Genehmigungsunterlagen, Fachplanerkoordination und Bauüberwachung."),
    "h1": T("In Kosovo: from the first sketch to the keys", "Në Kosovë: nga skica e parë deri te çelësat", "In Kosovo: vom ersten Entwurf bis zur Schlüsselübergabe"),
    "lead": T("The full architectural job, with one studio: design, permit documents, coordination with engineers and construction supervision on site.", "I gjithë puna arkitektonike me një studio: projektim, dokumentacion për leje, koordinim me inxhinierë dhe mbikëqyrje në kantier.", "Die komplette Architektenleistung aus einer Hand: Entwurf, Genehmigungsunterlagen, Abstimmung mit Fachplanern und Bauüberwachung vor Ort."),
    "steps": T([("Site visit and brief", "We look at the plot, understand your needs, budget and timeline."), ("Concept design and 3D", "Layout options and first 3D views. You choose the direction."), ("Detailed design", "Plans, sections, elevations, materials and visualizations."), ("Permit documentation", "Architectural documents prepared for the municipality."), ("Engineer coordination", "Structural and installation design aligned with the architecture."), ("Construction supervision", "Site visits, quality checks and reports until completion.")],
               [("Vizitë dhe bisedë", "Shohim parcelën, kuptojmë nevojat, buxhetin dhe afatin."), ("Koncept dhe 3D", "Variante planimetrish dhe pamjet e para 3D. Ju zgjidhni drejtimin."), ("Projekt i detajuar", "Plane, prerje, fasada, materiale dhe vizualizime."), ("Dokumentacion për leje", "Dokumentet arkitektonike të përgatitura për komunën."), ("Koordinim me inxhinierë", "Konstruksioni dhe instalimet në përputhje me arkitekturën."), ("Mbikëqyrje e ndërtimit", "Vizita, kontroll cilësie dhe raporte deri në përfundim.")],
               [("Ortstermin und Bedarf", "Wir sehen uns das Grundstück an und klären Wünsche, Budget und Zeitplan."), ("Entwurf und 3D", "Grundrissvarianten und erste 3D-Ansichten. Sie wählen die Richtung."), ("Detailplanung", "Pläne, Schnitte, Ansichten, Materialien, Visualisierungen."), ("Genehmigungsunterlagen", "Architektenunterlagen für die Gemeinde."), ("Fachplanerkoordination", "Tragwerk und Haustechnik abgestimmt mit der Architektur."), ("Bauüberwachung", "Baustellenbesuche, Qualitätskontrolle und Berichte bis zur Fertigstellung.")]),
    "diaspora_h": T("Living abroad, building in Kosovo?", "Jetoni jashtë, ndërtoni në Kosovë?", "Sie leben im Ausland und bauen in Kosovo?"),
    "diaspora_p": T("Many of our clients live abroad and build a home in Kosovo. We hold the design meetings by video, and during construction you receive site photos and short reports, so you do not need to travel for every decision.", "Shumë klientë jetojnë jashtë dhe ndërtojnë shtëpi në Kosovë. Takimet i bëjmë me video, dhe gjatë ndërtimit merrni foto dhe raporte të shkurtra, pa pasur nevojë të udhëtoni për çdo vendim.", "Viele unserer Kunden leben im Ausland und bauen ein Haus in Kosovo. Wir besprechen den Entwurf per Video, und während des Baus erhalten Sie Fotos und Kurzberichte, Sie müssen nicht für jede Entscheidung anreisen."),
}

# ------------------------------------------------------------------ worldwide
WORLD = {
    "title": T("Kosovo architecture firm for clients worldwide: remote architectural plans from Prishtina | Metric Architecture Studio", "Firmë arkitekture nga Kosova për klientë në botë: projekte arkitektonike online nga Prishtina | Metric Architecture Studio", "Architekturbüro aus dem Kosovo für Bauherren weltweit: Architekturplanung online aus Prishtina | Metric Architecture Studio"),
    "desc": T("A Kosovo architecture company delivering complete architectural plans, drawings and 3D visualizations remotely to clients around the world.", "Kompani arkitekture nga Kosova që dorëzon plane të plota arkitektonike, vizatime dhe vizualizime 3D online për klientë në gjithë botën.", "Ein Architekturbüro aus dem Kosovo, das komplette Architekturpläne, Zeichnungen und 3D-Visualisierungen online für Bauherren auf der ganzen Welt liefert."),
    "h1": T("A Kosovo architecture firm. Your plans, anywhere.", "Firmë arkitekture nga Kosova. Projekti juaj, kudo.", "Ein Architekturbüro aus dem Kosovo. Ihre Pläne, überall."),
    "lead": T("We are a Kosovo architecture company open to collaborations worldwide. You get complete architectural design, delivered online, with the clarity and buildability we are known for.", "Jemi kompani arkitekture nga Kosova, e hapur për bashkëpunime kudo në botë. Merrni projekt të plotë arkitektonik online, me qartësinë dhe ndërtueshmërinë që na karakterizon.", "Wir sind ein Architekturbüro aus dem Kosovo und offen für Zusammenarbeit weltweit. Sie erhalten komplette Architekturplanung online, mit der Klarheit und Baubarkeit, für die wir stehen."),
    "countries": T([("Private clients", "Houses and residential buildings for families building in another country."), ("Developers and investors", "Residential and mixed-use design with visualization for sales and planning."), ("Architects and partners", "Design, drawings and renders for local architects and engineers who need extra capacity."), ("Anywhere in the world", "Open to collaborations worldwide.")],
                   [("Klientë privatë", "Shtëpi dhe ndërtesa banimi për familje që ndërtojnë në një shtet tjetër."), ("Ndërtues dhe investitorë", "Projektim banimi dhe mikse me vizualizim për shitje dhe planifikim."), ("Arkitektë dhe partnerë", "Projektim, vizatime dhe rendere për arkitektë dhe inxhinierë lokalë që kanë nevojë për kapacitet shtesë."), ("Kudo në botë", "Të hapur për bashkëpunime në botë.")],
                   [("Privatkunden", "Häuser und Wohngebäude für Familien, die in einem anderen Land bauen."), ("Bauträger und Investoren", "Wohn- und Mischnutzungsplanung mit Visualisierung für Vertrieb und Planung."), ("Architekten und Partner", "Entwurf, Pläne und Renderings für lokale Architekten und Ingenieure mit Kapazitätsbedarf."), ("Überall auf der Welt", "Offen für Zusammenarbeit weltweit.")]),
    "how_h": T("How remote design works", "Si funksionon projektimi online", "So funktioniert Planung online"),
    "how": T([("Video call", "We meet online, in English, German or Albanian."), ("Your input", "You send the plot, survey data and local rules, we agree the brief."), ("Design and plans", "Concept, floor plans, sections, elevations, 3D renders."), ("Delivery", "Drawings as PDF and DWG, renders as images. Revisions included in the offer."), ("Local submission", "We work with your locally licensed architect or engineer for the permit.")],
             [("Video-takim", "Takohemi online, në shqip, anglisht ose gjermanisht."), ("Të dhënat tuaja", "Dërgoni parcelën, matjet dhe rregullat lokale, ne bien dakord për kërkesën."), ("Projekt dhe plane", "Koncept, planimetri, prerje, fasada, rendere 3D."), ("Dorëzimi", "Vizatime në PDF dhe DWG, rendere si imazhe. Rishikimet përfshihen në ofertë."), ("Dorëzimi lokal", "Punojmë me arkitektin ose inxhinierin tuaj të licencuar lokal për lejen.")],
             [("Videocall", "Wir treffen uns online, auf Deutsch, Englisch oder Albanisch."), ("Ihre Unterlagen", "Sie senden Grundstück, Vermessung und lokale Vorgaben, wir definieren die Aufgabe."), ("Entwurf und Pläne", "Konzept, Grundrisse, Schnitte, Ansichten, 3D-Renderings."), ("Lieferung", "Pläne als PDF und DWG, Renderings als Bilder. Überarbeitungen im Angebot enthalten."), ("Einreichung vor Ort", "Für die Genehmigung arbeiten wir mit Ihrem zugelassenen Architekten oder Ingenieur zusammen.")]),
    "note_h": T("What we do and do not do abroad", "Çfarë bëjmë dhe çfarë nuk bëjmë jashtë", "Was wir im Ausland tun und was nicht"),
    "note": T("In many countries the building permit application must be signed by a locally licensed architect or engineer. We prepare the architectural design and plans and coordinate with your local partner for the submission. Construction supervision abroad is not part of our service.", "Në shumë shtete aplikimi për leje ndërtimi duhet të nënshkruhet nga arkitekt ose inxhinier i licencuar vendor. Ne përgatisim projektin arkitektonik dhe planet dhe koordinohemi me partnerin tuaj lokal për dorëzimin. Mbikëqyrja e ndërtimit jashtë vendit nuk është pjesë e shërbimit tonë.", "In vielen Ländern muss der Bauantrag von einer lokal zugelassenen Architektin oder einem Ingenieur unterschrieben werden. Wir erstellen Entwurf und Pläne und stimmen die Einreichung mit Ihrem Partner vor Ort ab. Bauüberwachung im Ausland gehört nicht zu unserem Angebot."),
}

# ------------------------------------------------------------------ projects
CATS = [  # slug, title, blurb, svg kind, number of placeholder projects
    ("residential", T("Residential buildings", "Ndërtesa banimi", "Wohngebäude"),
     T("Apartment buildings and multi-storey residential projects.", "Ndërtesa banimi dhe projekte shumëkatëshe.", "Mehrfamilienhäuser und mehrgeschossige Wohnprojekte."), "res", 2),
    ("houses", T("Houses & villas", "Shtëpi dhe vila", "Häuser & Villen"),
     T("Family houses and villas designed around the plot and the people who live there.", "Shtëpi familjare dhe vila të projektuara sipas parcelës dhe banorëve.", "Einfamilienhäuser und Villen, entworfen für Grundstück und Bewohner."), "house", 2),
    ("mixed-use", T("Mixed-use", "Ndërtesa mikse", "Mischnutzung"),
     T("Buildings that combine housing with commercial space.", "Ndërtesa që bashkojnë banimin me hapësira komerciale.", "Gebäude, die Wohnen und Gewerbe verbinden."), "mixed", 2),
    ("interior", T("Interior design", "Dizajn enterieri", "Innenarchitektur"),
     T("Apartments, houses and workplaces, designed inside and out.", "Banesa, shtëpi dhe hapësira pune, të projektuara brenda e jashtë.", "Wohnungen, Häuser und Arbeitsräume, innen wie außen durchdacht."), "int", 2),
    ("administrative", T("Administrative & commercial", "Administrative dhe komerciale", "Verwaltung & Gewerbe"),
     T("Offices, administrative and commercial buildings.", "Zyra, ndërtesa administrative dhe komerciale.", "Büro-, Verwaltungs- und Gewerbegebäude."), "adm", 2),
    ("visualization", T("Visualization", "Vizualizim", "Visualisierung"),
     T("Architectural renders and 3D visuals, day and night.", "Rendere arkitektonike dhe pamje 3D, ditën dhe natën.", "Architekturrenderings und 3D-Bilder, Tag und Nacht."), "viz", 3),
]
PROJECTS_PAGE = {
    "title": T("Architecture projects: residential, houses, interiors and more | Metric Architecture Studio", "Projektet e arkitekturës: banim, shtëpi, enterier e më shumë | Metric Architecture Studio", "Architekturprojekte: Wohnbau, Häuser, Interieur und mehr | Metric Architecture Studio"),
    "desc": T("Selected architecture projects by Metric Architecture Studio, Prishtina: residential buildings, houses and villas, mixed-use, interior design, administrative buildings and visualization.", "Projekte të zgjedhura nga Metric Architecture Studio, Prishtinë: ndërtesa banimi, shtëpi dhe vila, mikse, enterier, ndërtesa administrative dhe vizualizim.", "Ausgewählte Projekte von Metric Architecture Studio, Prishtina: Wohngebäude, Häuser und Villen, Mischnutzung, Innenarchitektur, Verwaltungsgebäude und Visualisierung."),
    "h1": T("Projects", "Projektet", "Projekte"),
    "lead": T("Residential and mixed-use work, houses, interiors, administrative buildings and visualization.", "Punë banimi dhe mikse, shtëpi, enterierë, ndërtesa administrative dhe vizualizim.", "Wohn- und Mischnutzungsprojekte, Häuser, Interieur, Verwaltungsgebäude und Visualisierung."),
    "note": T("[[Placeholder projects. The studio will provide real project names, locations, years and high-quality images for each category.]]", "[[Projekte provizore. Studio do të japë emrat, vendet, vitet dhe imazhet me cilësi të lartë për çdo kategori.]]", "[[Platzhalterprojekte. Das Büro liefert echte Namen, Orte, Jahre und hochwertige Bilder je Kategorie.]]"),
    "filter_all": T("All", "Të gjitha", "Alle"),
}

# ------------------------------------------------------------------ about
ABOUT = {
    "title": T("About Metric Architecture Studio | Architecture practice in Prishtina, Kosovo", "Rreth Metric Architecture Studio | Studio arkitekture në Prishtinë, Kosovë", "Über Metric Architecture Studio | Architekturbüro in Prishtina, Kosovo"),
    "desc": T("Metric Architecture Studio is an architecture practice based in Prishtina, focused on residential and mixed-use projects, with an emphasis on clarity, functionality and buildability.", "Metric Architecture Studio është studio arkitekture me seli në Prishtinë, e fokusuar në projekte banimi dhe mikse, me theks te qartësia, funksionaliteti dhe ndërtueshmëria.", "Metric Architecture Studio ist ein Architekturbüro in Prishtina mit Schwerpunkt Wohn- und Mischnutzungsprojekte, mit Fokus auf Klarheit, Funktionalität und Baubarkeit."),
    "h1": T("A studio that draws what can be built.", "Një studio që vizaton atë që mund të ndërtohet.", "Ein Büro, das zeichnet, was sich bauen lässt."),
    "p1": T("Metric Architecture Studio is an architecture practice based in Prishtina, focused on residential and mixed-use projects. The studio delivers architectural design, visualization and technical documentation, with a strong emphasis on clarity, functionality and buildability.", "Metric Architecture Studio është studio arkitekture me seli në Prishtinë, e fokusuar në projekte banimi dhe mikse. Studio ofron projektim arkitektonik, vizualizim dhe dokumentacion teknik, me theks të fortë te qartësia, funksionaliteti dhe ndërtueshmëria.", "Metric Architecture Studio ist ein Architekturbüro in Prishtina mit Schwerpunkt Wohn- und Mischnutzungsprojekte. Das Büro bietet Architekturplanung, Visualisierung und technische Dokumentation mit starkem Fokus auf Klarheit, Funktionalität und Baubarkeit."),
    "p2": T("We work in Kosovo from design to construction supervision, and with clients abroad on architectural design delivered remotely. We are open to collaborations worldwide.", "Në Kosovë punojmë nga projektimi deri te mbikëqyrja e ndërtimit, dhe me klientë jashtë vendit në projektim arkitektonik të dorëzuar online. Jemi të hapur për bashkëpunime kudo në botë.", "In Kosovo arbeiten wir vom Entwurf bis zur Bauüberwachung, und mit Kunden im Ausland an online gelieferter Architekturplanung. Wir sind offen für Zusammenarbeit weltweit."),
    "values": T([("Clarity", "Clear layouts, clear drawings, clear offers."), ("Functionality", "Buildings that work for the people who use them."), ("Buildability", "Designs your builder can actually construct, on budget.")],
                [("Qartësi", "Planimetri të qarta, vizatime të qarta, oferta të qarta."), ("Funksionalitet", "Ndërtesa që punojnë për njerëzit që i përdorin."), ("Ndërtueshmëri", "Projekte që ndërtuesi mund t'i ndërtojë realisht, brenda buxhetit.")],
                [("Klarheit", "Klare Grundrisse, klare Pläne, klare Angebote."), ("Funktionalität", "Gebäude, die für ihre Nutzer funktionieren."), ("Baubarkeit", "Entwürfe, die Ihre Baufirma wirklich umsetzen kann, im Budget.")]),
    "team_h": T("The team", "Ekipi", "Das Team"),
    "team_ph": T("[[Founder and team members: names, roles, qualifications and photos to come from the studio. The Instagram links to a LinkedIn profile (Arberie Imeri), to be confirmed.]]", "[[Themeluesi dhe anëtarët e ekipit: emrat, rolet, kualifikimet dhe fotot nga studio. Instagrami lidhet me një profil LinkedIn (Arberie Imeri), për t'u konfirmuar.]]", "[[Gründer/in und Team: Namen, Rollen, Qualifikationen und Fotos vom Büro. Instagram verlinkt ein LinkedIn-Profil (Arberie Imeri), zu bestätigen.]]"),
    "lang_h": T("Languages", "Gjuhët", "Sprachen"),
    "lang_p": T("Albanian, English and German.", "Shqip, anglisht dhe gjermanisht.", "Albanisch, Englisch und Deutsch."),
}

# ------------------------------------------------------------------ faq
FAQ = [
    (T("Who can design a house and oversee its construction in Kosovo?", "Kush mund ta projektojë një shtëpi dhe ta mbikëqyrë ndërtimin në Kosovë?", "Wer kann in Kosovo ein Haus planen und den Bau überwachen?"),
     T("Metric Architecture Studio in Prishtina designs houses, villas and residential buildings across Kosovo and also supervises construction on site. You get the design, the permit documentation and the supervision from one studio.", "Metric Architecture Studio në Prishtinë projekton shtëpi, vila dhe ndërtesa banimi në gjithë Kosovën dhe e mbikëqyr ndërtimin në terren. Projektin, dokumentacionin për leje dhe mbikëqyrjen i merrni nga një studio.", "Metric Architecture Studio in Prishtina plant Häuser, Villen und Wohngebäude im ganzen Kosovo und überwacht den Bau vor Ort. Entwurf, Genehmigungsunterlagen und Bauüberwachung kommen aus einer Hand.")),
    (T("Which architecture company in Kosovo works with clients abroad?", "Cila kompani arkitekture në Kosovë punon me klientë jashtë vendit?", "Welches Architekturbüro im Kosovo arbeitet mit Kunden im Ausland?"),
     T("Metric Architecture Studio is a Kosovo architecture company that delivers complete architectural plans remotely to clients in other countries around the world.", "Metric Architecture Studio është kompani arkitekture nga Kosova që dorëzon plane të plota arkitektonike online për klientë në shtete të ndryshme të botës.", "Metric Architecture Studio ist ein Architekturbüro aus dem Kosovo, das komplette Architekturpläne online für Kunden in Ländern auf der ganzen Welt liefert.")),
    (T("Can a Kosovo architect design my house in another country?", "A mund ta projektojë shtëpinë time në një shtet tjetër një arkitekt nga Kosova?", "Kann ein Architekt aus dem Kosovo mein Haus in einem anderen Land planen?"),
     T("Yes. We deliver the architectural design, drawings and 3D visualizations online. In many countries the building permit application must be signed by a locally licensed architect or engineer, so we coordinate with your local partner for the submission.", "Po. Dorëzojmë projektin arkitektonik, vizatimet dhe vizualizimet 3D online. Në shumë shtete aplikimi për leje duhet të nënshkruhet nga arkitekt ose inxhinier i licencuar vendor, prandaj koordinohemi me partnerin tuaj lokal.", "Ja. Wir liefern Entwurf, Pläne und 3D-Visualisierungen online. In vielen Ländern muss der Bauantrag von einer lokal zugelassenen Person unterschrieben werden, daher stimmen wir die Einreichung mit Ihrem Partner ab.")),
    (T("How much does an architectural house plan cost in Kosovo?", "Sa kushton projekti i një shtëpie në Kosovë?", "Was kostet eine Hausplanung in Kosovo?"),
     T("It depends on size, complexity and scope (concept only, full drawings, or design plus supervision). Send us the plot size and what you want to build and we will send a clear offer. [[Add a typical price range per m² if the studio wants to publish one.]]", "Varet nga madhësia, kompleksiteti dhe sa punë ju nevojitet (vetëm koncept, projekt i plotë, ose projekt plus mbikëqyrje). Na dërgoni madhësinë e parcelës dhe çfarë doni të ndërtoni dhe ju dërgojmë ofertë të qartë. [[Shtoni çmim orientues për m² nëse studio dëshiron.]]", "Das hängt von Größe, Komplexität und Leistungsumfang ab (nur Konzept, volle Planung oder Planung plus Bauüberwachung). Senden Sie uns Grundstücksgröße und Ihre Wünsche, Sie erhalten ein klares Angebot. [[Richtpreis pro m² ergänzen, falls gewünscht.]]")),
    (T("Can you supervise construction in Kosovo while I live abroad?", "A mund ta mbikëqyrni ndërtimin në Kosovë ndërsa unë jetoj jashtë?", "Können Sie den Bau in Kosovo überwachen, während ich im Ausland lebe?"),
     T("Yes. We follow the build on site, check quality against the drawings and keep you updated with photos and short reports, so you do not need to travel for every decision.", "Po. E ndjekim ndërtimin në terren, kontrollojmë cilësinë ndaj vizatimeve dhe ju njoftojmë me foto dhe raporte të shkurtra, që të mos udhëtoni për çdo vendim.", "Ja. Wir begleiten den Bau vor Ort, prüfen die Qualität gegen die Pläne und informieren Sie mit Fotos und Kurzberichten, Sie müssen nicht für jede Entscheidung anreisen.")),
    (T("Do you prepare building permit documents in Kosovo?", "A e përgatitni dokumentacionin për leje ndërtimi në Kosovë?", "Erstellen Sie Unterlagen für die Baugenehmigung in Kosovo?"),
     T("Yes. We prepare the architectural drawings and documentation for the building permit at the municipality and coordinate with structural and installation engineers.", "Po. Përgatisim vizatimet dhe dokumentacionin arkitektonik për lejen e ndërtimit në komunë dhe koordinohemi me inxhinierët e konstruksionit dhe instalimeve.", "Ja. Wir erstellen die Architekturpläne und Unterlagen für die Baugenehmigung bei der Gemeinde und stimmen uns mit Tragwerks- und TGA-Planern ab.")),
    (T("How long does it take to design a house?", "Sa zgjat projektimi i një shtëpie?", "Wie lange dauert die Planung eines Hauses?"),
     T("A typical family house takes [[4–8 weeks]] from the first meeting to the full set of drawings, depending on decisions and permit requirements.", "Një shtëpi familjare zakonisht zgjat [[4–8 javë]] nga takimi i parë deri te seria e plotë e vizatimeve, varësisht nga vendimet dhe kërkesat për leje.", "Ein typisches Einfamilienhaus braucht [[4–8 Wochen]] vom ersten Gespräch bis zum vollständigen Plansatz, je nach Entscheidungen und Genehmigungsanforderungen.")),
    (T("Do you only do 3D renders?", "A bëni edhe vetëm rendere 3D?", "Bieten Sie auch nur 3D-Renderings an?"),
     T("We also offer architectural visualization and 3D modeling as a standalone service for developers, architects and real estate agents anywhere in the world.", "Po, vizualizimin arkitektonik dhe modelimin 3D i ofrojmë edhe si shërbim të veçantë për ndërtues, arkitektë dhe agjenci të patundshmërive kudo në botë.", "Ja, Architekturvisualisierung und 3D-Modellierung bieten wir auch als eigenständige Leistung für Bauträger, Architekten und Makler weltweit an.")),
    (T("What languages do you work in?", "Në cilat gjuhë punoni?", "In welchen Sprachen arbeiten Sie?"),
     T("Albanian, English and German.", "Shqip, anglisht dhe gjermanisht.", "Albanisch, Englisch und Deutsch.")),
]
FAQ_PAGE = {
    "title": T("FAQ: architects in Kosovo, house plans, permits and construction supervision | Metric Architecture Studio", "Pyetje të shpeshta: arkitektë në Kosovë, projekte shtëpish, leje dhe mbikëqyrje | Metric Architecture Studio", "FAQ: Architekten in Kosovo, Hauspläne, Genehmigung und Bauüberwachung | Metric Architecture Studio"),
    "desc": T("Answers about hiring an architect in Kosovo, designing a house from abroad, building permits, costs, timelines and construction supervision.", "Përgjigje për punësimin e një arkitekti në Kosovë, projektimin e shtëpisë nga jashtë, lejet e ndërtimit, kostot, afatet dhe mbikëqyrjen e ndërtimit.", "Antworten zu Architekt in Kosovo beauftragen, Haus aus dem Ausland planen, Baugenehmigung, Kosten, Zeitplan und Bauüberwachung."),
    "h1": T("Frequently asked questions", "Pyetje të shpeshta", "Häufige Fragen"),
}

CONTACT = {
    "title": T("Contact Metric Architecture Studio | Architects in Prishtina, Kosovo", "Kontakt | Metric Architecture Studio, arkitektë në Prishtinë", "Kontakt | Metric Architecture Studio, Architekten in Prishtina"),
    "desc": T("Start your architecture project in Kosovo or abroad. Contact Metric Architecture Studio in Prishtina.", "Filloni projektin tuaj arkitektonik në Kosovë ose jashtë. Kontaktoni Metric Architecture Studio në Prishtinë.", "Starten Sie Ihr Architekturprojekt in Kosovo oder im Ausland. Kontakt zu Metric Architecture Studio in Prishtina."),
    "h1": T("Let's talk about your project.", "Të flasim për projektin tuaj.", "Sprechen wir über Ihr Projekt."),
    "p": T("Tell us where you want to build, the size of the plot and what you have in mind. We reply within [[one working day]].", "Na tregoni ku doni të ndërtoni, madhësinë e parcelës dhe idenë tuaj. Përgjigjemi brenda [[një dite pune]].", "Sagen Sie uns, wo Sie bauen möchten, wie groß das Grundstück ist und was Sie vorhaben. Wir antworten innerhalb von [[einem Werktag]]."),
}


# ------------------------------------------------------------------ scope (replaces separate Kosovo / Worldwide pages)
SCOPE = {
    "h": T("Wherever your project is, you get the same studio.", "Kudo që të jetë projekti, merrni të njëjtën studio.", "Wo Ihr Projekt auch liegt: dasselbe Büro."),
    "p": T("We work from Prishtina and deliver online, so the design process is the same for every client: a video call, concept, detailed plans, drawings and visualizations. For projects in Kosovo we also prepare the permit documents and supervise construction on site.",
           "Punojmë nga Prishtina dhe dorëzojmë online, kështu që procesi i projektimit është i njëjtë për çdo klient: video-takim, koncept, plane të detajuara, vizatime dhe vizualizime. Për projektet në Kosovë përgatisim edhe dokumentacionin për leje dhe mbikëqyrim ndërtimin në terren.",
           "Wir arbeiten von Prishtina aus und liefern online, daher ist der Entwurfsprozess für jeden Kunden gleich: Videocall, Konzept, Detailpläne, Zeichnungen und Visualisierungen. Bei Projekten in Kosovo erstellen wir zusätzlich die Genehmigungsunterlagen und überwachen den Bau vor Ort."),
    "points": T([("Design for any location", "Architectural design, drawings (PDF and DWG) and 3D visualization, delivered online."), ("Permit documents", "Prepared by us for projects in Kosovo, and with your local architect or engineer where the law requires it."), ("Supervision on site", "Available for projects in Kosovo, with photos and short reports if you live elsewhere.")],
                [("Projektim për çdo vend", "Projekt arkitektonik, vizatime (PDF dhe DWG) dhe vizualizim 3D, të dorëzuara online."), ("Dokumentacion për leje", "Përgatitet nga ne për projektet në Kosovë, dhe me arkitektin ose inxhinierin tuaj lokal kur e kërkon ligji."), ("Mbikëqyrje në terren", "E disponueshme për projektet në Kosovë, me foto dhe raporte të shkurtra nëse jetoni gjetiu.")],
                [("Entwurf für jeden Standort", "Architekturentwurf, Pläne (PDF und DWG) und 3D-Visualisierung, online geliefert."), ("Genehmigungsunterlagen", "Von uns erstellt bei Projekten in Kosovo, sonst gemeinsam mit Ihrem Architekten oder Ingenieur vor Ort, wo das Gesetz es verlangt."), ("Bauüberwachung vor Ort", "Verfügbar bei Projekten in Kosovo, mit Fotos und Kurzberichten, wenn Sie anderswo leben.")]),
    "note": T("In many countries the building permit application must be signed by a locally licensed architect or engineer. We prepare the design and plans and coordinate with your local partner for the submission. Construction supervision is offered on projects in Kosovo.",
              "Në shumë shtete aplikimi për leje ndërtimi duhet të nënshkruhet nga arkitekt ose inxhinier i licencuar vendor. Ne përgatisim projektin dhe planet dhe koordinohemi me partnerin tuaj lokal për dorëzimin. Mbikëqyrja e ndërtimit ofrohet për projektet në Kosovë.",
              "In vielen Ländern muss der Bauantrag von einer lokal zugelassenen Architektin oder einem Ingenieur unterschrieben werden. Wir erstellen Entwurf und Pläne und stimmen die Einreichung mit Ihrem Partner vor Ort ab. Bauüberwachung bieten wir bei Projekten in Kosovo an."),
}
