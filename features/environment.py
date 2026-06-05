from pages.notes_api import NotesAPI

def before_scenario(context, scenario):
    print(f"\n=== ОЧИСТКА ПЕРЕД СЦЕНАРИЕМ: {scenario.name} ===")
    api = NotesAPI()
    notes = api.get_all_notes()
    print(f"Найдено заметок: {len(notes)}")
    for note in notes:
        print(f"Удаляю заметку {note.get('id')}")
        api.delete_note(note['id'])
    print("=== ОЧИСТКА ЗАВЕРШЕНА ===\n")