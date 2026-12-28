from django.http import JsonResponse


def test_api(request):
    data = {
        "message": "Welcome to Luvora",
        "status": "success"
    }

    return JsonResponse(data)