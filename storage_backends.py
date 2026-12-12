import os
import uuid

import cloudinary.uploader
import cloudinary.utils

from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class CloudinaryStorage(Storage):
    """Store product and service files in Cloudinary."""

    def __init__(self, folder, delivery_type):
        self.folder = folder
        self.delivery_type = delivery_type

    def _save(self, name, content):
        extension = os.path.splitext(name)[1].lower()

        if extension not in (
            '.jpg',
            '.jpeg',
            '.png',
            '.mp4',
            '.mov',
            '.zip',
        ):
            raise ValueError(
                'Only JPG, PNG, MP4, MOV and ZIP files are supported.'
            )

        if extension in ('.mp4', '.mov'):
            resource_type = 'video'
        elif extension == '.zip':
            resource_type = 'raw'
        else:
            resource_type = 'image'

        public_id = f'euanthe/{self.folder}/{uuid.uuid4().hex}'

        # Cloudinary raw public IDs must include the file extension.
        if resource_type == 'raw':
            public_id += extension

        result = cloudinary.uploader.upload(
            content,
            public_id=public_id,
            resource_type=resource_type,
            type=self.delivery_type,
            overwrite=False,
            filename_override=os.path.basename(name),
        )

        if resource_type == 'raw':
            return f"{result['resource_type']}/{result['public_id']}"

        return (
            f"{result['resource_type']}/"
            f"{result['public_id']}.{result['format']}"
        )

    def _open(self, name, mode='rb'):
        raise NotImplementedError(
            'Files are delivered directly from Cloudinary.'
        )

    def exists(self, name):
        return False

    def url(self, name):
        if self.delivery_type != 'upload':
            raise ValueError(
                'Authenticated files must use the secure download view.'
            )

        if '/' not in name:
            # Support original product image filenames from the fixtures.
            from products.models import Product

            product_id = Product.objects.filter(
                image=name
            ).values_list('id', flat=True).first()

            if product_id is None:
                raise ValueError(
                    f'No Cloudinary preview found for {name}.'
                )

            resource_type = 'image'
            public_id = f'euanthe/previews/product-{product_id}'
            extension = os.path.splitext(name)[1].lstrip('.')

        else:
            resource_type, asset_name = name.split('/', 1)
            public_id, extension = os.path.splitext(asset_name)
            extension = extension.lstrip('.')

        return cloudinary.utils.cloudinary_url(
            public_id,
            format=extension,
            resource_type=resource_type,
            type='upload',
            secure=True,
        )[0]

    def delete(self, name):
        resource_type, asset_name = name.split('/', 1)
        public_id = os.path.splitext(asset_name)[0]

        cloudinary.uploader.destroy(
            public_id,
            resource_type=resource_type,
            type=self.delivery_type,
            invalidate=True,
        )


@deconstructible
class PublicMediaStorage(CloudinaryStorage):
    def __init__(self):
        super().__init__(
            folder='previews',
            delivery_type='upload',
        )


@deconstructible
class PrivateMediaStorage(CloudinaryStorage):
    def __init__(self):
        super().__init__(
            folder='masters',
            delivery_type='authenticated',
        )