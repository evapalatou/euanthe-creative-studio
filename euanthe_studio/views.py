from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.core.exceptions import PermissionDenied


def handler404(request, exception):
    """ Error Handler 404 - Page Not Found """
    return render(request, "errors/404.html", status=404)

def handler403(request, exception):
    """ Error Handler 403 - Permission Denied """
    return render(request, "errors/403.html", status=403)

def robots_txt(request):
    """ Serve the physical robots.txt file """
    robots_file = settings.BASE_DIR / 'robots.txt'

    with open(robots_file, 'r', encoding='utf-8') as file:
        content = file.read()

    return HttpResponse(content, content_type='text/plain')

def test_403(request):
    """Temporarily trigger a 403 Forbidden response for testing."""
    raise PermissionDenied
