import logging

from django.db import DatabaseError
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .models import ResearchRun
from .services.optimizer import optimize

logger = logging.getLogger(__name__)

def get_research():
    return ResearchRun.objects.filter(pk=1).first()

def unavailable():
    return JsonResponse(
        {
            "message": "Data penelitian belum tersedia. Jalankan import_research terlebih dahulu."
        },
        status=503
    )

def database_unavailable():
    return JsonResponse(
        {
            "message": "Database belum dapat diakses."
        },
        status=503
    )

@require_GET
def health(request):
    try:
        data_ready = ResearchRun.objects.exists()

    except DatabaseError:
        logger.exception("Pemeriksaan database gagal.")

        return JsonResponse(
            {
                "status": "unavailable",
                "database": "unavailable",
                "research": "unknown"
            },
            status=503
        )

    return JsonResponse({
        "status": "ok",
        "database": "connected",
        "research": "ready" if data_ready else "not_imported"
    })

@require_GET
def research(request):
    try:
        run = get_research()

    except DatabaseError:
        logger.exception("Gagal mengambil data penelitian.")

        return database_unavailable()

    if run is None:
        return unavailable()

    return JsonResponse({
        **run.payload,
        "updated_at": run.updated_at.isoformat()
    })

@require_GET
def simulate(request, product_id):
    try:
        max_discount = int(
            request.GET.get("max_discount", "80")
        )

        if not 0 <= max_discount <= 80:
            raise ValueError

    except (TypeError, ValueError):
        return JsonResponse(
            {
                "message": "Diskon maksimum harus berada antara 0% dan 80%."
            },
            status=400
        )

    try:
        run = get_research()

    except DatabaseError:
        logger.exception("Gagal mengambil data simulasi.")

        return database_unavailable()

    if run is None:
        return unavailable()

    product = next(
        (
            item
            for item in run.payload["products"]
            if item["id"] == product_id
        ),
        None
    )

    if product is None:
        return JsonResponse(
            {
                "message": "Produk tidak ditemukan."
            },
            status=404
        )

    try:
        result = optimize(
            product,
            max_discount
        )

    except ValueError as exc:
        return JsonResponse(
            {
                "message": str(exc)
            },
            status=400
        )

    return JsonResponse({
        "product": product,
        "max_discount": max_discount,
        **result
    })