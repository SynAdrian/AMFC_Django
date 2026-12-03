from django.core.validators import RegexValidator

# Shared validation for person names: letters (including accented ones),
# spaces, hyphens, apostrophes, and periods (e.g. initials such as "F.").
# Used by both the Student and Teacher models so the rule lives in one place.
name_validator = RegexValidator(
    regex=r"^[A-Za-zÀ-ÿ.' -]+$",
    message="Name must contain only letters, spaces, hyphens, apostrophes, and periods.",
)
