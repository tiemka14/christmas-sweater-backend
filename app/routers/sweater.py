from typing import Optional
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import Response

from app.services.tryon_service import generate_tryon_image
from app.utils.logger import get_logger

router = APIRouter(prefix="/sweater", tags=["sweater"])
logger = get_logger(__name__)


@router.post("/tryon", response_class=Response)
async def tryon_endpoint(
    person: UploadFile = File(..., description="Photo of the person"),
    sweater: Optional[UploadFile] = File(
        None, description="Optional sweater/garment image"
    ),
    sweater_id: Optional[str] = Form(
        None, description="Optional sweater ID to use from assets"
    ),
):
    """Virtual try‑on endpoint.

    You must provide either:
    * a `sweater` file upload, OR
    * a `sweater_id` that matches an asset in app/assets/sweaters.
    """
    if sweater is None and not sweater_id:
        raise HTTPException(
            status_code=400,
            detail="Either sweater file or sweater_id must be provided.",
        )

    result_bytes = await generate_tryon_image(
        person=person, sweater_file=sweater, sweater_id=sweater_id
    )
    # Return as image/png so the frontend can read it as a blob
    return Response(content=result_bytes, media_type="image/png")
