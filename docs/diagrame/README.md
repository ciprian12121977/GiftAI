# GiftAI – Diagrame UML

## Date de identificare

- Student: Ciprian Andrei
- Specializare: Informatică IFR
- Anul: III
- An universitar: 2026–2027
- Disciplina: Inginerie software

## 1. Scopul documentației

Diagramele UML descriu funcționalitățile, structura,
comportamentul și arhitectura aplicației GiftAI.

Acestea au fost realizate utilizând draw.io și sunt
disponibile în format editabil DRAWIO și format PNG.

## 2. Diagrama cazurilor de utilizare

Fișier: 01-use-case.drawio

Diagrama prezintă interacțiunile dintre utilizator
și sistemul GiftAI.

Actorul principal este Utilizatorul.

Cazurile de utilizare sunt:

- Generare recomandări.
- Validare criterii.
- Vizualizare recomandări.
- Adăugare la favorite.
- Vizualizare favorite.
- Ștergere din favorite.

Relația include evidențiază validarea obligatorie
a criteriilor pentru generarea recomandărilor.

Relația extend evidențiază posibilitatea opțională
de a adăuga o recomandare la favorite.

### Corespondența cu implementarea

| Caz de utilizare | Endpoint | Componentă React |
|---|---|---|
| Generare recomandări | POST /api/ai/gifts | AssistantPage |
| Validare criterii | POST /api/ai/gifts | AssistantPage |
| Vizualizare recomandări | POST /api/ai/gifts | AssistantPage |
| Adăugare la favorite | POST /api/favorites/{gift_id} | AssistantPage |
| Vizualizare favorite | GET /api/favorites | FavoritesPage |
| Ștergere din favorite | DELETE /api/favorites/{gift_id} | FavoritesPage |

![Diagrama cazurilor de utilizare](01-use-case.png)

## 3. Diagrama de clase

Fișier: 02-class.drawio

Diagrama prezintă principalele clase utilizate
pentru funcționalitățile GiftAI.

- GiftRequest: criteriile introduse de utilizator.
- GiftRecommendation: informațiile unei recomandări.
- GiftResponse: răspunsul transmis către frontend.
- FavoriteGift: entitatea persistentă pentru favorite.

Clasele GiftRequest, GiftRecommendation și
GiftResponse moștenesc clasa BaseModel din Pydantic.

Clasa FavoriteGift moștenește clasa Base
utilizată de SQLAlchemy.

Un obiect GiftResponse conține exact trei
obiecte GiftRecommendation.

### Corespondența cu implementarea

- backend/app/schemas.py
- backend/app/models.py
- backend/app/database.py

![Diagrama de clase](02-class.png)

## 4. Diagrama de activitate

Fișier: 03-activity.drawio

Diagrama descrie fluxul de generare a recomandărilor,
de la introducerea criteriilor până la afișarea
rezultatelor sau a unei erori.

Sunt reprezentate următoarele etape:

- Introducerea criteriilor.
- Validarea datelor.
- Filtrarea catalogului.
- Construirea promptului.
- Apelarea serviciului Ollama.
- Validarea selecției generate.
- Reîncercarea în cazul unui răspuns invalid.
- Afișarea recomandărilor sau a erorilor.

Sunt reprezentate și ramurile corespunzătoare
codurilor HTTP 400, 422, 502 și 503.

### Corespondența cu implementarea

- backend/app/routers/ai.py
- backend/app/services/gift_catalog.py
- backend/app/services/llm.py
- backend/app/schemas.py

![Diagrama de activitate](03-activity.png)

## 5. Diagrama de secvență

Fișier: 04-sequence.drawio

Diagrama prezintă ordinea mesajelor schimbate
în timpul generării recomandărilor.

Participanții sunt:

- Utilizatorul.
- Interfața React.
- Backend-ul FastAPI.
- Catalogul de cadouri.
- Serviciul Ollama.

Interfața transmite criteriile către backend.

Backend-ul filtrează catalogul și transmite
modelului de limbaj un prompt.

Modelul returnează identificatorii cadourilor,
iar backend-ul validează răspunsul și transmite
recomandările către interfață.

Diagrama reprezintă scenariul principal de succes.

### Corespondența cu implementarea

- frontend/src/pages/AssistantPage.jsx
- frontend/src/api.js
- backend/app/routers/ai.py
- backend/app/services/gift_catalog.py
- backend/app/services/llm.py

![Diagrama de secvență](04-sequence.png)

## 6. Diagrama de componente

Fișier: 05-component.drawio

Diagrama prezintă arhitectura aplicației și
dependențele dintre componentele software.

Componentele principale sunt:

- Frontend React.
- Backend FastAPI.
- Routerul pentru recomandări IA.
- Routerul pentru favorite.
- Serviciul catalogului de cadouri.
- Serviciul de comunicare cu Ollama.
- Baza de date PostgreSQL.
- Ollama cu modelul qwen2.5:3b.

Frontend-ul, backend-ul și baza de date rulează
în containere gestionate prin Docker Compose.

Ollama rulează local, în afara containerelor.

Comunicarea dintre frontend și backend se realizează
prin API REST, iar accesul la baza de date este
realizat prin SQLAlchemy.

### Corespondența cu implementarea

- compose.yaml
- frontend/src/
- backend/app/routers/
- backend/app/services/
- backend/app/database.py

![Diagrama de componente](05-component.png)

## 7. Concluzii

Cele cinci diagrame UML descriu funcționalitățile
specifice aplicației GiftAI din perspective diferite.

Modelarea urmărește implementarea aplicației,
evidențiind integrarea inteligenței artificiale,
validarea datelor, gestionarea favoritelor și
comunicarea dintre componentele software.