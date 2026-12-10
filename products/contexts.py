from .models import Category


def media_categories(request):
    return {
        'media_categories': Category.objects.all()
    }