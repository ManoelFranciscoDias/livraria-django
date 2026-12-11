from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from livraria.models import Compra


class CompraAPITests(APITestCase):
    def test_cria_compra_para_usuario_autenticado_sem_enviar_usuario(self):
        usuario = get_user_model().objects.create_user(email="cliente@example.com", password=None)
        usuario.user_permissions.add(
            Permission.objects.get(content_type__app_label="livraria", codename="add_compra")
        )
        self.client.force_authenticate(user=usuario)

        response = self.client.post(reverse("compra-list"), {}, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["usuario"], usuario.email)
        self.assertEqual(Compra.objects.get(pk=response.data["id"]).usuario, usuario)
