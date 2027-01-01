# German & English CV Wording Anti-Patterns (25+ Before -> After Rewrites)

## 1. Core Style Rules

### German CVs (*Lebenslauf*)
- **Prefer crisp *Nominalstil* (noun-led phrases):** `Entwicklung einer...`, `Implementierung von...`, `Automatisierung der...`, `Validierung durch...`, `Integration von...`.
- **Never start bullets with `Ich`** (`Ich habe eine App gebaut...` -> weak and unidiomatic).
- **Avoid English past-tense calques** (`Entwickelte...`, `Baute...`) unless used consistently across an entire startup CV; *Nominalstil* is universally preferred by German recruiters.
- **Keep standard IT terms in English** and hyphenate German compounds cleanly (`REST-APIs`, `Web-Prototyp`, `Workflow-Automatisierung`, `3D-Simulation`, `Datenpipeline`).

### English CVs (Targeting Germany / DACH)
- **Lead with concrete past-tense action verbs** (`Built`, `Implemented`, `Integrated`, `Automated`, `Validated`, `Reduced`) for finished work; present tense only for active ongoing roles.
- **German-calibrated restraint:** Quantify real outcomes, tests, scale, and architecture, but strip US corporate hyperbole.

## 2. Red-Flag Words & Phrases to Eliminate

| Category | Flag & Remove | Why German Recruiters Dislike It |
| :--- | :--- | :--- |
| **US Hype (EN)** | `visionary`, `rockstar`, `10x`, `ninja`, `guru`, `spearheaded paradigm-shifting`, `revolutionary`, `passionate self-starter`, `results-driven go-getter`, `synergized` | Reads as exaggerated, unverifiable, or AI-generated slop. |
| **DE Clichés & Traps** | `leidenschaftlicher Teamplayer`, `hochmotiviert`, `innovative Synergien`, `Querdenker` (avoid completely — politically loaded in Germany!), `allrounder` | Empty self-praise without proof; `Querdenker` carries strong political connotations since 2020. |
| **Denglisch / Literal Calques** | `Kursarbeit` (for Coursework), `Präsent` (for Present), `Arbeitender Student` (for Werkstudent), `Praktische Aussetzung` (for Exposure), `Selbstgehostet benutzend Docker` | Signals machine translation rather than real German fluency. |
| **Weak Passive / Duty Bullets** | `Responsible for...`, `Helped with...`, `Worked on...`, `Zuständig für...`, `Mitarbeit bei...` | Describes a job ad instead of what the candidate actually built or achieved. |
| **AI Slop Fillers** | `leveraged cutting-edge`, `seamlessly integrated`, `robust and scalable solution`, `spearheaded end-to-end` (without metrics) | Instantly recognizable LLM boilerplate; zero concrete technical signal. |

## 3. 28 Concrete `Before -> After` Rewrites

### A. German Project & Engineering Bullets (DE)
1. **Before:** `Ich habe eine Web-App mit React gebaut, die Studenten hilft.`
   **After:** `Entwicklung einer responsiven React-Web-App zur Verwaltung von Prüfungsfristen und Lernplänen.`
2. **Before:** `Arbeitete an der Backend-API und machte Tests.`
   **After:** `Implementierung von 14 REST-Endpunkten in FastAPI inkl. automatisierter Integrationstests (Pytest, 92 % Testabdeckung).`
3. **Before:** `Habe Docker benutzt, um das Projekt selbst zu hosten.`
   **After:** `Containerisierung und Self-Hosting der Anwendungsumgebung mit Docker Compose.`
4. **Before:** `Verantwortlich für die Datenbank und SQL-Abfragen.`
   **After:** `Entwurf eines relationalen PostgreSQL-Schemas sowie Optimierung zentraler SQL-Abfragen für Berichtsauswertungen.`
5. **Before:** `Mitarbeit bei der Automatisierung von Geschäftsprozessen mit n8n.`
   **After:** `Entwicklung eines n8n-Workflows zur automatisierten Datenerfassung über REST-APIs inkl. Paginierung und Fehlerbehandlung.`
6. **Before:** `Habe ein KI-Tool entwickelt, das sehr innovativ und schnell ist.`
   **After:** `Entwicklung eines RAG-Prototyps mit Python und Vektordatenbank zur semantischen Suche über 450 interne PDF-Dokumente.`
7. **Before:** `Verbindung von Google APIs für die Suche von Firmen.`
   **After:** `Integration der Google Geocoding API und Places API zur strukturierten Recherche regionaler Unternehmensdaten.`
8. **Before:** `Baute eine 3D-Karte vom Campus mit Three.js.`
   **After:** `Entwicklung eines browserbasierten 3D-Campus-Prototyps mit Three.js/WebGL, eigenen Blender-Modellen und OpenStreetMap-Daten.`
9. **Before:** `Machte einen Algorithmus für Routen und Kollisionen.`
   **After:** `Implementierung eines A*-Navigations- und Kollisionssystems mit 1.200 statischen Objekten (10/10 Testrouten bestanden).`
10. **Before:** `Erstellte ein Dashboard für Formel-1-Daten.`
    **After:** `Entwicklung eines Web-Prototyps in Next.js zur interaktiven Visualisierung historischer Telemetriedaten über die OpenF1 API.`
11. **Before:** `Programmiert habe ich eine Lern-App mit Flashcards.`
    **After:** `Entwicklung einer mobiloptimierten Karteikarten-PWA in TypeScript inkl. Spaced-Repetition-Algorithmus und 40+ Unit-Tests.`
12. **Before:** `Zuständig für Bugfixing und Code-Reviews im Team.`
    **After:** `Behebung von 25+ Frontend-Fehlern und Durchführung wöchentlicher Pull-Request-Reviews in einem 4-köpfigen Entwicklerteam.`

### B. German Education, Skills & Header Fixes (DE)
13. **Before:** `10/2025 - Präsent | B.Sc. Informatik, 3. Semester`
    **After:** `10/2025 -- heute | B.Sc. Informatik, 3. Fachsemester`
14. **Before:** `Kursarbeit: Java, SQL, ERP, Business.`
    **After:** `Relevante Module: Java-Programmierung, Datenbanksysteme (SQL), Statistik, ERP-Systeme und Wirtschaftsinformatik.`
15. **Before:** `Praktische Aussetzung zu SAP GUI im Unterricht.`
    **After:** `Praktische Einblicke in SAP GUI und ABAP im Rahmen des Studiums.`
16. **Before:** `Python: ★★★★☆ | Java: ★★★★☆ | TypeScript: ★★☆☆☆`
    **After:** `Programmiersprachen: Python und Java (sehr gute Kenntnisse), TypeScript (Grundkenntnisse).`
17. **Before:** `Sprachen: Deutsch (gut), Englisch (fließend), Arabisch (Muttersprache).`
    **After:** `Sprachen: Deutsch (B2), Englisch (C1), Arabisch (Muttersprache / C2).`
18. **Before:** `Über mich: Ich bin ein leidenschaftlicher, hochmotivierter Querdenker mit Vision.`
    **After:** *(Remove summary completely on a 1-page student CV; replace with a 1-line factual headline: `Wirtschaftsinformatik | Softwareentwicklung, KI-Anwendungen & Automatisierung`.)*

### C. English Bullets Calibrated for German / DACH Employers (EN)
19. **Before:** `Spearheaded a revolutionary, cutting-edge AI workflow that seamlessly transformed lead generation.`
    **After:** `Built an n8n automation workflow integrating Google Geocoding and Places APIs with page-token pagination to structure local business listings.`
20. **Before:** `Passionate full-stack ninja who loves coding scalable solutions.`
    **After:** `Computer Science | Full-Stack Development, APIs & Automation` *(factual headline)*
21. **Before:** `Worked on testing and made sure the app had no bugs.`
    **After:** `Validated core scheduler logic with 46 automated tests, strict TypeScript checks, linting, and clean production builds.`
22. **Before:** `Responsible for helping customers and managing Excel sheets.`
    **After:** `Automated weekly sales reporting in Microsoft Excel (Power Query, pivot tables), cutting manual preparation from 4 hours to 30 minutes.`
23. **Before:** `Helped build a backend service in Python.`
    **After:** `Implemented 8 FastAPI endpoints with Pydantic schema validation and PostgreSQL persistence, documented via OpenAPI.`
24. **Before:** `Made a website for a small business using Next.js.`
    **After:** `Built and deployed a responsive Next.js landing page with contact-form automation and Lighthouse performance score > 95.`
25. **Before:** `Familiar with Git, GitHub, Docker, APIs, JSON, SQL, Python, Java, JS, TS, Excel, Word, PowerPoint, SAP.`
    **After:** *(Group cleanly into 4–5 labeled categories with honest proficiency levels so recruiters can scan in 6 seconds.)*
26. **Before:** `Improved application speed significantly.`
    **After:** `Reduced API response latency from 620 ms to 180 ms by adding composite PostgreSQL indexes and eliminating N+1 queries.`
27. **Before:** `Did an internship in IT where I learned a lot about SAP.`
    **After:** `Supported ERP master-data migration in SAP GUI and documented 12 recurring order-to-cash test cases.`
28. **Before:** `Languages: German (intermediate), English (very good).`
    **After:** `Languages: German (B2), English (C1).`
