from typing import Any, Optional
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)

_TRYON_PIPELINE: Optional[Any] = None


def get_tryon_pipeline() -> Optional[Any]:
    """Return a singleton TryOnDiffusion‑style pipeline instance.

    For now this is a stub. Once you have selected a specific
    TryOnDiffusion implementation / Hugging Face repo, you can
    implement the loading logic here, e.g.:

        from diffusers import StableDiffusionPipeline
        from huggingface_hub import snapshot_download

        def _load_pipeline():
            model_id = settings.tryon_model_id
            ...

    The rest of the code is already wired to call this function.
    If it returns None, the backend will fall back to a simple
    overlay‑based placeholder so the API stays usable.
    """
    global _TRYON_PIPELINE
    if _TRYON_PIPELINE is not None:
        return _TRYON_PIPELINE

    if not settings.tryon_model_id:
        logger.warning(
            "TRYON_MODEL_ID not set – running in overlay placeholder mode."
        )
        return None

    # TODO: implement real model loading here.
    logger.warning(
        "TryOn pipeline loading not implemented yet. "
        "Implement it in app.services.model_loader.get_tryon_pipeline()."
    )
    return None
