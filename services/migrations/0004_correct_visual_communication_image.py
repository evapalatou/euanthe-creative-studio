from django.db import migrations


WRONG_PATH = (
    'image/euanthe/previews/'
    '3533ee5063654542bddfb9d1a7ce9673.jpg'
)

CORRECT_PATH = (
    'image/euanthe/previews/'
    '3533ee5653654542bddfb9d1a7ce9673.jpg'
)


def correct_image_path(apps, schema_editor):
    Service = apps.get_model('services', 'Service')

    service = Service.objects.filter(
        name='Visual Communication'
    ).first()

    if service and service.example_image_1.name in ('', WRONG_PATH):
        service.example_image_1 = CORRECT_PATH
        service.save(update_fields=['example_image_1'])


class Migration(migrations.Migration):

    dependencies = [
        ('services', '0003_populate_service_example_images'),
    ]

    operations = [
        migrations.RunPython(
            correct_image_path,
            migrations.RunPython.noop,
        ),
    ]