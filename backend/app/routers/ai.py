import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import Task
from app.schemas import AiStatus, ChatRequest, ChatResponse, SubtasksResponse
from app.services import llm

router = APIRouter(prefix="/ai", tags=["Inteligenta artificiala"])


# GET /api/ai/status - este pornit Ollama? este descarcat modelul?
# Nu da eroare daca Ollama lipseste: raspunde cu "indisponibil" si explicatia.
@router.get("/status", response_model=AiStatus)
def ai_status():
    model = settings.ollama_model
    try:
        models = llm.list_models()
    except llm.LLMError as error:
        return AiStatus(ollama="indisponibil", model=model, models=[], detalii=str(error))

    if llm.is_downloaded(model, models):
        details = f"Modelul '{model}' este descarcat si poate fi folosit."
    else:
        details = f"Ollama ruleaza, dar modelul '{model}' nu este descarcat. Rulati: ollama pull {model}"
    return AiStatus(ollama="disponibil", model=model, models=models, detalii=details)


# POST /api/ai/chat - o intrebare catre model, raspunsul vine ca text
@router.post("/chat", response_model=ChatResponse)
def ai_chat(data: ChatRequest):
    messages = []
    if data.system:
        messages.append({"role": "system", "content": data.system})
    messages.append({"role": "user", "content": data.message})

    try:
        answer = llm.chat(messages)
    except llm.LLMError as error:
        raise HTTPException(status_code=503, detail=str(error))
    return ChatResponse(model=settings.ollama_model, answer=answer)


# Instructiunile pentru model: ce trebuie sa faca si in ce format sa raspunda
SUBTASKS_PROMPT = (
    "Esti un asistent pentru managementul proiectelor software. "
    "Imparte sarcina primita in 3-5 subsarcini concrete, scurte, in limba romana. "
    'Raspunde DOAR cu JSON de forma: {"subtasks": ["subsarcina 1", "subsarcina 2", "subsarcina 3"]}'
)


# POST /api/ai/tasks/{id}/subtasks - modelul propune subsarcini (nu se salveaza in baza de date)
@router.post("/tasks/{task_id}/subtasks", response_model=SubtasksResponse)
def ai_subtasks(task_id: int, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Sarcina {task_id} nu exista.")

    text = f"Proiect: {task.project.name}\nSarcina: {task.title}"
    if task.description:
        text += f"\nDescriere: {task.description}"
    messages = [
        {"role": "system", "content": SUBTASKS_PROMPT},
        {"role": "user", "content": text},
    ]

    try:
        answer = llm.chat(messages, json_format=True)
    except llm.LLMError as error:
        raise HTTPException(status_code=503, detail=str(error))

    subtasks = parse_subtasks(answer)
    if not subtasks:
        raise HTTPException(status_code=502, detail="Modelul nu a raspuns in formatul cerut. Incercati din nou.")
    return SubtasksResponse(task_id=task_id, subtasks=subtasks)


def parse_subtasks(answer: str) -> list[str]:
    """Extrage lista de subsarcini din raspunsul JSON al modelului.

    Modelele mici nu respecta mereu formatul, asa ca acceptam si variante apropiate:
    {"subtasks": ["a", "b"]}, ["a", "b"] sau {"subtasks": [{"title": "a"}, ...]}.
    """
    try:
        data = json.loads(answer)
    except json.JSONDecodeError:
        return []

    if isinstance(data, dict):
        # prima valoare de tip lista din obiect (de obicei cheia "subtasks")
        data = next((value for value in data.values() if isinstance(value, list)), [])
    if not isinstance(data, list):
        return []

    subtasks = []
    for item in data:
        if isinstance(item, dict):
            item = next((value for value in item.values() if isinstance(value, str)), "")
        if isinstance(item, str) and item.strip():
            subtasks.append(item.strip())
    return subtasks[:5]



# ---------- GiftAI ----------

from pydantic import ValidationError
from app.schemas import GiftRequest, GiftResponse
from app.services.gift_catalog import get_relevant_gifts


GIFT_PROMPT = """
You are GiftAI, a gift recommendation assistant.

Select exactly 3 different gifts from the provided catalog.

Rules:
- Consider the recipient's age, interests and occasion.
- Select the most relevant gifts.
- Cover different interests when possible.
- Prefer a diverse selection of gifts.
- Avoid selecting very similar products.
- Choose age-appropriate gifts.
- Use only integer IDs from the provided catalog.
- Never invent products or IDs.
- Never repeat an ID.
- Return only a JSON object.

Required format:
{"ids": [1, 2, 3]}

The numbers above are only an example of the format.
Use actual IDs from the provided catalog.
"""


@router.post("/gifts", response_model=GiftResponse)
def recommend_gifts(data: GiftRequest):

    # Filtram catalogul dupa buget, interese si varsta.
    available_gifts = get_relevant_gifts(
        data.budget,
        data.interests,
        data.age
    )

    if len(available_gifts) < 3:
        raise HTTPException(
            status_code=400,
            detail="Bugetul este prea mic pentru 3 recomandari."
        )

    # Pregatim catalogul transmis modelului.
    catalog = [
        {
            "id": gift["id"],
            "name": gift["name"],
            "category": gift["category"],
            "price": gift["price"]
        }
        for gift in available_gifts
    ]

    gifts_by_id = {
        gift["id"]: gift
        for gift in available_gifts
    }

    user_data = {
        "recipient": data.recipient,
        "age": data.age,
        "occasion": data.occasion,
        "budget": data.budget,
        "interests": data.interests,
        "catalog": catalog
    }

    messages = [
        {
            "role": "system",
            "content": GIFT_PROMPT
        },
        {
            "role": "user",
            "content": json.dumps(
                user_data,
                ensure_ascii=False
            )
        }
    ]

    # Maximum doua incercari.
    for attempt in range(2):

        # Apelam modelul local Ollama.
        try:
            answer = llm.chat(
                messages,
                json_format=True
            )

            print(
                f"OLLAMA - Incercarea {attempt + 1}:",
                repr(answer),
                flush=True
            )

        except llm.LLMError as error:
            raise HTTPException(
                status_code=503,
                detail=str(error)
            )

        # Validam raspunsul generat de model.
        try:
            result = json.loads(answer)
            ids = result["ids"]

            if not isinstance(ids, list):
                raise ValueError()

            if len(ids) != 3:
                raise ValueError()

            if any(type(gift_id) is not int for gift_id in ids):
                raise ValueError()

            if len(set(ids)) != 3:
                raise ValueError()

            if any(gift_id not in gifts_by_id for gift_id in ids):
                raise ValueError()

            recommendations = [
                {
                    "id": gift_id,
                    "name": gifts_by_id[gift_id]["name"],
                    "description": gifts_by_id[gift_id]["description"],
                    "price": gifts_by_id[gift_id]["price"]
                }
                for gift_id in ids
            ]

            # Verificam suplimentar respectarea bugetului.
            if any(
                gift["price"] > data.budget
                for gift in recommendations
            ):
                raise ValueError()

            return GiftResponse(
                model=settings.ollama_model,
                recommendations=recommendations
            )

        except (
            ValueError,
            KeyError,
            TypeError,
            ValidationError
        ):

            # Daca prima incercare este invalida,
            # transmitem modelului un prompt corectiv.
            if attempt == 0:

                messages.append({
                    "role": "assistant",
                    "content": answer
                })

                messages.append({
                    "role": "user",
                    "content": (
                        "Your previous response was invalid. "
                        "Return exactly 3 different integer IDs "
                        "from the provided catalog. "
                        "Valid IDs are: "
                        + json.dumps(list(gifts_by_id))
                        + '. Return only JSON with the key "ids".'
                    )
                })

                print(
                    "Selectie invalida. Reincercam.",
                    flush=True
                )

    # Ambele incercari au esuat.
    raise HTTPException(
        status_code=502,
        detail=(
            "Modelul nu a generat o selectie valida "
            "dupa doua incercari."
        )
    )