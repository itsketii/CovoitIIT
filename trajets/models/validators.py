from django.core.validators import RegexValidator

valider_telephone = RegexValidator(
    regex=r"^(01|05|07|21|25|27)\d{8}$",
    message="Veuillez saisir 10 chiffres commençant par 01, 05, 07, 21, 25 ou 27.",
)