from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.db.models import Q

from .models import Report


@require_http_methods(["GET", "POST"])
def submit_report(request):
    if request.method == "POST":
        category = request.POST.get("category")
        description = request.POST.get("description", "").strip()
        latitude = request.POST.get("latitude")
        longitude = request.POST.get("longitude")
        photo = request.FILES.get("photo")

        if not category or not description:
            return render(request, "reports/submit.html", {
                "error": "Category and description are required.",
                "categories": Report.CATEGORY_CHOICES,
                "form": request.POST,
            })

        report = Report(
            category=category,
            description=description,
            photo=photo,
        )
        if latitude and longitude:
            try:
                report.latitude = float(latitude)
                report.longitude = float(longitude)
            except ValueError:
                pass
        report.save()
        return redirect("report_list")

    return render(request, "reports/submit.html", {"categories": Report.CATEGORY_CHOICES})


def report_list(request):
    category = request.GET.get("category")
    search_query = request.GET.get("q", "").strip()
    query = Report.objects.all().order_by("-created_at")
    if category:
        query = query.filter(category=category)
    if search_query:
        query = query.filter(description__icontains=search_query)
    return render(request, "reports/home.html", {
        "reports": query,
        "categories": Report.CATEGORY_CHOICES,
        "active_category": category or "",
        "q": search_query,
    })


def reports_section(request):
    category = request.GET.get("category")
    search_query = request.GET.get("q", "").strip()
    query = Report.objects.all().order_by("-created_at")
    if category:
        query = query.filter(category=category)
    if search_query:
        query = query.filter(description__icontains=search_query)
    return render(request, "reports/reports.html", {
        "reports": query,
        "categories": Report.CATEGORY_CHOICES,
        "active_category": category or "",
        "q": search_query,
    })


def reports_json(request):
    category = request.GET.get("category")
    qs = Report.objects.all()
    if category:
        qs = qs.filter(category=category)
    data = [
        {
            "id": r.id,
            "category": r.category,
            "description": r.description,
            "photo_url": r.photo.url if r.photo else None,
            "latitude": float(r.latitude) if r.latitude is not None else None,
            "longitude": float(r.longitude) if r.longitude is not None else None,
            "created_at": r.created_at.isoformat(),
        }
        for r in qs
    ]
    return JsonResponse({"results": data})


def map_view(request):
    return render(request, "reports/map.html", {
        "categories": Report.CATEGORY_CHOICES,
    })
