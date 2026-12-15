from django.db import models
from django.core.exceptions import ValidationError
from usuario.models import Usuario
from .livro import Livro


class Compra(models.Model):
    class StatusCompra(models.IntegerChoices):
        CARRINHO = 1, "Carrinho"
        REALIZADO = 2, "Realizado"
        PAGO = 3, "Pago"
        ENTREGUE = 4, "Entregue"

    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT, related_name="compras")
    status = models.IntegerField(choices=StatusCompra.choices, default=StatusCompra.CARRINHO)

    def __str__(self):
        return f"Compra {self.pk} - {self.usuario}"

    @property
    def total(self):
        return sum(item.preco_item * item.quantidade for item in self.itens.all())


class ItensCompra(models.Model):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name="itens")
    livro = models.ForeignKey(Livro, on_delete=models.PROTECT, related_name="+")
    quantidade = models.PositiveIntegerField(default=1)
    preco_item = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.quantidade}x {self.livro}"

    def clean(self):
        super().clean()

        if self.livro_id and self.quantidade is not None:
            if self.quantidade > (self.livro.quantidade or 0):
                raise ValidationError({
                    "quantidade": "Quantidade solicitada não disponível em estoque."
                })