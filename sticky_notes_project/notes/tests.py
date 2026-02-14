from django.test import TestCase
from django.urls import reverse
from .models import Note

class NoteViewsTests(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note."
        )

    def test_note_list_view(self):
        url = reverse("note_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_note_detail_view(self):
        url = reverse("note_detail", args=[self.note.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This is a test note.")

    def test_note_create_view(self):
        url = reverse("note_create")
        data = {"title": "New Note", "content": "New content"}
        response = self.client.post(url, data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Note.objects.filter(title="New Note").exists())

    def test_note_update_view(self):
        url = reverse("note_update", args=[self.note.id])
        data = {"title": "Updated Title", "content": "Updated content"}
        response = self.client.post(url, data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Title")

    def test_note_delete_view(self):
        url = reverse("note_delete", args=[self.note.id])
        response = self.client.post(url, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Note.objects.filter(id=self.note.id).exists())
