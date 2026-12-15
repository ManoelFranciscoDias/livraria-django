"""Execute com python manage.py shell < scripts/popular_livraria.py."""

from decimal import Decimal

from django.db import transaction
from django.utils.text import slugify

from livraria.models import Autor, Categoria, Editora, Livro

# Dois títulos por autor, com dados comerciais de demonstração.
catalogo = [
    ("Machado de Assis", "Principis", "Clássicos brasileiros", "Dom Casmurro", "Quincas Borba"),
    ("José de Alencar", "Principis", "Clássicos brasileiros", "Iracema", "O Guarani"),
    ("Aluísio Azevedo", "Ática", "Clássicos brasileiros", "O Cortiço", "O Mulato"),
    ("Lima Barreto", "Ática", "Clássicos brasileiros", "Triste Fim de Policarpo Quaresma", "Clara dos Anjos"),
    ("Clarice Lispector", "Rocco", "Romance", "A Hora da Estrela", "Água Viva"),
    ("Jorge Amado", "Companhia das Letras", "Romance", "Capitães da Areia", "Gabriela, Cravo e Canela"),
    ("Graciliano Ramos", "Record", "Romance", "Vidas Secas", "Angústia"),
    ("Carlos Drummond de Andrade", "Companhia das Letras", "Poesia", "Alguma Poesia", "A Rosa do Povo"),
    ("Jane Austen", "Martin Claret", "Romance", "Orgulho e Preconceito", "Emma"),
    ("Fiódor Dostoiévski", "Editora 34", "Romance", "Crime e Castigo", "Os Irmãos Karamázov"),
    ("J. R. R. Tolkien", "HarperCollins Brasil", "Fantasia", "O Hobbit", "O Silmarillion"),
    ("J. K. Rowling", "Rocco", "Fantasia", "Harry Potter e a Pedra Filosofal", "Harry Potter e a Câmara Secreta"),
    ("Rick Riordan", "Intrínseca", "Fantasia", "O Ladrão de Raios", "O Mar de Monstros"),
    ("Isaac Asimov", "Aleph", "Ficção científica", "Fundação", "Eu, Robô"),
    ("Frank Herbert", "Aleph", "Ficção científica", "Duna", "Messias de Duna"),
    ("Agatha Christie", "HarperCollins Brasil", "Mistério", "Assassinato no Expresso do Oriente", "Morte no Nilo"),
    ("Arthur Conan Doyle", "Zahar", "Mistério", "Um Estudo em Vermelho", "O Cão dos Baskervilles"),
    ("Stephen King", "Suma", "Terror", "O Iluminado", "Carrie, a Estranha"),
    ("Júlio Verne", "Zahar", "Aventura", "Viagem ao Centro da Terra", "A Volta ao Mundo em 80 Dias"),
    ("Maurice Sendak", "Cosac Naify", "Infantil", "Onde Vivem os Monstros", "Na Cozinha Noturna"),
]


@transaction.atomic
def popular():
    criados = 0
    for indice, (nome, selo, genero, primeiro, segundo) in enumerate(catalogo):
        autor, _ = Autor.objects.get_or_create(
            nome=nome, defaults={"email": f"{slugify(nome)}@example.com"}
        )
        editora, _ = Editora.objects.get_or_create(nome=selo)
        categoria, _ = Categoria.objects.get_or_create(descricao=genero)
        for numero, titulo in enumerate((primeiro, segundo), start=2 * indice):
            livro, novo = Livro.objects.get_or_create(
                titulo=titulo,
                editora=editora,
                defaults={
                    "categoria": categoria,
                    "quantidade": 5 + numero * 7 % 36,
                    "preco": Decimal("24.90") + numero * 9 % 65,
                },
            )
            if novo:
                livro.autores.add(autor)
                criados += 1
    return criados


print(f"Livros adicionados: {popular()}")
