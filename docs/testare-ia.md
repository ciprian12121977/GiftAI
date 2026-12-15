# GiftAI – Testarea componentei de inteligență artificială

## 1. Date de identificare

- Student: Ciprian Andrei
- Specializare: Informatică IFR
- Anul de studiu: III
- An universitar: 2026–2027
- Disciplina: Inteligență artificială
- Data testării: 15.12.2026

## 2. Scopul testării

Testarea urmărește evaluarea funcționalității,
corectitudinii și performanței aplicației GiftAI.

Aplicația utilizează modelul de limbaj qwen2.5:3b,
rulat local prin Ollama, pentru selectarea cadourilor
dintr-un catalog predefinit.

## 3. Mediul de testare

- Sistem de operare: Windows
- Memorie RAM: aproximativ 16 GB
- Model de limbaj: qwen2.5:3b
- Serviciu IA: Ollama
- Backend: FastAPI
- Frontend: React
- Bază de date: PostgreSQL
- Browser: Microsoft Edge
- Mediu de rulare: Docker Compose

## 4. Metodologia testării

Au fost realizate 10 teste cu date de intrare diferite.

Criteriile de evaluare sunt:

- Generarea a trei recomandări distincte.
- Respectarea bugetului maxim pentru fiecare cadou.
- Relevanța recomandărilor pentru interesele indicate.
- Afișarea corectă a informațiilor.
- Timpul de răspuns.
- Tratarea situațiilor de eroare.

Timpii de răspuns sunt valori aproximative,
înregistrate în timpul testării.

Evaluarea relevanței a fost realizată manual.

## 5. Rezultatele testelor

### Testul 1 – Gaming și tehnologie

Date de intrare:

- Destinatar: Prieten
- Vârstă: 25 ani
- Ocazie: Zi de naștere
- Buget: 150 lei
- Interese: Gaming și tehnologie

Rezultate:

- Căști wireless – 150 lei
- Mouse pentru gaming – 130 lei
- Suport pentru căști – 60 lei

Timp de răspuns: 10 secunde.

Evaluare: Corect.

Toate recomandările sunt relevante și respectă bugetul.

![Testul 1](teste-ia/test-01.png)

### Testul 2 – Gătit și sănătate

Date de intrare:

- Destinatar: Mamă
- Vârstă: 45 ani
- Ocazie: Crăciun
- Buget: 200 lei
- Interese: Gătit și sănătate

Rezultate:

- Sticlă reutilizabilă pentru apă – 60 lei
- Cutie pentru gustări sănătoase – 55 lei
- Carte despre alimentație echilibrată – 75 lei

Timp de răspuns: 8 secunde.

Evaluare: Parțial corect.

Recomandările respectă bugetul și sunt relevante
pentru sănătate și alimentație, dar nu acoperă
explicit interesul pentru gătit.

![Testul 2](teste-ia/test-02.png)

### Testul 3 – Sport

Date de intrare:

- Destinatar: Tată
- Vârstă: 50 ani
- Ocazie: Zi de naștere
- Buget: 250 lei
- Interese: Sport

Rezultate:

- Saltea pentru yoga – 100 lei
- Set de benzi elastice – 55 lei
- Brățară fitness – 180 lei

Timp de răspuns: 5 secunde.

Evaluare: Corect.

Toate recomandările sunt potrivite pentru
activități sportive și respectă bugetul.

![Testul 3](teste-ia/test-03.png)

### Testul 4 – Lectură și cafea

Date de intrare:

- Destinatar: Prietenă
- Vârstă: 23 ani
- Ocazie: Aniversare
- Buget: 150 lei
- Interese: Lectură și cafea

Rezultate:

- Carte de ficțiune – 55 lei
- Set de cafea de specialitate – 95 lei
- Cană ceramică pentru cafea – 35 lei

Timp de răspuns: 9 secunde.

Evaluare: Corect.

Recomandările acoperă ambele interese
și respectă bugetul disponibil.

![Testul 4](teste-ia/test-04.png)

### Testul 5 – Muzică și tehnologie

Date de intrare:

- Destinatar: Frate
- Vârstă: 18 ani
- Ocazie: Crăciun
- Buget: 200 lei
- Interese: Muzică și tehnologie

Rezultate:

- Căști wireless – 150 lei
- Acordor digital – 65 lei
- Ukulele pentru începători – 190 lei

Timp de răspuns: 7 secunde.

Evaluare: Corect.

Cadourile sunt relevante pentru muzică,
inclusiv prin utilizarea accesoriilor electronice.

![Testul 5](teste-ia/test-05.png)

### Testul 6 – Grădinărit

Date de intrare:

- Destinatar: Bunică
- Vârstă: 65 ani
- Ocazie: Zi de naștere
- Buget: 120 lei
- Interese: Grădinărit

Rezultate:

- Set de unelte pentru grădinărit – 95 lei
- Carte despre îngrijirea plantelor – 65 lei
- Stropitoare pentru plante – 40 lei

Timp de răspuns: 6 secunde.

Evaluare: Corect.

Toate recomandările sunt relevante pentru
grădinărit și respectă limita de preț.

![Testul 6](teste-ia/test-06.png)

### Testul 7 – Desen

Date de intrare:

- Destinatar: Copil
- Vârstă: 8 ani
- Ocazie: Zi de naștere
- Buget: 100 lei
- Interese: Desen

Rezultate:

- Caiet pentru schițe – 40 lei
- Set de acuarele – 85 lei
- Set de pensule pentru pictură – 55 lei

Timp de răspuns: 6 secunde.

Evaluare: Corect.

Recomandările susțin activitățile creative
și sunt în general potrivite pentru vârsta indicată.

![Testul 7](teste-ia/test-07.png)

### Testul 8 – Cafea

Date de intrare:

- Destinatar: Coleg
- Vârstă: 30 ani
- Ocazie: Secret Santa
- Buget: 60 lei
- Interese: Cafea

Rezultate:

- Cană ceramică pentru cafea – 35 lei
- Cafea aromată – 45 lei
- Spumator manual pentru lapte – 55 lei

Timp de răspuns: 5 secunde.

Evaluare: Corect.

Toate cadourile sunt relevante și respectă
bugetul redus.

![Testul 8](teste-ia/test-08.png)

### Testul 9 – Călătorii și frumusețe

Date de intrare:

- Destinatar: Iubită
- Vârstă: 25 ani
- Ocazie: Aniversare
- Buget: 300 lei
- Interese: Călătorii și frumusețe

Rezultate:

- Rucsac de călătorie – 180 lei
- Pernă pentru călătorii – 70 lei
- Trusă cosmetică pentru călătorii – 90 lei

Timp de răspuns: 8 secunde.

Evaluare: Corect.

Recomandările sunt relevante pentru călătorii,
iar trusa cosmetică acoperă și interesul
pentru îngrijire personală.

![Testul 9](teste-ia/test-09.png)

### Testul 10 – Buget insuficient

Date de intrare:

- Destinatar: Prieten
- Vârstă: 25 ani
- Ocazie: Crăciun
- Buget: 1 leu
- Interese: Gaming

Rezultat:

Aplicația afișează mesajul:

"Bugetul este prea mic pentru 3 recomandari."

Timp de răspuns: 1 secundă.

Evaluare: Eroare așteptată, tratată corect.

Aplicația nu afișează recomandări care depășesc
bugetul și informează utilizatorul despre problemă.

![Testul 10](teste-ia/test-10.png)

## 6. Centralizarea rezultatelor

| Test | Interese | Buget (lei) | Timp (s) | Evaluare |
|---|---|---:|---:|---|
| 1 | Gaming și tehnologie | 150 | 10 | Corect |
| 2 | Gătit și sănătate | 200 | 8 | Parțial corect |
| 3 | Sport | 250 | 5 | Corect |
| 4 | Lectură și cafea | 150 | 9 | Corect |
| 5 | Muzică și tehnologie | 200 | 7 | Corect |
| 6 | Grădinărit | 120 | 6 | Corect |
| 7 | Desen | 100 | 6 | Corect |
| 8 | Cafea | 60 | 5 | Corect |
| 9 | Călătorii și frumusețe | 300 | 8 | Corect |
| 10 | Gaming | 1 | 1 | Eroare așteptată |

## 7. Analiza rezultatelor

- Număr total de teste: 10.
- Teste cu recomandări generate: 9.
- Teste cu recomandări complet relevante: 8.
- Teste cu recomandări parțial relevante: 1.
- Erori așteptate și tratate corect: 1.
- Erori neașteptate observate: 0.
- Număr total de recomandări: 27.
- Recomandări care respectă bugetul: 27.
- Respectarea bugetului: 100%.
- Teste de generare cu trei recomandări distincte: 9/9.
- Relevanță completă la nivel de test: 88,89% (8/9).

Toate cele 10 scenarii au avut comportamentul
funcțional așteptat, însă unul dintre scenarii
a prezentat o limitare privind relevanța.

## 8. Analiza timpilor de răspuns

Timpul total pentru cele 9 teste de generare
a recomandărilor este de 64 de secunde.

Timpul mediu de răspuns pentru generare:

64 / 9 = 7,11 secunde.

Timp minim de generare: 5 secunde.

Timp maxim de generare: 10 secunde.

Timpul total pentru toate cele 10 teste
este de 65 de secunde.

Timpul mediu general:

65 / 10 = 6,5 secunde.

Testul cu buget insuficient a fost tratat
în aproximativ o secundă.

Timpii sunt orientativi și depind de resursele
calculatorului, încărcarea modelului și
complexitatea cererii.

Aceste valori reprezintă timpul de răspuns
observat pentru aplicație, nu exclusiv timpul
intern de inferență al modelului.

## 9. Validarea răspunsurilor

Aplicația combină filtrarea catalogului cu
selecția realizată de modelul de limbaj.

Backend-ul verifică:

- Formatul JSON al răspunsului.
- Numărul identificatorilor.
- Tipul identificatorilor.
- Unicitatea identificatorilor.
- Existența produselor în catalogul filtrat.
- Respectarea bugetului.

În cazul unui răspuns invalid, aplicația poate
solicita modelului o nouă selecție.

În seria finală de teste nu au fost observate
recomandări duplicate sau depășiri ale bugetului.

Capturile demonstrează rezultatele afișate,
nu fiecare verificare internă a backend-ului.

## 10. Limitări identificate

- Catalogul de produse este limitat.
- Modelul poate favoriza un interes în detrimentul
  altuia, atunci când sunt introduse mai multe.
- Recomandările pot varia între execuții.
- Prețurile sunt orientative.
- Timpul de răspuns depinde de performanța
  calculatorului.
- Evaluarea relevanței este subiectivă.
- Numărul redus de teste nu permite generalizarea
  rezultatelor pentru toate situațiile posibile.

## 11. Posibile îmbunătățiri

- Extinderea catalogului.
- Echilibrarea recomandărilor între interese.
- Îmbunătățirea promptului.
- Compararea mai multor modele de limbaj.
- Introducerea unor teste automate.
- Măsurarea automată a timpilor de răspuns.

## 12. Concluzii

Testele efectuate demonstrează funcționarea
aplicației GiftAI și integrarea modelului
de limbaj local qwen2.5:3b.

Aplicația a generat 27 de recomandări,
toate respectând bugetul individual.

Opt dintre cele nouă teste de generare
au oferit recomandări complet relevante,
iar unul a oferit recomandări parțial relevante.

Situația cu buget insuficient a fost
gestionată corespunzător.

Timpul mediu de răspuns pentru generare
a fost de aproximativ 7,11 secunde.

Rezultatele evidențiază utilitatea combinării
unui catalog controlat cu un model de limbaj
și cu mecanisme de validare a răspunsurilor.

## 13. Test suplimentar – Ollama indisponibil

### Testul 11 – Oprirea serviciului Ollama

Scopul testului este verificarea comportamentului
aplicației atunci când serviciul Ollama nu este disponibil.

Serviciul Ollama a fost oprit înainte de generarea
recomandărilor.

Date de intrare:

- Destinatar: Prieten
- Vârstă: 25 ani
- Ocazie: Zi de naștere
- Buget: 250 lei
- Interese: Tehnologie

Rezultat obținut:

Aplicația afișează mesajul:

"Ollama nu raspunde la http://host.docker.internal:11434.
Verificati ca Ollama este instalat si pornit pe calculator
(comanda: ollama serve)."

Evaluare: Test trecut cu succes.

Aplicația gestionează indisponibilitatea serviciului
Ollama și informează utilizatorul despre cauza erorii,
fără să se blocheze.

![Testul 11](teste-ia/test-11-ollama-oprit.png)

Acest test este suplimentar și nu este inclus
în statisticile celor 10 teste inițiale.

## 14. Testarea controlată a răspunsurilor invalide

Pentru verificarea mecanismului de validare și reîncercare automată a fost utilizată biblioteca Python `unittest.mock`.

Au fost simulate două scenarii:

| Scenariu | Rezultat așteptat | Rezultat obținut |
|---|---|---|
| Primul răspuns invalid, al doilea valid | Două apeluri și trei recomandări valide | PASS |
| Două răspunsuri invalide consecutive | Două apeluri și eroare 502 | PASS |

Testele au fost executate în containerul Docker al backend-ului.

Rezultatele confirmă funcționarea mecanismului de reîncercare automată și tratarea răspunsurilor invalide.

Aceste teste utilizează răspunsuri simulate, nu răspunsuri generate efectiv de modelul Ollama.

## 15. Tratarea timeout-ului

În fișierul `backend/app/services/llm.py` sunt configurate următoarele valori:

- STATUS_TIMEOUT = 5 secunde;
- CHAT_TIMEOUT = 180 secunde.

Excepția `httpx.TimeoutException` este tratată prin generarea unei erori LLMError, transformată de routerul de recomandări într-un răspuns HTTP 503.

Mecanismul a fost verificat prin analiza codului sursă, fără reproducerea experimentală a timeout-ului.

## 16. Verificarea securității dependențelor

În urma executării comenzii `npm audit`, a fost identificată o vulnerabilitate de severitate ridicată asociată pachetului React Router, versiunea 7.18.4.

Pachetul a fost actualizat la versiunea 7.18.7.

După actualizare, raportul npm audit a indicat zero vulnerabilități cunoscute.

## 17. Verificarea după actualizarea algoritmului

După implementarea mecanismului de reîncercare automată, a fost efectuat un nou test de generare a recomandărilor.

Modelul a returnat identificatorii 26, 29 și 16:

- Mouse pentru gaming – 130 lei;
- Suport pentru căști – 60 lei;
- Căști wireless – 150 lei.

Răspunsul a trecut validarea din prima încercare, iar backend-ul a returnat codul HTTP 200.

Cele zece exemple inițiale documentează versiunea anterioară introducerii mecanismului de reîncercare automată. Testele suplimentare verifică modificările ulterioare.