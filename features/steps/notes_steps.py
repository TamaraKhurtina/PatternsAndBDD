from behave import given, when, then
from pages.notes_api import NotesAPI

api = NotesAPI()


@given('сервер API запущен')
def step_server_running(context):
    print("=== ОЧИЩАЮ ВСЕ ЗАМЕТКИ ===")
    api.clear_all_notes()
    print("=== ПРОВЕРЯЮ СЕРВЕР ===")
    assert api.is_running(), "Сервер не запущен!"
    print("=== СЕРВЕР ЗАПУЩЕН, ОЧИСТКА ВЫПОЛНЕНА ===")


# ========== Создание заметок ==========
@given('создана заметка с заголовком "{title}" и текстом "{content}"')
def step_note_created(context, title, content):
    context.response_data = api.create_note(title, content)


@given('создана заметка с пустым заголовком и текстом "{content}"')
def step_empty_title_note_created(context, content):
    context.response_data = api.create_note("", content)


@when('я отправляю запрос на создание заметки')
def step_send_create_request(context):
    pass


# ========== Получение списка заметок ==========
@given('существуют заметки:')
def step_notes_exist(context):
    for row in context.table:
        api.create_note(row['title'], row['content'])


@when('я запрашиваю список всех заметок')
def step_get_all_notes(context):
    context.response_data = api.get_all_notes()


@then('список заметок пуст')
def step_list_empty(context):
    actual = len(context.response_data)
    assert actual == 0, f"Ожидался пустой список, получено {actual} заметок"


@then('в списке содержится {count} заметки')
def step_list_has_count(context, count):
    expected = int(count)
    actual = len(context.response_data)
    assert actual == expected, f"Ожидалось {expected} заметок, получено {actual}"


# ========== Получение заметки по ID ==========
@given('существует заметка с заголовком "{title}" и текстом "{content}"')
def step_note_exists(context, title, content):
    api.create_note(title, content)


@given('я запоминаю id этой заметки')
def step_store_note_id(context):
    context.stored_id = api.last_created_id
    assert context.stored_id is not None, "ID заметки не был сохранён"


@given('невалидный id заметки {note_id}')
def step_invalid_id(context, note_id):
    context.stored_id = int(note_id)


@when('я запрашиваю заметку по запомненному id')
def step_get_note_by_stored_id(context):
    context.response_data = api.get_note(context.stored_id)


@when('я запрашиваю заметку по этому id')
def step_get_note_by_id(context):
    print(f"DEBUG: Запрашиваю заметку с ID {context.stored_id}")
    api.get_note(context.stored_id)
    print(f"DEBUG: last_status = {api.last_status}")


# ========== Редактирование заметки ==========
@when('я обновляю заметку на заголовок "{title}" и текст "{content}"')
def step_update_note(context, title, content):
    context.response_data = api.update_note(context.stored_id, title, content)


@when('я пытаюсь редактировать заметку на заголовок "{title}" и текст "{content}"')
def step_try_edit_note(context, title, content):
    api.update_note(context.stored_id, title, content)


# ========== Удаление заметки ==========
@when('я удаляю заметку')
def step_delete_note(context):
    context.delete_response = api.delete_note(context.stored_id)


@when('я пытаюсь удалить заметку')
def step_try_delete_note(context):
    context.delete_response = api.delete_note(context.stored_id)


@then('при запросе этой заметки получаю статус 404')
def step_note_not_found(context):
    api.get_note(context.stored_id)
    assert api.last_status == 404, f"Ожидался статус 404, получен {api.last_status}"


# ========== Общие проверки ==========
@then('статус ответа {status_code}')
def step_status_code(context, status_code):
    expected = int(status_code)
    if hasattr(context, 'delete_response'):
        actual = context.delete_response.status_code
    else:
        actual = api.last_status
    assert actual == expected, f"Ожидался статус {expected}, получен {actual}"


@then('ответ должен содержать заголовок "{title}" и текст "{content}"')
@then('ответ содержит заголовок "{title}" и текст "{content}"')
def step_response_contains_note(context, title, content):
    actual_title = context.response_data.get('title') if context.response_data else None
    actual_content = context.response_data.get('content') if context.response_data else None
    assert actual_title == title, f"Ожидался заголовок '{title}', получен '{actual_title}'"
    assert actual_content == content, f"Ожидался текст '{content}', получен '{actual_content}'"