from django.db import migrations


def populate_master_paths(apps, schema_editor):
    Product = apps.get_model('products', 'Product')

    for product in Product.objects.all().iterator():
        if product.file:
            continue

        extension = '.mp4' if product.id >= 51 else '.jpg'
        resource_type = 'video' if product.id >= 51 else 'image'

        product.file = (
            f'{resource_type}/euanthe/masters/product-{product.id}{extension}'
        )
        product.save(update_fields=['file'])


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0004_alter_product_image'),
    ]

    operations = [
        migrations.RunPython(
            populate_master_paths,
            migrations.RunPython.noop,
        ),
    ]