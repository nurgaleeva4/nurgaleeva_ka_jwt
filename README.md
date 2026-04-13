# Лабораторная работа №6
## Аутентификация и авторизация в FastAPI (JWT + OAuth2)

**Студент:** Нургалеева К.А.
**Группа:** МОА-231

---

### 1. Подготовительный этап: создание проекта и первого коммита.

![img.png](img.png)
![img_1.png](img_1.png)
![img_2.png](img_2.png)

---

### 2. Модель пользователя и CRUD (без хеширования).

![img_3.png](img_3.png)
![img_4.png](img_4.png)
![img_5.png](img_5.png)

---

### 3. Хеширование паролей.

![img_7.png](img_7.png)
![img_8.png](img_8.png)

---

### 4. JWT: создание токенов и эндпоинт /token.

![img_9.png](img_9.png)
![img_10.png](img_10.png)

---

### 5. Защита маршрутов: зависимость get_current_user.

![img_11.png](img_11.png)
![img_12.png](img_12.png)

---

### 6. OAuth2 Scopes: разграничение доступа

- Без авторизации
![img_13.png](img_13.png)
- С авторизацией, но нет scope
![img_14.png](img_14.png)
![img_15.png](img_15.png)

---

### 7. Самостоятельная работа (дополнительные коммиты)

- 7.1 Добавьте refresh token
Создаем файл refresh_token.py
![img_16.png](img_16.png)
Обновляем app/models/__init__.py
![img_17.png](img_17.png)
Обновляем app/schemas/token.py
![img_18.png](img_18.png)
Обновляем app/core/security.py
![img_19.png](img_19.png)
Обновляем app/routers/auth.py
![img_20.png](img_20.png)
Проверка:
![img_21.png](img_21.png)
![img_22.png](img_22.png)
![img_23.png](img_23.png)


- 7.2 Логирование действий
Создали файл logger.py
![img_24.png](img_24.png)
Проверка:
![img_25.png](img_25.png)
INFO - Login attempt - попытка входа
WARNING - Failed login attempt - неудачная попытка входа
![img_26.png](img_26.png)


- 7.3 Роли пользователей (админ, обычный пользователь)
Обновили app/models/user.py
![img_27.png](img_27.png)
Обновили app/schemas/user.py
![img_28.png](img_28.png)
Обновили app/routers/users.py
![img_29.png](img_29.png)
Проверка:
![img_30.png](img_30.png)
Создали простого пользователя
![img_31.png](img_31.png)
Простой пользователь не может удалить другого, у него недостаточно прав
Затем поменяли роль на админа
![img_32.png](img_32.png)
Админ может удалить другого пользователя
![img_33.png](img_33.png)


- 7.4 Тесты для аутентификации
Создали директорию test, 
в ней создали файл conftest, который 
создаёт тестового клиента, подготавливает чистую базу 
данных перед каждым тестом
![img_34.png](img_34.png)
Создали Файл test_auth с самими тестами, 
которые проверяют: регистрацию пользователя, 
вход с правильным/неправильным паролем, 
доступ к защищённым маршрутам с токеном и без токена.
![img_35.png](img_35.png)
Проверка тестов:
![img_36.png](img_36.png)
![img_37.png](img_37.png)


- 7.5 Документация в Swagger
Обновили файл app/routers/users.py
![img_38.png](img_38.png)
Оновили app/routers/auth.py
![img_39.png](img_39.png)
Обновили app/routers/items.py
![img_40.png](img_40.png)
Теперь появилось описание каждого эндпоинта
![img_41.png](img_41.png)
![img_42.png](img_42.png)
![img_43.png](img_43.png)
---

## Инструкция по установке и использованию

### Требования

- Python 3.8 или выше
- uv (менеджер пакетов)
- Git

### Клонирование репозитория

```bash
git clone https://github.com/nurgaleeva4/nurgaleeva_ka_jwt.git
cd nurgaleeva_ka_jwt
