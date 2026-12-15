# -*- coding: utf-8 -*-
"""All site text in English (en), Albanian (sq) and German (de).
[[double brackets]] = placeholder / guess, shown highlighted in the preview."""


def T(en, sq, de):
    return {"en": en, "sq": sq, "de": de}


SITE = {
    "founded": "2016-02",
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
    "hero_alt": T("Night view of the residential buildings in Suharekë designed by Metric Architecture Studio", "Pamje nate e ndërtesave të banimit në Suharekë, projektuar nga Metric Architecture Studio", "Nachtansicht der Wohngebäude in Suharekë, geplant von Metric Architecture Studio"),
    "studio_alt": T("Administrative building in Sllatinë near Prishtina, designed by Metric Architecture Studio, at dusk", "Ndërtesa administrative në Sllatinë afër Prishtinës, projektuar nga Metric Architecture Studio, në muzg", "Verwaltungsgebäude in Sllatinë bei Prishtina, geplant von Metric Architecture Studio, in der Abenddämmerung"),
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
SERVICES = [  # slug (= project category), title, short (studio's own wording), long
    ("residential", T("Residential buildings", "Ndërtesa banimi", "Wohngebäude"),
     T("Functional and aesthetic residential complexes designed for modern living.", "Komplekse banimi funksionale dhe estetike, të projektuara për jetesën moderne.", "Funktionale und ästhetische Wohnanlagen, entworfen für modernes Wohnen."),
     T("Apartment buildings and residential complexes, often with commercial space on the ground floor: from the first concept and layout options to the detailed design, the complete technical documentation for the building permit, and supervision on site in Kosovo.", "Ndërtesa dhe komplekse banimi, shpesh me hapësira komerciale në përdhesë: nga koncepti i parë dhe variantet e planimetrisë deri te projekti i detajuar, dokumentacioni i plotë teknik për lejen e ndërtimit dhe mbikëqyrja në terren në Kosovë.", "Mehrfamilienhäuser und Wohnanlagen, oft mit Gewerbe im Erdgeschoss: vom ersten Konzept und den Grundrissvarianten über die Detailplanung und die vollständigen technischen Unterlagen für die Baugenehmigung bis zur Bauüberwachung vor Ort in Kosovo.")),
    ("houses", T("Private houses", "Shtëpi private", "Privathäuser"),
     T("Custom-designed villas and family homes tailored to your lifestyle.", "Vila dhe shtëpi familjare të projektuara sipas stilit tuaj të jetesës.", "Individuell geplante Villen und Einfamilienhäuser, zugeschnitten auf Ihren Lebensstil."),
     T("We start from your plot, your budget and the way you live, and design a house that fits all three: layouts, facades, materials and 3D views, then the drawings for the permit and the builder. In Kosovo we also follow the construction on site, which is especially useful if you live abroad.", "Nisemi nga parcela, buxheti dhe mënyra si jetoni, dhe projektojmë një shtëpi që u përshtatet të treve: planimetri, fasada, materiale dhe pamje 3D, pastaj vizatimet për lejen dhe për ndërtuesin. Në Kosovë e ndjekim edhe ndërtimin në terren, veçanërisht e dobishme nëse jetoni jashtë.", "Wir gehen von Ihrem Grundstück, Ihrem Budget und Ihrer Lebensweise aus und planen ein Haus, das zu allen dreien passt: Grundrisse, Fassaden, Materialien und 3D-Ansichten, danach die Pläne für Genehmigung und Baufirma. In Kosovo begleiten wir auch den Bau vor Ort, besonders hilfreich, wenn Sie im Ausland leben.")),
    ("interior", T("Interior design", "Dizajn enterieri", "Innenarchitektur"),
     T("Elegant and functional interior concepts for residential and commercial spaces.", "Koncepte elegante dhe funksionale enterieri për hapësira banimi dhe komerciale.", "Elegante und funktionale Innenraumkonzepte für Wohn- und Gewerberäume."),
     T("Interior spaces that combine aesthetics, functionality and comfort, tailored to each client's needs and identity: apartments, houses, restaurants and workplaces. We deliver layouts, materials, lighting, furniture and photorealistic views.", "Hapësira të brendshme që bashkojnë estetikën, funksionalitetin dhe komoditetin, sipas nevojave dhe identitetit të çdo klienti: banesa, shtëpi, restorante dhe hapësira pune. Dorëzojmë planimetri, materiale, ndriçim, mobilim dhe pamje fotorealiste.", "Innenräume, die Ästhetik, Funktion und Komfort verbinden, abgestimmt auf Bedürfnisse und Identität jedes Kunden: Wohnungen, Häuser, Restaurants und Arbeitsräume. Wir liefern Grundrisse, Materialien, Licht, Möblierung und fotorealistische Ansichten.")),
    ("warehouses", T("Warehouse projects", "Projekte depo", "Lagerhallen"),
     T("Efficient, durable and optimized industrial and warehouse facilities.", "Objekte industriale dhe depo efikase, të qëndrueshme dhe të optimizuara.", "Effiziente, langlebige und optimierte Industrie- und Lagergebäude."),
     T("Warehouses, logistics and production buildings, often with an office front: functional organization, clear-span steel structures, efficient circulation for vehicles and loading, and a facade that gives the business a recognizable address.", "Depo, objekte logjistike dhe prodhuese, shpesh me pjesë zyrash: organizim funksional, konstruksione çeliku me hapësirë të lirë, qarkullim efikas për automjete dhe ngarkim, dhe fasadë që i jep biznesit një adresë të dallueshme.", "Lager-, Logistik- und Produktionsgebäude, oft mit Bürotrakt: funktionale Organisation, stützenfreie Stahlkonstruktionen, effiziente Wege für Fahrzeuge und Verladung und eine Fassade, die dem Unternehmen eine erkennbare Adresse gibt.")),
    ("visualization", T("Architectural visualization", "Vizualizim arkitektonik", "Architekturvisualisierung"),
     T("High-quality renders and visuals to bring your ideas to life.", "Rendere dhe pamje me cilësi të lartë që i japin jetë ideve tuaja.", "Hochwertige Renderings und Bilder, die Ihre Ideen lebendig machen."),
     T("Exterior and interior renders, day and night views, for clients, developers and real estate marketing. Bringing architecture to life through light, material and atmosphere. Also available as a standalone service, anywhere in the world.", "Rendere të jashtme dhe të brendshme, pamje ditore dhe të natës, për klientë, ndërtues dhe marketing të patundshmërive. I japim jetë arkitekturës përmes dritës, materialit dhe atmosferës. Ofrohet edhe si shërbim i veçantë, kudo në botë.", "Außen- und Innenrenderings, Tag- und Nachtansichten für Bauherren, Bauträger und Immobilienmarketing. Architektur zum Leben erwecken durch Licht, Material und Atmosphäre. Auch als eigenständige Leistung weltweit verfügbar.")),
    ("modeling", T("3D design & modeling", "Dizajn dhe modelim 3D", "3D-Design & Modellierung"),
     T("Detailed 3D modeling for presentations, planning and development.", "Modelim i detajuar 3D për prezantime, planifikim dhe zhvillim.", "Detaillierte 3D-Modellierung für Präsentation, Planung und Entwicklung."),
     T("Accurate 3D models used to test volumes, light and structure early, to coordinate the design, and to produce consistent drawings and visuals from one source.", "Modele të sakta 3D për të testuar herët vëllimet, dritën dhe konstruksionin, për të koordinuar projektin dhe për vizatime e pamje të njëtrajtshme nga një burim.", "Präzise 3D-Modelle, um Volumen, Licht und Konstruktion früh zu prüfen, den Entwurf zu koordinieren und konsistente Pläne und Bilder aus einer Quelle zu erzeugen.")),
]

# The studio's process services (from services.txt), shown on the Services page
STAGES = [
    (T("Architectural design", "Projektim arkitektonik", "Architekturplanung"),
     T("Innovative and functional design solutions, from initial concepts to fully detailed architectural projects, ensuring a seamless transition from idea to realization.", "Zgjidhje projektuese inovative dhe funksionale, nga konceptet fillestare deri te projektet arkitektonike plotësisht të detajuara, për një kalim të qetë nga ideja te realizimi.", "Innovative und funktionale Entwurfslösungen, vom ersten Konzept bis zum vollständig ausgearbeiteten Architekturprojekt, für einen nahtlosen Übergang von der Idee zur Realisierung.")),
    (T("Conceptual projects", "Projekte konceptuale", "Konzeptentwürfe"),
     T("Strong and distinctive design concepts that define the identity, form and spatial organization of each project.", "Koncepte projektuese të forta dhe të dallueshme që përcaktojnë identitetin, formën dhe organizimin hapësinor të çdo projekti.", "Starke, unverwechselbare Konzepte, die Identität, Form und Raumorganisation jedes Projekts bestimmen.")),
    (T("Detailed design & technical documentation", "Projekt i detajuar dhe dokumentacion teknik", "Detailplanung & technische Dokumentation"),
     T("Complete project documentation, including all technical drawings and materials required for obtaining construction permits, in full compliance with local regulations.", "Dokumentacion i plotë i projektit, përfshirë të gjitha vizatimet teknike dhe materialet e nevojshme për marrjen e lejes së ndërtimit, në përputhje të plotë me rregulloret lokale.", "Vollständige Projektunterlagen mit allen technischen Zeichnungen und Materialien, die für die Baugenehmigung nötig sind, in voller Übereinstimmung mit den lokalen Vorschriften.")),
    (T("Project supervision & execution", "Mbikëqyrje dhe realizim i projektit", "Bauüberwachung & Ausführung"),
     T("Professional oversight throughout the construction process, ensuring quality, accuracy and adherence to project specifications from start to completion. Offered on projects in Kosovo.", "Mbikëqyrje profesionale gjatë gjithë procesit të ndërtimit, për cilësi, saktësi dhe respektim të specifikave të projektit nga fillimi deri në përfundim. Ofrohet për projektet në Kosovë.", "Professionelle Überwachung während des gesamten Bauprozesses, für Qualität, Genauigkeit und Einhaltung der Projektvorgaben vom Start bis zur Fertigstellung. Angeboten bei Projekten in Kosovo.")),
    (T("Interior design", "Dizajn enterieri", "Innenarchitektur"),
     T("Interior spaces that combine aesthetics, functionality and comfort, tailored to reflect the client's needs and vision.", "Hapësira të brendshme që bashkojnë estetikën, funksionalitetin dhe komoditetin, sipas nevojave dhe vizionit të klientit.", "Innenräume, die Ästhetik, Funktion und Komfort verbinden und Bedürfnisse und Vision des Kunden widerspiegeln.")),
]

SERVICES_PAGE = {
    "title": T("Architecture services: residential, houses, interiors, warehouses, visualization, 3D | Metric Architecture Studio", "Shërbimet: banim, shtëpi, enterier, depo, vizualizim, 3D | Metric Architecture Studio", "Leistungen: Wohnbau, Häuser, Interieur, Lagerhallen, Visualisierung, 3D | Metric Architecture Studio"),
    "desc": T("Residential buildings, private houses, interior design, warehouse projects, architectural visualization and 3D design & modeling. End-to-end architectural solutions from Prishtina, Kosovo, from concept to construction.", "Ndërtesa banimi, shtëpi private, dizajn enterieri, projekte depo, vizualizim arkitektonik dhe dizajn e modelim 3D. Zgjidhje arkitektonike të plota nga Prishtina, nga koncepti deri te ndërtimi.", "Wohngebäude, Privathäuser, Innenarchitektur, Lagerhallen, Architekturvisualisierung sowie 3D-Design & Modellierung. Architekturleistungen aus Prishtina, Kosovo, vom Konzept bis zum Bau."),
    "h1": T("Designing spaces with purpose", "Projektojmë hapësira me qëllim", "Räume mit Zweck gestalten"),
    "lead": T("We provide end-to-end architectural solutions, from concept to construction, with precision, creativity and attention to every detail. Each solution responds to the project's unique context, function and vision.", "Ofrojmë zgjidhje arkitektonike të plota, nga koncepti deri te ndërtimi, me precizitet, kreativitet dhe vëmendje ndaj çdo detaji. Çdo zgjidhje i përgjigjet kontekstit, funksionit dhe vizionit unik të projektit.", "Wir bieten Architekturleistungen aus einer Hand, vom Konzept bis zum Bau, mit Präzision, Kreativität und Liebe zum Detail. Jede Lösung antwortet auf Kontext, Funktion und Vision des Projekts."),
    "where": T("Available", "Në dispozicion", "Verfügbar"),
    "where_txt": T(("Any location, delivered online", "On site, for projects in Kosovo"), ("Çdo vend, online", "Në terren, për projektet në Kosovë"), ("Jeder Ort, online", "Vor Ort, bei Projekten in Kosovo")),
    "stages_h": T("From concept to construction", "Nga koncepti deri te ndërtimi", "Vom Konzept bis zum Bau"),
    "stages_p": T("For every type of project we offer the full range of architectural work.", "Për çdo lloj projekti ofrojmë gamën e plotë të punës arkitektonike.", "Für jede Projektart bieten wir das gesamte Leistungsspektrum."),
    "see": T("See projects", "Shiko projektet", "Projekte ansehen"),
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
CATS = [  # slug, title, blurb, svg kind, number of projects (same six as the services slide, plus administrative)
    ("residential", T("Residential buildings", "Ndërtesa banimi", "Wohngebäude"),
     T("Functional and aesthetic residential complexes designed for modern living.", "Komplekse banimi funksionale dhe estetike, të projektuara për jetesën moderne.", "Funktionale und ästhetische Wohnanlagen, entworfen für modernes Wohnen."), "res", 8),
    ("houses", T("Private houses", "Shtëpi private", "Privathäuser"),
     T("Custom-designed villas and family homes tailored to your lifestyle.", "Vila dhe shtëpi familjare të projektuara sipas stilit tuaj të jetesës.", "Individuell geplante Villen und Einfamilienhäuser, zugeschnitten auf Ihren Lebensstil."), "house", 1),
    ("interior", T("Interior design", "Dizajn enterieri", "Innenarchitektur"),
     T("Elegant and functional interior concepts for residential and commercial spaces.", "Koncepte elegante dhe funksionale enterieri për hapësira banimi dhe komerciale.", "Elegante und funktionale Innenraumkonzepte für Wohn- und Gewerberäume."), "int", 3),
    ("warehouses", T("Warehouse projects", "Projekte depo", "Lagerhallen"),
     T("Efficient, durable and optimized industrial and warehouse facilities.", "Objekte industriale dhe depo efikase, të qëndrueshme dhe të optimizuara.", "Effiziente, langlebige und optimierte Industrie- und Lagergebäude."), "adm", 3),
    ("administrative", T("Administrative buildings", "Ndërtesa administrative", "Verwaltungsgebäude"),
     T("Offices and administrative buildings, from concept to built reality.", "Zyra dhe ndërtesa administrative, nga koncepti te realiteti i ndërtuar.", "Büro- und Verwaltungsgebäude, vom Konzept zur gebauten Realität."), "adm", 1),
    ("visualization", T("Architectural visualization", "Vizualizim arkitektonik", "Architekturvisualisierung"),
     T("High-quality renders and visuals to bring your ideas to life.", "Rendere dhe pamje me cilësi të lartë që i japin jetë ideve tuaja.", "Hochwertige Renderings und Bilder, die Ihre Ideen lebendig machen."), "viz", 8),
    ("modeling", T("3D design & modeling", "Dizajn dhe modelim 3D", "3D-Design & Modellierung"),
     T("Detailed 3D modeling for presentations, planning and development.", "Modelim i detajuar 3D për prezantime, planifikim dhe zhvillim.", "Detaillierte 3D-Modellierung für Präsentation, Planung und Entwicklung."), "viz", 6),
]
PROJECTS_PAGE = {
    "title": T("Architecture projects: residential, houses, interiors and more | Metric Architecture Studio", "Projektet e arkitekturës: banim, shtëpi, enterier e më shumë | Metric Architecture Studio", "Architekturprojekte: Wohnbau, Häuser, Interieur und mehr | Metric Architecture Studio"),
    "desc": T("Selected architecture projects by Metric Architecture Studio, Prishtina: residential buildings, private houses, interior design, warehouse projects, administrative buildings, architectural visualization and 3D modeling.", "Projekte të zgjedhura nga Metric Architecture Studio, Prishtinë: ndërtesa banimi, shtëpi dhe vila, enterier, ndërtesa administrative dhe industriale, dhe vizualizim.", "Ausgewählte Projekte von Metric Architecture Studio, Prishtina: Wohngebäude, Häuser und Villen, Innenarchitektur, Verwaltungs- und Industriegebäude sowie Visualisierung."),
    "h1": T("Projects", "Projektet", "Projekte"),
    "lead": T("Residential buildings, private houses, interiors, warehouses, administrative buildings, visualization and 3D modeling. Projects in Kosovo, designed in Prishtina.", "Ndërtesa banimi, shtëpi, enterierë, ndërtesa administrative dhe industriale, dhe vizualizim. Projekte në Kosovë, të projektuara në Prishtinë.", "Wohngebäude, Häuser, Interieur, Verwaltungs- und Industriegebäude sowie Visualisierung. Projekte in Kosovo, geplant in Prishtina."),
    "note": T("[[A few project details (year, area, status) are still to be confirmed by the studio.]]", "[[Disa të dhëna të projekteve (viti, sipërfaqja, statusi) duhet të konfirmohen nga studio.]]", "[[Einige Projektdaten (Jahr, Fläche, Status) werden noch vom Büro bestätigt.]]"),
    "filter_all": T("All", "Të gjitha", "Alle"),
}

# ------------------------------------------------------------------ about
ABOUT = {
    "title": T("About Metric Architecture Studio | Architecture practice in Prishtina, Kosovo, since 2016", "Rreth Metric Architecture Studio | Studio arkitekture në Prishtinë, që nga 2016", "Über Metric Architecture Studio | Architekturbüro in Prishtina, Kosovo, seit 2016"),
    "desc": T("Founded in February 2016, Metric Architecture Studio in Prishtina delivers architectural design, conceptual projects, technical documentation for building permits, construction supervision and interior design.", "E themeluar në shkurt 2016, Metric Architecture Studio në Prishtinë ofron projektim arkitektonik, projekte konceptuale, dokumentacion teknik për leje ndërtimi, mbikëqyrje ndërtimi dhe dizajn enterieri.", "Metric Architecture Studio in Prishtina, gegründet im Februar 2016, bietet Architekturplanung, Konzeptentwürfe, technische Unterlagen für die Baugenehmigung, Bauüberwachung und Innenarchitektur."),
    "h1": T("Architecture. Design. Function.", "Arkitekturë. Dizajn. Funksion.", "Architektur. Design. Funktion."),
    "p1": T("Founded in February 2016, our practice is dedicated to delivering comprehensive architectural and design services, combining creativity, technical expertise and a strong commitment to quality.", "E themeluar në shkurt 2016, praktika jonë është e përkushtuar të ofrojë shërbime të plota arkitektonike dhe projektuese, duke bashkuar kreativitetin, ekspertizën teknike dhe një angazhim të fortë për cilësi.", "Unser Büro wurde im Februar 2016 gegründet und bietet umfassende Architektur- und Planungsleistungen, die Kreativität, technisches Know-how und einen hohen Qualitätsanspruch verbinden."),
    "p2": T("We specialize in architectural design, conceptual development and detailed project planning, guiding each project from initial vision through to final realization. Our services include the preparation of complete technical documentation required for obtaining construction permits, ensuring full compliance with local regulations and standards.", "Jemi të specializuar në projektim arkitektonik, zhvillim konceptual dhe planifikim të detajuar të projektit, duke e udhëhequr çdo projekt nga vizioni fillestar deri te realizimi përfundimtar. Shërbimet tona përfshijnë përgatitjen e dokumentacionit të plotë teknik për marrjen e lejes së ndërtimit, në përputhje të plotë me rregulloret dhe standardet lokale.", "Wir sind spezialisiert auf Architekturentwurf, Konzeptentwicklung und detaillierte Projektplanung und begleiten jedes Projekt von der ersten Vision bis zur Realisierung. Dazu gehört die vollständige technische Dokumentation für die Baugenehmigung, in voller Übereinstimmung mit den lokalen Vorschriften und Standards."),
    "p3": T("In addition to design, we provide professional supervision and project execution, maintaining high standards throughout every phase of development. Our portfolio also extends to interior design, where we create functional and refined spaces tailored to the needs and identity of each client.", "Përveç projektimit, ofrojmë mbikëqyrje profesionale dhe realizim të projektit, duke ruajtur standarde të larta në çdo fazë të zhvillimit. Portofoli ynë shtrihet edhe në dizajnin e enterierit, ku krijojmë hapësira funksionale dhe të rafinuara sipas nevojave dhe identitetit të çdo klienti.", "Neben der Planung übernehmen wir die Bauüberwachung und Projektausführung und halten in jeder Phase hohe Standards. Unser Portfolio umfasst auch Innenarchitektur, mit funktionalen und durchdachten Räumen, zugeschnitten auf Bedürfnisse und Identität jedes Kunden."),
    "p4": T("With a collaborative approach and attention to detail, we strive to deliver innovative, sustainable and enduring architectural solutions. We are based in Prishtina, have selected international project experience, and are open to collaborations worldwide.", "Me qasje bashkëpunuese dhe vëmendje ndaj detajeve, synojmë të ofrojmë zgjidhje arkitektonike inovative, të qëndrueshme dhe jetëgjata. Kemi seli në Prishtinë, përvojë në projekte të zgjedhura ndërkombëtare dhe jemi të hapur për bashkëpunime kudo në botë.", "Mit einem kooperativen Ansatz und Liebe zum Detail schaffen wir innovative, nachhaltige und beständige Architektur. Wir sitzen in Prishtina, haben ausgewählte internationale Projekterfahrung und sind offen für Zusammenarbeit weltweit."),
    "values": T([("Creativity", "Strong, distinctive concepts that give each project its own identity."), ("Technical expertise", "Complete documentation and buildable details, in line with local regulations."), ("Quality", "High standards in every phase, from the first sketch to supervision on site.")],
                [("Kreativitet", "Koncepte të forta dhe të dallueshme që i japin çdo projekti identitetin e vet."), ("Ekspertizë teknike", "Dokumentacion i plotë dhe detaje të ndërtueshme, sipas rregulloreve lokale."), ("Cilësi", "Standarde të larta në çdo fazë, nga skica e parë deri te mbikëqyrja në terren.")],
                [("Kreativität", "Starke, eigenständige Konzepte, die jedem Projekt seine Identität geben."), ("Technisches Know-how", "Vollständige Unterlagen und baubare Details, gemäß lokalen Vorschriften."), ("Qualität", "Hohe Standards in jeder Phase, vom ersten Entwurf bis zur Bauüberwachung.")]),
    "where": T([("Based in", "Prishtina, Kosovo"), ("Projects", "selected international experience"), ("Open to collaborations", "worldwide")],
               [("Me seli në", "Prishtinë, Kosovë"), ("Projekte", "përvojë e zgjedhur ndërkombëtare"), ("Të hapur për bashkëpunime", "kudo në botë")],
               [("Sitz in", "Prishtina, Kosovo"), ("Projekte", "ausgewählte internationale Erfahrung"), ("Offen für Zusammenarbeit", "weltweit")]),
    "team_h": T("The team", "Ekipi", "Das Team"),
    "team_ph": T("Metric Architecture Studio was founded by Arberie Imeri. [[Further team members, roles, qualifications and photos to come from the studio.]]", "Metric Architecture Studio u themelua nga Arberie Imeri. [[Anëtarët e tjerë të ekipit, rolet, kualifikimet dhe fotot nga studio.]]", "Metric Architecture Studio wurde von Arberie Imeri gegründet. [[Weitere Teammitglieder, Rollen, Qualifikationen und Fotos folgen vom Büro.]]"),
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


# ------------------------------------------------------------------ real projects (from the studio's portfolio, Dec 2026)
# key "<category>-<n>": name, city, year, area, status, role, text, gallery (number of extra photos images/<key>-2.jpg ...)
NA = T("[[to confirm]]", "[[për t'u konfirmuar]]", "[[zu bestätigen]]")
PROJ = {
    "residential-1": dict(
        name=T("Residential complex, Suharekë", "Kompleks banimi, Suharekë", "Wohnanlage, Suharekë"),
        city=T("Suharekë, Kosovo", "Suharekë, Kosovë", "Suharekë, Kosovo"), year="2024", area=NA,
        status=T("Under construction", "Në ndërtim", "Im Bau"),
        role=T("Architectural design", "Projektim arkitektonik", "Architekturplanung"),
        text=T("A contemporary residential development for the client IMMO INVEST in Suharekë: residential buildings with commercial space on the ground floor, organized around a central green courtyard with underground access. Each building has a basement, ground floor and four upper floors (B+G+4). The design was completed in 2024 and the buildings are now under construction.",
               "Kompleks bashkëkohor banimi për klientin IMMO INVEST në Suharekë: ndërtesa banimi me hapësira komerciale në përdhesë, të organizuara rreth një oborri qendror të gjelbër me qasje nëntokësore. Çdo ndërtesë ka bodrum, përdhesë dhe katër kate (B+P+4). Projekti u përfundua në vitin 2024 dhe ndërtesat janë tani në ndërtim.",
               "Eine zeitgemäße Wohnanlage für den Bauherrn IMMO INVEST in Suharekë: Wohngebäude mit Gewerbeflächen im Erdgeschoss, um einen begrünten Innenhof mit Tiefgaragenzufahrt angeordnet. Jedes Gebäude hat Untergeschoss, Erdgeschoss und vier Obergeschosse (UG+EG+4). Die Planung wurde 2024 abgeschlossen, die Gebäude sind im Bau."),
        gallery=5),
    "residential-2": dict(
        name=T("Residential building, Fushë Kosovë", "Ndërtesë banimi, Fushë Kosovë", "Wohngebäude, Fushë Kosovë"),
        city=T("Fushë Kosovë, Kosovo", "Fushë Kosovë, Kosovë", "Fushë Kosovë, Kosovo"), year=NA, area=NA,
        status=T("Built (structure)", "E ndërtuar (konstruksioni)", "Rohbau fertig"),
        role=T("Architectural design", "Projektim arkitektonik", "Architekturplanung"),
        text=T("A multi-storey residential building with a glazed commercial ground floor. The photo of the built structure next to the concept render shows what we care about most: the building on site follows the design.",
               "Ndërtesë banimi shumëkatëshe me përdhesë komerciale me xham. Fotoja e konstruksionit të ndërtuar pranë renderit të konceptit tregon atë që na intereson më shumë: ndërtesa në terren e ndjek projektin.",
               "Ein mehrgeschossiges Wohngebäude mit verglastem Gewerbe-Erdgeschoss. Das Foto des Rohbaus neben dem Konzept-Rendering zeigt, worauf es uns ankommt: Gebaut wird, was geplant wurde."),
        gallery=1),
    "residential-3": dict(
        name=T("Residential building with timber accents", "Ndërtesë banimi me detaje druri", "Wohngebäude mit Holzakzenten"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A corner residential building with a white facade, deep balconies with planting, timber-clad vertical panels and a glazed commercial ground floor. The second image is the daytime study of the same design.",
               "Ndërtesë banimi në kënd me fasadë të bardhë, ballkone të thella me gjelbërim, panele vertikale të veshura me dru dhe përdhesë komerciale me xham. Imazhi i dytë është studimi ditor i të njëjtit projekt.",
               "Ein Eckwohngebäude mit weißer Fassade, tiefen begrünten Balkonen, holzverkleideten vertikalen Elementen und verglastem Gewerbe-Erdgeschoss. Das zweite Bild zeigt die Tagesstudie desselben Entwurfs."),
        gallery=1),
    "residential-4": dict(
        name=T("Residential blocks with a green courtyard", "Blloqe banimi me oborr të gjelbër", "Wohnblöcke mit grünem Hof"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A group of white residential blocks set around shared green space, with parking kept to the street edge. The aerial model view shows how the buildings frame the courtyard.",
               "Një grup blloqesh të bardha banimi rreth një hapësire të përbashkët të gjelbër, me parkingun në skaj të rrugës. Pamja nga lart e modelit tregon si ndërtesat e kornizojnë oborrin.",
               "Eine Gruppe weißer Wohnblöcke um eine gemeinsame Grünfläche, mit Parkplätzen am Straßenrand. Die Modellansicht von oben zeigt, wie die Gebäude den Hof fassen."),
        gallery=2),
    "residential-5": dict(
        name=T("Residential building with timber and dark facade", "Ndërtesë banimi me fasadë druri dhe të errët", "Wohngebäude mit Holz- und dunkler Fassade"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A mid-rise residential building on a street corner: white and timber-clad facade bands framed by a dark crown and a fully glazed commercial ground floor. Shown by day and at dusk.",
               "Ndërtesë banimi mesatare në kënd rruge: breza fasade të bardhë dhe të veshur me dru, të kornizuar nga një kurorë e errët dhe përdhesë komerciale tërësisht me xham. Paraqitur ditën dhe në muzg.",
               "Ein mittelhohes Wohngebäude an einer Straßenecke: weiße und holzverkleidete Fassadenbänder, gefasst von einem dunklen Abschluss und einem voll verglasten Gewerbe-Erdgeschoss. Bei Tag und in der Dämmerung."),
        gallery=1),
    "residential-6": dict(
        name=T("Residential building with retail arcade", "Ndërtesë banimi me arkadë tregtare", "Wohngebäude mit Ladenzeile"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A residential building above a long, glazed retail base that opens onto a landscaped pedestrian street.",
               "Ndërtesë banimi mbi një bazë të gjatë tregtare me xham, që hapet drejt një rruge këmbësore me gjelbërim.",
               "Ein Wohngebäude über einer langen, verglasten Ladenzone, die sich zu einer begrünten Fußgängerstraße öffnet."),
        gallery=0),
    "residential-7": dict(
        name=T("Residential tower", "Kullë banimi", "Wohnturm"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A ten-storey residential tower with a calm grid of windows and balconies, a dark frame and street-level commercial space.",
               "Kullë banimi dhjetëkatëshe me rrjet të qetë dritaresh dhe ballkonesh, kornizë të errët dhe hapësirë komerciale në nivel rruge.",
               "Ein zehngeschossiger Wohnturm mit ruhigem Raster aus Fenstern und Balkonen, dunklem Rahmen und Gewerbe im Erdgeschoss."),
        gallery=0),
    "residential-8": dict(
        name=T("Residential tower at dusk", "Kullë banimi në muzg", "Wohnturm in der Abenddämmerung"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A high-rise residential building with contrasting light and dark facade bands, lit from within at dusk, above a landscaped street front.",
               "Ndërtesë banimi e lartë me breza fasade të çelur dhe të errët, e ndriçuar nga brenda në muzg, mbi një ballinë rruge me gjelbërim.",
               "Ein Wohnhochhaus mit hellen und dunklen Fassadenbändern, in der Dämmerung von innen beleuchtet, über einer begrünten Straßenfront."),
        gallery=0),
    "warehouses-3": dict(
        name=T("Warehouse facility, Prishtina", "Objekt depoje, Prishtinë", "Lagerhalle, Prishtina"),
        city=T("Prishtina, Kosovo", "Prishtinë, Kosovë", "Prishtina, Kosovo"), year="2025",
        area=NA, status=T("In progress (main design project)", "Në proces (projekti kryesor)", "In Arbeit (Hauptentwurf)"),
        role=T("Architectural design", "Projektim arkitektonik", "Architekturplanung"),
        text=T("A single-storey warehouse facility (P+0) for storage and logistics. The concept focuses on functional organization, structural efficiency and optimized circulation for vehicles and loading. The structure is a steel frame with repetitive modular bays on strip foundations, giving a clear-span interior suited to industrial use.",
               "Objekt depoje njëkatësh (P+0) për magazinim dhe logjistikë. Koncepti fokusohet te organizimi funksional, efikasiteti strukturor dhe qarkullimi i optimizuar për automjete dhe ngarkim. Konstruksioni është skelet çeliku me module të përsëritura mbi themele shiritore, me hapësirë të brendshme të lirë, të përshtatshme për përdorim industrial.",
               "Eine eingeschossige Lagerhalle (EG) für Lagerung und Logistik. Das Konzept setzt auf funktionale Organisation, effiziente Konstruktion und optimierte Wege für Fahrzeuge und Verladung. Die Stahlrahmenkonstruktion mit modularen Feldern auf Streifenfundamenten ergibt einen stützenfreien Innenraum für die industrielle Nutzung."),
        gallery=0),
    "houses-1": dict(
        name=T("Private house", "Shtëpi private", "Privathaus"),
        city=T("Kosovo", "Kosovë", "Kosovo"), year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A two-storey family house with deep terraces, a stone-clad chimney volume and large glazing towards the garden. [[Location, year and size to confirm.]]",
               "Shtëpi familjare dykatëshe me terraca të thella, vëllim oxhaku të veshur me gur dhe xhama të mëdhenj drejt oborrit. [[Vendi, viti dhe madhësia për t'u konfirmuar.]]",
               "Ein zweigeschossiges Einfamilienhaus mit tiefen Terrassen, einem natursteinverkleideten Kaminvolumen und großen Glasflächen zum Garten. [[Ort, Jahr und Größe zu bestätigen.]]"),
        gallery=0),
    "interior-1": dict(
        name=T("RUD'S Pizza restaurant", "Restorant RUD'S Pizza", "Restaurant RUD'S Pizza"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Interior design and visualization", "Dizajn enterieri dhe vizualizim", "Innenarchitektur und Visualisierung"),
        text=T("A pizzeria with a bold identity: a yellow counter, warm leather seating, a green wall and menu boards above the open kitchen. The glazed street front makes the interior part of the street.",
               "Picëri me identitet të fortë: banak i verdhë, ulëse të ngrohta prej lëkure, mur i gjelbër dhe tabela menuje mbi kuzhinën e hapur. Fasada me xham e bën enterierin pjesë të rrugës.",
               "Eine Pizzeria mit starker Identität: gelbe Theke, warme Ledersitze, eine grüne Wand und Menütafeln über der offenen Küche. Die verglaste Straßenfront macht den Innenraum zum Teil der Straße."),
        gallery=3),
    "interior-2": dict(
        name=T("Living space transformation, Prishtina", "Transformim i hapësirës së ndenjes, Prishtinë", "Umgestaltung eines Wohnraums, Prishtina"),
        city=T("Prishtina, Kosovo", "Prishtinë, Kosovë", "Prishtina, Kosovo"), year=NA, area=NA, status=NA,
        role=T("Interior design", "Dizajn enterieri", "Innenarchitektur"),
        text=T("An existing living room turned into a clean, warm and functional minimalist interior. The design keeps the original layout and works with natural light, a warm material palette, full-height curtains, minimal decor and modern lighting. The second image shows the existing space.",
               "Një dhomë ndenjeje ekzistuese e shndërruar në enterier minimalist, të pastër, të ngrohtë dhe funksional. Projekti ruan organizimin origjinal dhe punon me dritën natyrore, materiale të ngrohta, perde në lartësi të plotë, dekor minimal dhe ndriçim modern. Imazhi i dytë tregon hapësirën ekzistuese.",
               "Ein bestehendes Wohnzimmer, verwandelt in einen klaren, warmen und funktionalen minimalistischen Raum. Der Entwurf behält die ursprüngliche Raumaufteilung und arbeitet mit Tageslicht, warmen Materialien, raumhohen Vorhängen, wenig Dekor und moderner Beleuchtung. Das zweite Bild zeigt den Bestand."),
        gallery=1),
    "interior-3": dict(
        name=T("Apartment kitchen and dining", "Kuzhinë dhe ngrënie në banesë", "Küche und Essplatz einer Wohnung"),
        city=NA, year=NA, area=NA, status=NA,
        role=T("Interior design, 3D model and visualization", "Dizajn enterieri, model 3D dhe vizualizim", "Innenarchitektur, 3D-Modell und Visualisierung"),
        text=T("A compact kitchen with an island and dining bar: dark full-height units, lit display niches, marble surfaces and linear lighting. The last image shows the 3D working model the render was built from.",
               "Kuzhinë kompakte me ishull dhe banak ngrënieje: elemente të errëta në lartësi të plotë, nisha të ndriçuara, sipërfaqe mermeri dhe ndriçim linear. Imazhi i fundit tregon modelin 3D të punës nga i cili u bë renderi.",
               "Eine kompakte Küche mit Insel und Essbar: dunkle raumhohe Schränke, beleuchtete Nischen, Marmorflächen und lineares Licht. Das letzte Bild zeigt das 3D-Arbeitsmodell, aus dem das Rendering entstand."),
        gallery=2),
    "administrative-1": dict(
        name=T("Administrative building, Sllatinë", "Ndërtesë administrative, Sllatinë", "Verwaltungsgebäude, Sllatinë"),
        city=T("Sllatinë, near Prishtina Airport, Kosovo", "Sllatinë, afër Aeroportit të Prishtinës, Kosovë", "Sllatinë, beim Flughafen Prishtina, Kosovo"), year=NA, area=NA,
        status=T("Built", "E ndërtuar", "Gebaut"),
        role=T("Design and realization", "Projektim dhe realizim", "Entwurf und Realisierung"),
        text=T("A two-storey office building for an industrial client, with a rhythm of vertical fins, a recessed glazed entrance and a cantilevered balcony. From concept to built reality: the photo of the finished building shows the design carried through on site. Functional design, clean geometry, lasting value.",
               "Ndërtesë zyrash dykatëshe për një klient industrial, me ritëm lamelash vertikale, hyrje me xham të tërhequr dhe ballkon në konzolë. Nga koncepti te realiteti i ndërtuar: fotoja e ndërtesës së përfunduar tregon projektin të zbatuar në terren. Dizajn funksional, gjeometri e pastër, vlerë e qëndrueshme.",
               "Ein zweigeschossiges Bürogebäude für einen Industriekunden, mit vertikalen Lisenen, zurückgesetztem verglastem Eingang und auskragendem Balkon. Vom Konzept zur gebauten Realität: Das Foto des fertigen Gebäudes zeigt, dass der Entwurf auf der Baustelle umgesetzt wurde. Funktionales Design, klare Geometrie, bleibender Wert."),
        gallery=4),
    "warehouses-1": dict(
        name=T("Warehouse with offices, Suharekë", "Depo me zyra, Suharekë", "Lager mit Büros, Suharekë"),
        city=T("Suharekë, Kosovo", "Suharekë, Kosovë", "Suharekë, Kosovo"), year=NA, area=NA, status=NA,
        role=T("Architectural design and visualization", "Projektim arkitektonik dhe vizualizim", "Architekturplanung und Visualisierung"),
        text=T("A warehouse with a two-storey office front. The office facade uses vertical fins and perforated metal screens that glow at night, turning a practical building into a landmark on the road.",
               "Depo me pjesë zyrash dykatëshe në ballë. Fasada e zyrave përdor lamela vertikale dhe panele metalike të perforuara që ndriçojnë natën, duke e kthyer një ndërtesë praktike në pikë orientimi në rrugë.",
               "Ein Lager mit zweigeschossigem Bürotrakt. Die Bürofassade mit vertikalen Lamellen und gelochten Metallpaneelen leuchtet nachts und macht aus einem Zweckbau eine Landmarke an der Straße."),
        gallery=3),
    "warehouses-2": dict(
        name=T("Warehouse and showroom", "Depo dhe sallon ekspozues", "Lager und Showroom"),
        city=NA, year=NA, area=NA,
        status=T("Under construction", "Në ndërtim", "Im Bau"),
        role=NA,
        text=T("A large warehouse and showroom complex with a steel frame structure, a glazed entrance and parking at the front. The steel structure is now going up on site. [[Name, location and our role to confirm.]]",
               "Kompleks i madh depo dhe sallon ekspozues me konstruksion çeliku, hyrje me xham dhe parking përpara. Konstruksioni i çelikut tani po ngrihet në terren. [[Emri, vendi dhe roli ynë për t'u konfirmuar.]]",
               "Ein großer Lager- und Showroom-Komplex in Stahlbauweise mit verglastem Eingang und Parkplätzen vor dem Gebäude. Der Stahlbau wird gerade errichtet. [[Name, Ort und unsere Leistung zu bestätigen.]]"),
        gallery=2),
}
