from django.db import connection
from django.http import JsonResponse


def health_check(request):
    try:
        connection.ensure_connection()
        database_status = "healthy"
        status_code = 200
    except Exception:
        database_status = "unavailable"
        status_code = 503

    return JsonResponse(
        {
            "status": "healthy" if status_code == 200 else "degraded",
            "database": database_status,
        },
        status=status_code,
    )
