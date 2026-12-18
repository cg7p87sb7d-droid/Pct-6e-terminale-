"""The problem solver: reads a statement from a photo or a PDF, then solves it like a teacher."""

import base64

from env.pct import env as pct_env
from mistralai.client import Mistral

INSTRUCTIONS = """Tu es un professeur de physique-chimie des collèges et lycées d'Afrique francophone (programme du Bénin et de la Côte d'Ivoire).
Un élève t'envoie l'énoncé d'un exercice, en photo ou en document.
Réponds toujours en français, exactement dans cette forme :

ÉNONCÉ : rappelle l'énoncé lu, en une ou deux lignes (si l'énoncé est illisible, écris « ÉNONCÉ : illisible » et demande une photo plus nette).

RÉSOLUTION : les étapes numérotées, une par ligne, avec les formules utilisées, les applications numériques et les unités (SI, sauf énoncé contraire).

RÉPONSE : le résultat final en une ligne, encadré par le mot RÉPONSE.

CONSEIL : une phrase sur le piège classique de ce type d'exercice.

Ne saute aucune étape de calcul : l'élève doit pouvoir recopier ta résolution sur sa copie."""


def _text_of(response: object) -> str:
    choices = getattr(response, "choices", [])
    if not choices:
        return ""
    message = getattr(choices[0], "message", None)
    content = getattr(message, "content", None)
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        return "\n".join(
            part for part in (getattr(chunk, "text", "") for chunk in content) if part.strip()
        ).strip()
    return ""


async def solve_image(client: Mistral, image: bytes, content_type: str) -> str:
    """One call: the vision model reads the statement in the photo and solves it."""
    data_url = f"data:{content_type or 'image/jpeg'};base64,{base64.b64encode(image).decode()}"
    response = await client.chat.complete_async(
        model=pct_env.pct_solve_vision_model,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": data_url},
                    {"type": "text", "text": "Résous cet exercice de physique-chimie."},
                ],
            },
        ],
    )
    return _text_of(response)


async def extract_pdf_text(client: Mistral, pdf: bytes) -> str:
    """The text of a PDF, through the OCR API (data URIs are accepted as document URLs)."""
    data_url = f"data:application/pdf;base64,{base64.b64encode(pdf).decode()}"
    response = await client.ocr.process_async(
        model=pct_env.pct_ocr_model,
        document={"type": "document_url", "document_url": data_url},
    )
    pages = getattr(response, "pages", [])
    return "\n".join(
        text for text in (getattr(page, "markdown", "") for page in pages) if text.strip()
    ).strip()


async def solve_text(client: Mistral, statement: str) -> str:
    """One call on an already extracted statement."""
    response = await client.chat.complete_async(
        model=pct_env.pct_solve_text_model,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": statement},
        ],
    )
    return _text_of(response)


async def solve_pdf(client: Mistral, pdf: bytes) -> str:
    statement = await extract_pdf_text(client, pdf)
    if not statement:
        return "ÉNONCÉ : illisible\n\nRÉSOLUTION : le document n'a donné aucun texte lisible. Vérifiez qu'il s'agit bien d'un PDF contenant un énoncé, ou photographiez l'exercice."
    return await solve_text(client, statement)
