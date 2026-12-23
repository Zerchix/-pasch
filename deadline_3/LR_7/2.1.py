def build_user_profile(user_id: int, **kwargs) -> dict:
    """Создаёт словарь профиля пользователя.

    Args:
        user_id: Идентификатор пользователя.
        **kwargs: Дополнительная информация о пользователе.

    Returns:
        Словарь с user_id и дополнительными данными.
    """
    profile = {"user_id": user_id}
    profile.update(kwargs)
    return profile


profile = build_user_profile(
    101, name="Анна", status="online", email="anna@example.com"
)
print(profile)
