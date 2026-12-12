from django.db import migrations


SERVICE_IMAGES = {
    'UI/UX Design': [
        'image/euanthe/previews/3831f0e0fd414a1b81035883a1513329.jpg',
        'image/euanthe/previews/042e4751c990496b930a7c05326cccd9.jpg',
        'image/euanthe/previews/ba101e09a3e74af7a078de6da7b9fe67.jpg',
    ],
    'Web Development': [
        'image/euanthe/previews/378793ab5edb42a3a868e18e45b6a5d5.jpg',
        'image/euanthe/previews/29d649778eb54f0f8372b993e27a2ef6.jpg',
        'image/euanthe/previews/5feed42b342049a7b377a41df96afa7a.jpg',
    ],
    'Motion Design': [
        'image/euanthe/previews/b5dd6dc6c331441c8513f582b95fd016.jpg',
        'image/euanthe/previews/9451a8e226aa467289a94285a6328220.jpg',
        'image/euanthe/previews/8b33579233dd4101b12d2a4293b5dca3.jpg',
    ],
    'Visual Communication': [
        'image/euanthe/previews/3533ee5063654542bddfb9d1a7ce9673.jpg',
        'image/euanthe/previews/b9f69f810f054c20a924ca60e67686b5.jpg',
        'image/euanthe/previews/e48ffc3d9bab45f9857be83e94c89227.jpg',
    ],
}


def populate_service_images(apps, schema_editor):
    Service = apps.get_model('services', 'Service')

    for service_name, image_paths in SERVICE_IMAGES.items():
        service = Service.objects.filter(name=service_name).first()

        if not service:
            continue

        for field_name, image_path in zip(
            ('example_image_1', 'example_image_2', 'example_image_3'),
            image_paths,
        ):
            if not getattr(service, field_name):
                setattr(service, field_name, image_path)

        service.save()


class Migration(migrations.Migration):

    dependencies = [
        ('services', '0002_alter_enquiry_options_service_example_image_1_and_more'),
    ]

    operations = [
        migrations.RunPython(
            populate_service_images,
            migrations.RunPython.noop,
        ),
    ]