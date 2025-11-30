from io import BytesIO
from typing import Tuple
from PIL import Image


def load_image_from_upload(upload_file) -> Image.Image:
    """Load a PIL image from a FastAPI UploadFile."""
    image = Image.open(upload_file.file)
    if image.mode != "RGBA":
        image = image.convert("RGBA")
    return image


def pil_to_png_bytes(image: Image.Image) -> bytes:
    """Convert a PIL image into PNG bytes."""
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer.read()


def resize_garment_to_person(
    garment: Image.Image, person: Image.Image, scale: float = 0.7
) -> Image.Image:
    """Very naive resize of garment relative to person width.

    This is just a placeholder. A real TryOnDiffusion pipeline will
    handle geometry and warping; this is only useful as a visual stub.
    """
    target_width = int(person.width * scale)
    aspect = garment.height / garment.width
    target_height = int(target_width * aspect)
    return garment.resize((target_width, target_height), Image.LANCZOS)


def paste_garment_center(
    person: Image.Image, garment: Image.Image, y_offset_ratio: float = 0.25
) -> Image.Image:
    """Naively paste the garment onto the person's torso center.

    This function is purely a stand‑in while wiring the TryOnDiffusion
    pipeline. Replace with model inference once ready.
    """
    out = person.copy()

    x = (person.width - garment.width) // 2
    y = int(person.height * y_offset_ratio)
    out.alpha_composite(garment, dest=(x, y))
    return out
