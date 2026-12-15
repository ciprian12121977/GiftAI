# GiftAI – Asistent inteligent pentru recomandarea cadourilor

## Date de identificare

- Student: Ciprian Andrei
- Specializare: Informatică IFR
- Anul de studiu: III
- An universitar: 2026–2027
- Discipline: Inginerie software și Inteligență artificială
- Cadru didactic: Asist. univ. drd. asoc. Cezar-Marian Papară

## 1. Prezentarea proiectului

GiftAI este o aplicație web care utilizează inteligența
artificială pentru recomandarea personalizată a cadourilor.

Utilizatorul introduce informații despre destinatar,
vârsta acestuia, ocazie, buget și interese.

Aplicația utilizează un model de limbaj local pentru
selectarea a trei cadouri dintr-un catalog predefinit.

Recomandările pot fi salvate într-o listă de favorite,
gestionată prin intermediul unei baze de date PostgreSQL.

## 2. Obiectivele proiectului

- Dezvoltarea unei aplicații web funcționale.
- Integrarea unui model de limbaj care rulează local.
- Generarea recomandărilor personalizate.
- Respectarea bugetului introdus de utilizator.
- Validarea răspunsurilor generate de model.
- Gestionarea și salvarea cadourilor favorite.
- Modelarea aplicației prin diagrame UML.

## 3. Funcționalități

- Introducerea criteriilor pentru alegerea cadourilor.
- Validarea datelor introduse.
- Filtrarea catalogului de cadouri.
- Generarea a trei recomandări cu ajutorul IA.
- Afișarea denumirii, descrierii și prețului cadourilor.
- Adăugarea cadourilor la favorite.
- Vizualizarea listei de favorite.
- Ștergerea cadourilor din lista de favorite.
- Verificarea disponibilității serviciului Ollama.
- Tratarea erorilor și afișarea mesajelor corespunzătoare.

## 4. Tehnologii utilizate

| Tehnologie | Rol |
|---|---|
| Python 3.12 | Limbaj de programare backend |
| FastAPI | Dezvoltarea API-ului REST |
| Pydantic | Validarea datelor |
| SQLAlchemy | Accesul la baza de date |
| Alembic | Gestionarea migrărilor |
| PostgreSQL 17 | Stocarea favoritelor |
| React 19 | Interfața grafică |
| Vite | Mediul de dezvoltare frontend |
| Ollama | Rularea locală a modelului de limbaj |
| Qwen2.5:3b | Modelul de inteligență artificială |
| Docker Compose | Gestionarea containerelor |
| Git | Controlul versiunilor |
| draw.io | Realizarea diagramelor UML |

## 5. Arhitectura aplicației

Aplicația utilizează o arhitectură client-server.

Frontend-ul React transmite criteriile utilizatorului
către backend-ul FastAPI prin intermediul unui API REST.

Backend-ul validează datele, filtrează catalogul și
construiește promptul transmis către Ollama.

Modelul de limbaj selectează identificatorii cadourilor
potrivite, iar backend-ul validează răspunsul și
completează informațiile din catalog.

PostgreSQL este utilizat pentru stocarea persistentă
a cadourilor favorite.

Fluxul principal:

Utilizator → React → FastAPI → Ollama
Ollama → FastAPI → React → Utilizator

Frontend-ul, backend-ul și baza de date rulează
în containere Docker.

Ollama rulează local, în afara containerelor Docker.

## 6. Integrarea inteligenței artificiale

Modelul utilizat este qwen2.5:3b, disponibil prin Ollama.

Aplicația utilizează o abordare hibridă, care combină
filtrarea algoritmică a catalogului cu selecția realizată
de modelul de limbaj.

Catalogul conține produse cu identificatori unici,
denumiri, categorii, descrieri și prețuri orientative.

Etapele generării recomandărilor:

1. Utilizatorul introduce criteriile.
2. Backend-ul validează datele.
3. Catalogul este filtrat în funcție de criterii.
4. Este construit promptul pentru modelul de limbaj.
5. Ollama returnează identificatorii cadourilor.
6. Backend-ul validează răspunsul.
7. Informațiile sunt preluate din catalog.
8. Recomandările sunt afișate utilizatorului.

Modelului i se solicită un răspuns în format JSON:

```json
{
  "ids": [1, 2, 3]
}
```

Identificatorii de mai sus reprezintă doar un exemplu
al structurii răspunsului.

Această abordare reduce riscul inventării produselor,
descrierilor și prețurilor de către modelul de limbaj.

## 7. Validarea și tratarea erorilor

Backend-ul verifică:

- Corectitudinea datelor introduse.
- Existența unui număr suficient de cadouri eligibile.
- Formatul JSON al răspunsului.
- Existența a exact trei identificatori.
- Tipul întreg al identificatorilor.
- Unicitatea identificatorilor.
- Apartenența cadourilor la catalogul filtrat.
- Respectarea bugetului pentru fiecare cadou.

În cazul unui răspuns invalid, aplicația transmite
modelului un prompt corectiv și efectuează încă
o încercare.

| Cod HTTP | Semnificație |
|---|---|
| 200 | Recomandări generate cu succes |
| 201 | Cadou adăugat la favorite |
| 400 | Număr insuficient de cadouri eligibile |
| 422 | Date de intrare invalide |
| 502 | Răspuns IA invalid după două încercări |
| 503 | Serviciul Ollama indisponibil sau eroare de comunicare |

## 8. API REST

| Metodă | Endpoint | Funcționalitate |
|---|---|---|
| GET | /api/health | Verificarea backend-ului |
| GET | /api/ai/status | Verificarea serviciului Ollama |
| POST | /api/ai/gifts | Generarea recomandărilor |
| GET | /api/favorites | Vizualizarea favoritelor |
| POST | /api/favorites/{gift_id} | Adăugarea unui cadou |
| DELETE | /api/favorites/{gift_id} | Ștergerea unui cadou |

Documentația interactivă a API-ului este disponibilă
prin Swagger la http://localhost:8000/docs.

## 9. Baza de date

Cadourile favorite sunt stocate în tabelul favorite_gift.

| Atribut | Tip | Descriere |
|---|---|---|
| id | Integer | Cheie primară |
| gift_id | Integer | Identificator unic al cadoului |
| created_at | DateTime | Data adăugării la favorite |

Detaliile cadourilor sunt preluate din catalogul
aplicației, fără duplicarea acestora în tabelul
de favorite.

## 10. Diagrame UML

Modelarea aplicației a fost realizată utilizând draw.io.

Diagramele se găsesc în folderul docs/diagrame,
în format editabil DRAWIO și format imagine PNG.

- Diagrama cazurilor de utilizare.
- Diagrama de clase.
- Diagrama de activitate.
- Diagrama de secvență.
- Diagrama de componente.

## 11. Instalarea și pornirea aplicației

### Cerințe

- Git
- Docker Desktop
- Ollama
- Modelul qwen2.5:3b

### Descărcarea modelului

```bash
ollama pull qwen2.5:3b
```

Ollama și Docker Desktop trebuie să fie pornite.

În fișierul .env se configurează modelul Ollama
qwen2.5:3b, conexiunea la baza de date și porturile.

Din folderul principal al proiectului se execută:

```bash
docker compose up -d --build
```

### Accesarea aplicației

| Serviciu | Adresă |
|---|---|
| Frontend React | http://localhost:5173 |
| Swagger FastAPI | http://localhost:8000/docs |
| PostgreSQL | localhost:5432 |
| Ollama | localhost:11434 |

### Pornirile ulterioare

```bash
docker compose up -d
```

### Oprirea aplicației

```bash
docker compose stop
```

## 12. Structura proiectului

```text
GiftAI/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── routers/
│   │   │   ├── ai.py
│   │   │   └── favorites.py
│   │   └── services/
│   │       ├── llm.py
│   │       └── gift_catalog.py
│   └── alembic/
├── frontend/
│   └── src/
│       ├── App.jsx
│       ├── App.css
│       ├── api.js
│       └── pages/
│           ├── HomePage.jsx
│           ├── AssistantPage.jsx
│           └── FavoritesPage.jsx
├── docker/
├── docs/
│   └── diagrame/
├── compose.yaml
├── .env
└── README.md
```

Structura prezintă principalele fișiere relevante
pentru funcționalitățile GiftAI.

## 13. Testarea aplicației

Testarea urmărește:

- Generarea recomandărilor pentru interese diferite.
- Respectarea bugetului.
- Relevanța cadourilor recomandate.
- Validarea datelor introduse.
- Gestionarea răspunsurilor invalide.
- Gestionarea indisponibilității serviciului Ollama.
- Adăugarea și ștergerea favoritelor.
- Persistența datelor.
- Timpul de răspuns al modelului de limbaj.

Rezultatele testelor IA sunt documentate separat.

## 14. Limitările aplicației

- Catalogul de cadouri este predefinit și limitat.
- Prețurile sunt orientative, nu sunt preluate
  în timp real din magazine.
- Calitatea recomandărilor depinde de criteriile
  introduse și de performanța modelului.
- Modelul poate produce răspunsuri invalide,
  motiv pentru care este necesară validarea.
- Timpul de răspuns depinde de resursele calculatorului.
- Bugetul reprezintă limita pentru fiecare recomandare,
  nu costul total al celor trei cadouri.
- Aplicația nu realizează achiziții online.

## 15. Dezvoltări ulterioare

- Extinderea catalogului de cadouri.
- Introducerea conturilor de utilizator.
- Integrarea unor cataloage de produse reale.
- Îmbunătățirea algoritmului de recomandare.
- Compararea mai multor modele de limbaj.
- Personalizarea recomandărilor pe baza istoricului.

## 16. Concluzii

GiftAI demonstrează integrarea unui model de limbaj
local într-o aplicație web completă, utilizând
tehnologii moderne de dezvoltare software.

Combinarea filtrării catalogului cu inteligența
artificială și validarea răspunsurilor permite
obținerea unor recomandări controlate și personalizate.

Proiectul îmbină conceptele de inginerie software,
modelare UML, baze de date, dezvoltare web și
inteligență artificială.

## 17. Proveniența proiectului

Aplicația GiftAI a fost dezvoltată pornind de la
șablonul pus la dispoziție în cadrul laboratoarelor:

https://github.com/cezarpapara/is-ia-template-ifr3-2026-2027

Ramura de dezvoltare: ciprian.andrei