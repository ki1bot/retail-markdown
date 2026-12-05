from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .models import ResearchRun
from .services.optimizer import optimize


def get_research():
    return ResearchRun.objects.filter(
        pk=1
    ).first()


def unavailable():
    return JsonResponse(
        {
            "message": "Data penelitian belum tersedia."
        },
        status=503
    )


@require_GET
def health(request):
    return JsonResponse({
        "status": "ok"
    })


@require_GET
def research(request):
    run = get_research()

    if run is None:
        return unavailable()

    return JsonResponse({
        **run.payload,
        "updated_at": run.updated_at.isoformat()
    })


@require_GET
def simulate(request, product_id):
    run = get_research()

    if run is None:
        return unavailable()

    try:
        max_discount = int(
            request.GET.get(
                "max_discount",
                "80"
            )
        )

        if not 0 <= max_discount <= 80:
            raise ValueError

    except ValueError:
        return JsonResponse(
            {
                "message": (
                    "Diskon maksimum harus berada "
                    "antara 0% dan 80%."
                )
            },
            status=400
        )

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