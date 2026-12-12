from django.db import migrations


INCORRECT_PATHS = (
    '',
    'image/euanthe/previews/3533ee5063654542bddfb9d1a7ce9673.jpg',
    'image/euanthe/previews/3533ee5653654542bddfb9d1a7ce9673.jpg',
)

CORRECT_PATH = (
    'image/euanthe/previews/3533ee5663654542bddfb9d1a7ce9673.jpg'
)


def fix_image_reference(apps, schema_editor):
    Service = apps.get_model('services', 'Service')

    service = Service.objects.filter(
        name='Visual Communication'
    ).first()

    if service and service.example_image_1.name in INCORRECT_PATHS:
        service.example_image_1 = CORRECT_PATH
        service.save(update_fields=['example_image_1'])


class Migration(migrations.Migration):

    dependencies = [
        ('services', '0004_correct_visual_communication_image'),
    ]

    operations = [
        migrations.RunPython(
            fix_image_reference,
            migrations.RunPython.noop,
        ),
    ]
