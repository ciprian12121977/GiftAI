
# Catalogul de cadouri GiftAI.
# Preturile sunt orientative si sunt exprimate in lei.


PRODUCTS = [
    # Lectură
    (1, "Carte de ficțiune", "lectura", 55,
     "O poveste captivantă pentru momentele de relaxare."),
    (2, "Lampă LED pentru citit", "lectura", 65,
     "Oferă lumină confortabilă pentru lectura de seară."),
    (3, "Jurnal de lectură", "lectura", 45,
     "Ideal pentru notarea impresiilor despre cărțile citite."),
    (4, "Set de semne de carte", "lectura", 25,
     "Un accesoriu practic pentru iubitorii de cărți."),
    (5, "Suport reglabil pentru cărți", "lectura", 85,
     "Permite lectura într-o poziție mai confortabilă."),

    # Gătit
    (6, "Cântar digital de bucătărie", "gatit", 65,
     "Ajută la măsurarea precisă a ingredientelor și porțiilor."),
    (7, "Carte de rețete sănătoase", "gatit", 80,
     "Oferă inspirație pentru preparate gustoase și echilibrate."),
    (8, "Set de ustensile din silicon", "gatit", 90,
     "Accesorii practice pentru prepararea mâncărurilor."),
    (9, "Set de caserole din sticlă", "gatit", 120,
     "Ideal pentru organizarea și păstrarea alimentelor."),
    (10, "Șorț de bucătărie personalizat", "gatit", 60,
     "Un cadou personal și practic pentru pasionații de gătit."),

    # Sport și sănătate
    (11, "Saltea pentru yoga", "sport", 100,
     "Potrivită pentru yoga și exerciții fizice acasă."),
    (12, "Set de benzi elastice", "sport", 55,
     "Permite realizarea unor exerciții fizice variate."),
    (13, "Sticlă reutilizabilă pentru apă", "sanatate", 60,
     "Încurajează hidratarea pe parcursul zilei."),
    (14, "Rolă pentru masaj muscular", "sport", 85,
     "Utilă pentru relaxarea musculară după antrenamente."),
    (15, "Brățară fitness", "sport", 180,
     "Permite monitorizarea activității fizice zilnice."),

    # Tehnologie
    (16, "Căști wireless", "tehnologie", 150,
     "Oferă libertate de mișcare în timpul ascultării muzicii."),
    (17, "Baterie externă", "tehnologie", 110,
     "Utilă pentru încărcarea telefonului în deplasare."),
    (18, "Suport pentru telefon", "tehnologie", 45,
     "Menține telefonul într-o poziție comodă pe birou."),
    (19, "Mouse wireless", "tehnologie", 80,
     "Un accesoriu practic pentru lucrul la calculator."),
    (20, "Boxă Bluetooth portabilă", "tehnologie", 160,
     "Permite ascultarea muzicii acasă sau în deplasare."),

    # Călătorii
    (21, "Pernă pentru călătorii", "calatorii", 70,
     "Oferă confort suplimentar în timpul deplasărilor."),
    (22, "Organizator pentru bagaje", "calatorii", 90,
     "Ajută la organizarea eficientă a hainelor în bagaj."),
    (23, "Rucsac de călătorie", "calatorii", 180,
     "Practic pentru excursii și deplasări de scurtă durată."),
    (24, "Jurnal de călătorie", "calatorii", 50,
     "Păstrează amintirile și impresiile din vacanțe."),
    (25, "Hartă răzuibilă a lumii", "calatorii", 95,
     "Permite marcarea destinațiilor vizitate."),

    # Gaming
    (26, "Mouse pentru gaming", "gaming", 130,
     "Un accesoriu pentru precizie și confort în jocuri."),
    (27, "Mousepad XXL", "gaming", 65,
     "Oferă o suprafață generoasă pentru mouse și tastatură."),
    (28, "Căști pentru gaming", "gaming", 180,
     "Potrivite pentru jocuri și comunicarea cu alți jucători."),
    (29, "Suport pentru căști", "gaming", 60,
     "Ajută la organizarea accesoriilor de pe birou."),
    (30, "Tastatură mecanică", "gaming", 250,
     "Oferă o experiență tactilă plăcută în timpul jocurilor."),

    # Muzică
    (31, "Album muzical pe vinil", "muzica", 120,
     "Un cadou de colecție pentru iubitorii de muzică."),
    (32, "Suport pentru partituri", "muzica", 90,
     "Util pentru studiul și interpretarea pieselor muzicale."),
    (33, "Set de pene pentru chitară", "muzica", 30,
     "Accesorii practice pentru pasionații de chitară."),
    (34, "Acordor digital", "muzica", 65,
     "Ajută la acordarea precisă a instrumentelor compatibile."),
    (35, "Ukulele pentru începători", "muzica", 190,
     "Un instrument potrivit pentru explorarea muzicii."),

    # Îngrijire și relaxare
    (36, "Set de îngrijire personală", "ingrijire", 100,
     "O alegere pentru momentele dedicate îngrijirii personale."),
    (37, "Lumânare parfumată", "relaxare", 45,
     "Creează o atmosferă plăcută și relaxantă."),
    (38, "Difuzor de arome", "relaxare", 110,
     "Contribuie la crearea unei atmosfere confortabile acasă."),
    (39, "Halat de baie", "relaxare", 150,
     "Oferă confort în momentele de relaxare."),
    (40, "Set de ceaiuri aromate", "relaxare", 60,
     "Permite descoperirea unor arome și gusturi diferite."),

    # Grădinărit
    (41, "Set de unelte pentru grădinărit", "gradinarit", 95,
     "Util pentru plantarea și îngrijirea florilor."),
    (42, "Kit pentru cultivarea plantelor aromatice", "gradinarit", 75,
     "Permite cultivarea plantelor aromatice chiar acasă."),
    (43, "Ghiveci decorativ", "gradinarit", 50,
     "Completează decorul locuinței cu un element natural."),
    (44, "Carte despre îngrijirea plantelor", "gradinarit", 65,
     "Oferă informații utile pentru pasionații de plante."),
    (45, "Stropitoare pentru plante", "gradinarit", 40,
     "Un accesoriu practic pentru udarea plantelor."),

    # Artă și creativitate
    (46, "Set de acuarele", "arta", 85,
     "Încurajează exprimarea artistică prin culoare."),
    (47, "Caiet pentru schițe", "arta", 40,
     "Ideal pentru desen și dezvoltarea ideilor creative."),
    (48, "Set de creioane colorate", "arta", 70,
     "Potrivit pentru desen, ilustrații și activități creative."),
    (49, "Kit de pictură pe numere", "arta", 90,
     "O activitate creativă și relaxantă pentru timpul liber."),
    (50, "Set de pensule pentru pictură", "arta", 55,
     "Accesorii utile pentru realizarea lucrărilor artistice."),

    # Cafea
    (51, "Set de cafea de specialitate", "cafea", 95,
     "Oferă ocazia de a descoperi arome noi de cafea."),
    (52, "Presă franceză pentru cafea", "cafea", 85,
     "Permite prepararea simplă a cafelei acasă."),
    (53, "Cană termoizolantă", "cafea", 70,
     "Păstrează băuturile calde pentru mai mult timp."),
    (54, "Râșniță manuală pentru cafea", "cafea", 120,
     "Permite măcinarea boabelor înainte de preparare."),
    (55, "Set de cești pentru espresso", "cafea", 65,
     "Completează ritualul zilnic al iubitorilor de cafea."),

    # Jocuri și cadouri generale
    (56, "Joc de societate", "jocuri", 110,
     "O activitate distractivă alături de familie și prieteni."),
    (57, "Puzzle de 1000 de piese", "jocuri", 65,
     "O activitate relaxantă care stimulează concentrarea."),
    (58, "Album foto", "general", 60,
     "Păstrează amintirile și fotografiile importante."),
    (59, "Ramă foto personalizată", "general", 50,
     "Un cadou sentimental pentru o fotografie specială."),
    (60, "Cutie de praline", "general", 45,
     "Un cadou dulce, potrivit pentru numeroase ocazii."),

         # Cadouri suplimentare pentru iubitorii de cafea
    (61, "Cană ceramică pentru cafea", "cafea", 35,
     "Potrivită pentru savurarea cafelei în fiecare dimineață."),
    (62, "Cafea aromată", "cafea", 45,
     "O alegere gustoasă pentru iubitorii de cafea."),
    (63, "Spumator manual pentru lapte", "cafea", 55,
     "Permite prepararea băuturilor cu spumă de lapte."),

    # Frumusețe și îngrijire
    (64, "Set de pensule pentru machiaj", "ingrijire", 85,
     "Accesorii practice pentru rutina de machiaj."),
    (65, "Organizator pentru cosmetice", "ingrijire", 75,
     "Păstrează produsele cosmetice ordonate."),
    (66, "Trusă cosmetică pentru călătorii", "ingrijire", 90,
     "Utilă pentru transportarea produselor de îngrijire."),

    # Jocuri pentru copii
    (67, "Puzzle pentru copii de 100 de piese", "jocuri", 45,
     "Stimulează atenția și răbdarea prin joacă."),
    (68, "Joc de memorie pentru copii", "jocuri", 50,
     "Dezvoltă memoria și capacitatea de concentrare."),
    (69, "Set de construcție pentru copii", "jocuri", 85,
     "Încurajează imaginația și creativitatea."),

    # Sănătate
    (70, "Cutie pentru gustări sănătoase", "sanatate", 55,
     "Utilă pentru transportarea gustărilor zilnice."),
    (71, "Carte despre alimentație echilibrată", "sanatate", 75,
     "Oferă informații despre obiceiuri alimentare echilibrate."),
    (72, "Recipient pentru apă cu marcaje", "sanatate", 65,
     "Ajută la urmărirea consumului zilnic de apă."),
]


GIFT_CATALOG = [
    {
        "id": product_id,
        "name": name,
        "category": category,
        "price": price,
        "description": description,
    }
    for product_id, name, category, price, description in PRODUCTS
]



def get_affordable_gifts(budget: float) -> list[dict]:
    """Returneaza doar cadourile care respecta bugetul."""
    return [
        gift for gift in GIFT_CATALOG
        if gift["price"] <= budget
    ]


import unicodedata


CATEGORY_KEYWORDS = {
    "lectura": ["lectura", "citit", "carti", "literatura", "romane"],
    "gatit": ["gatit", "bucatarie", "retete", "culinar", "prajituri"],
    "sport": ["sport", "fitness", "sala", "alergare", "yoga"],
    "sanatate": ["sanatate", "nutritie", "hidratare", "sanatos"],
    "tehnologie": ["tehnologie", "electronice", "telefon", "calculator"],
    "calatorii": ["calatorii", "vacanta", "excursii", "turism"],
    "gaming": ["gaming", "gamer", "jocuri video", "playstation"],
    "muzica": ["muzica", "chitara", "instrumente", "cantat"],
    "ingrijire": ["ingrijire", "cosmetice", "frumusete"],
    "relaxare": ["relaxare", "odihna", "spa", "ceai"],
    "gradinarit": ["gradinarit", "plante", "flori", "gradina"],
    "arta": ["arta", "pictura", "desen", "creativitate"],
    "cafea": ["cafea", "espresso", "cappuccino"],
    "jocuri": ["jocuri", "puzzle", "board games"],
    "general": ["fotografie", "amintiri", "dulciuri"],
}


def normalize_text(text: str) -> str:
    """Elimina diacriticele pentru compararea textelor."""
    return "".join(
        char
        for char in unicodedata.normalize("NFD", text.lower())
        if unicodedata.category(char) != "Mn"
    )


from difflib import get_close_matches
import re


def get_relevant_gifts(
    budget: float,
    interests: str,
    age: int = 18
) -> list[dict]:

    affordable = get_affordable_gifts(budget)
    normalized_interests = normalize_text(interests)

    # Recunoastem categoriile dupa cuvinte-cheie.
    matched_categories = set()

    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(
            keyword in normalized_interests
            for keyword in keywords
        ):
            matched_categories.add(category)

    # Recunoastem si greselile simple de tastare.
    words = re.findall(r"\w+", normalized_interests)

    for word in words:
        if len(word) < 4:
            continue

        for category, keywords in CATEGORY_KEYWORDS.items():
            matches = get_close_matches(
                word,
                keywords,
                n=1,
                cutoff=0.85
            )

            if matches:
                matched_categories.add(category)

    # Eliminam anumite produse nepotrivite varstei.
    if age < 12:
        affordable = [
            gift for gift in affordable
            if gift["id"] != 57
            and gift["category"] in {
                "arta", "jocuri", "lectura"
            }
        ]
    else:
        affordable = [
            gift for gift in affordable
            if gift["id"] not in {67, 68, 69}
        ]

    # Selectam numai cadourile relevante.
    relevant = [
        gift for gift in affordable
        if gift["category"] in matched_categories
    ]

    # Daca interesele au fost recunoscute,
    # nu trimitem produse din categorii aleatorii.
    if matched_categories:
        return relevant

    # Pentru interese necunoscute folosim
    # catalogul disponibil in limita bugetului.
    return affordable
