from pathlib import Path
from typing import Optional

from fastapi import UploadFile
from PIL import Image

from app.services.model_loader import get_tryon_pipeline
from app.utils.image_utils import (
    load_image_from_upload,
    pil_to_png_bytes,
    resize_garment_to_person,
    paste_garment_center,
)
from app.utils.logger import get_logger

logger = get_logger(__name__)

SWEATER_ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets" / "sweaters"


def _load_sweater_by_id(sweater_id: str) -> Image.Image:
    path = SWEATER_ASSETS_DIR / f"{sweater_id}.png"
    if not path.exists():
        raise FileNotFoundError(f"Sweater asset not found: {path}")
    image = Image.open(path)
    if image.mode != "RGBA":
        image = image.convert("RGBA")
    return image


async def generate_tryon_image(
    person: UploadFile,
    sweater_file: Optional[UploadFile] = None,
    sweater_id: Optional[str] = None,
) -> bytes:
    """Generate a virtual try‑on image.

    If a TryOnDiffusion pipeline is available, use it. Otherwise,
    fall back to a simple overlay‑based placeholder so everything
    works end‑to‑end until the model is plugged in.
    """
    person_img = load_image_from_upload(person)

    if sweater_file is not None:
        garment_img = load_image_from_upload(sweater_file)
    elif sweater_id is not None:
        garment_img = _load_sweater_by_id(sweater_id)
    else:
        raise ValueError("Either sweater_file or sweater_id must be provided.")

    pipeline = get_tryon_pipeline()

    if pipeline is None:
        logger.info("No TryOn pipeline – using overlay placeholder.")
        garment_resized = resize_garment_to_person(garment_img, person_img)
        out = paste_garment_center(person_img, garment_resized)
        return pil_to_png_bytes(out)

    # --- Example shape of a real pipeline call (pseudo‑code) ---
    # This depends on your specific TryOnDiffusion implementation.
    # You will likely have to adapt it to the expected inputs.
    #
    # result = pipeline(
    #     person_image=person_img,
    #     garment_image=garment_img,
    # )
    # out_img = result.images[0]
    # return pil_to_png_bytes(out_img)
    #
    # For now we just log and fall back to the placeholder.

    logger.warning(
        "TryOn pipeline is not wired yet – falling back to overlay placeholder."
    )
    garment_resized = resize_garment_to_person(garment_img, person_img)
    out = paste_garment_center(person_img, garment_resized)
    return pil_to_png_bytes(out)
