from ninja import Router, Schema

router = Router()


class Health(Schema):
    status: str


@router.get("/health", response=Health)
def health(request):
    return {"status": "ok"}
