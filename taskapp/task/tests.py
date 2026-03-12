from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Task


class SmokeTests(TestCase):
    def test_smoke(self):
        self.assertTrue(True)


class TaskApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="jhon", password="12345abcDEF")
        self.other_user = User.objects.create_user(
            username="other",
            password="12345abcDEF",
        )

    def test_requires_authentication(self):
        response = self.client.get("/api/tasks/")
        self.assertIn(response.status_code, [401, 403])

    def test_list_only_user_tasks(self):
        own_task = Task.objects.create(
            title="Tarea propia",
            description="desc",
            important=False,
            user=self.user,
        )
        Task.objects.create(
            title="Tarea ajena",
            description="desc",
            important=False,
            user=self.other_user,
        )

        self.client.login(username="jhon", password="12345abcDEF")
        response = self.client.get("/api/tasks/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["id"], own_task.id)

    def test_create_task_assigns_authenticated_user(self):
        self.client.login(username="jhon", password="12345abcDEF")

        payload = {
            "title": "Nueva tarea",
            "description": "detalle",
            "important": True,
            "user": self.other_user.id,
        }
        response = self.client.post("/api/tasks/", payload, format="json")

        self.assertEqual(response.status_code, 201)
        created = Task.objects.get(id=response.data["id"])
        self.assertEqual(created.user, self.user)

    def test_user_cannot_access_other_user_task_detail(self):
        foreign_task = Task.objects.create(
            title="Privada",
            description="x",
            important=False,
            user=self.other_user,
        )

        self.client.login(username="jhon", password="12345abcDEF")
        response = self.client.get(f"/api/tasks/{foreign_task.id}/")

        self.assertEqual(response.status_code, 404)


class WebAuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="jhon", password="12345abcDEF")

    def test_signin_page_available(self):
        response = self.client.get(reverse("signin"))
        self.assertEqual(response.status_code, 200)

    def test_login_redirects_to_task(self):
        response = self.client.post(
            reverse("signin"),
            {"username": "jhon", "password": "12345abcDEF"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("task"))
