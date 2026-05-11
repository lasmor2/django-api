from django.core.exceptions import ValidationError


def validate_file_size(file):
    max_file_size = 2
    if file.size > max_file_size * 1024 * 1024:
        raise ValidationError(f'file size cannot exceed {max_file_size}mb')
