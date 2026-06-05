import requests
from typing import List, Dict, Any, Optional


class NotesAPI:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
        self._last_response = None
        self._last_created_id: Optional[int] = None

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)
        self._last_response = response
        return response

    def is_running(self) -> bool:
        try:
            response = self._request("GET", "/notes")
            return response.status_code == 200
        except requests.ConnectionError:
            return False

    def clear_all_notes(self) -> None:
        """Удаляет все существующие заметки."""
        all_notes = self.get_all_notes()  # ← переменная называется all_notes
        print(f"DEBUG: Найдено заметок для удаления: {len(all_notes)}")
        for note in all_notes:
            print(f"DEBUG: Удаляю заметку {note.get('id')}")
            self.delete_note(note['id'])
        self._last_created_id = None
        print("DEBUG: Очистка завершена")

    def create_note(self, title: str, content: str) -> Dict[str, Any]:
        response = self._request("POST", "/notes", json={"title": title, "content": content})
        if response.status_code == 200:
            data = response.json()
            self._last_created_id = data.get("id")
        return response.json()

    def get_all_notes(self) -> List[Dict[str, Any]]:
        response = self._request("GET", "/notes")
        return response.json() if response.status_code == 200 else []

    def get_note(self, note_id: int) -> Dict[str, Any]:
        response = self._request("GET", f"/notes/{note_id}")
        print(f"DEBUG: get_note статус = {response.status_code}")
        if response.status_code == 200:
            return response.json()
        return {}

    def update_note(self, note_id: int, title: str, content: str) -> Dict[str, Any]:
        response = self._request("PUT", f"/notes/{note_id}", json={"title": title, "content": content})
        if response.status_code == 200:
            return response.json()
        return {}

    def delete_note(self, note_id: int) -> requests.Response:
        return self._request("DELETE", f"/notes/{note_id}")

    @property
    def last_status(self) -> int:
        if self._last_response is None:
            return 0
        return self._last_response.status_code

    @property
    def last_created_id(self) -> Optional[int]:
        return self._last_created_id

    @property
    def last_response_data(self) -> Dict[str, Any]:
        return self._last_response.json() if self._last_response and self._last_response.status_code == 200 else {}