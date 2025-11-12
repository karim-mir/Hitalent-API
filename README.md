# Hitalent API
Django REST API для вопросов и ответов. Сервис предоставляет полный CRUD функционал для управления вопросами и ответами.

## 🚀 Быстрый запуск
### Запуск через Docker:

```commandline
# Клонируйте репозиторий
git clone <https://github.com/karim-mir/Hitalent-API>
cd hitalent-api

# Создайте файл окружения
cp .env.example .env

# Запустите приложение
docker-compose up --build
```
Приложение будет доступно по адресу: http://localhost:8000

## 📋 API Endpoints
### Вопросы (Questions)

```commandline
GET	    /questions/	        Получить список всех вопросов

POST	    /questions/	        Создать новый вопрос

GET	    /questions/{id}/	Получить вопрос со всеми ответами

DELETE	    /questions/{id}/	Удалить вопрос (с ответами)
```

Ответы (Answers)

```
POST	/questions/{id}/answers/	Добавить ответ к вопросу

GET	/answers/{id}/	                Получить конкретный ответ

DELETE	/answers/{id}/	                Удалить ответ
```

## 📝 Примеры использования API
### Создание вопроса
Отправляем POST запрос в Postman
```
POST http://localhost:8000/questions/
```
Выбираем 'raw' и формат 'JSON':
```commandline
{"text": "Что такое Django REST Framework?"}
```
Получаем ответ в формате json:
```commandline
{
  "id": 1,
  "text": "Что такое Django REST Framework?",
  "created_at": "2025-01-15T10:30:00Z",
  "answers": [],
  "answers_count": 0
}
```
## 🧪 Тестирование
### Запуск тестов
```commandline
python manage.py test
```

## 🗄️ Модели данных
### Question (Вопрос)
- id - уникальный идентификатор
- text - текст вопроса
- created_at - дата создания

### Answer (Ответ)
- id - уникальный идентификатор
- question - ссылка на вопрос (ForeignKey)
- user_id - идентификатор пользователя (UUID)
- text - текст ответа
- created_at - дата создания

## 🔧 Логика приложения
- ✅ Валидация: Нельзя создать ответ к несуществующему вопросу
- ✅ Гибкость: Один пользователь может оставлять несколько ответов на вопрос
- ✅ Каскадное удаление: При удалении вопроса удаляются все связанные ответы
- ✅ Автоматические даты: Поля created_at заполняются автоматически

## 🐳 Docker
Проект полностью контейнеризирован:
```commandline
# Сборка и запуск
docker-compose up --build

# Только сборка
docker-compose build

# Остановка
docker-compose down

# Просмотр логов
docker-compose logs -f
```
## Миграции
### Создание миграций
```
python manage.py makemigrations
```

### Применение миграций
```
python manage.py migrate
```