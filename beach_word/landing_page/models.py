from django.db import models

class Game(models.Model):
    title = models.CharField(max_length=200, verbose_name="Título do Jogo")
    tagline = models.CharField(max_length=255, help_text="Frase de efeito curta para o topo da página")
    description = models.TextField(verbose_name="Descrição Detalhada")
    
    # Preço e Venda
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Preço (R$)")
    discount_price = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, help_text="Preço promocional opcional")
    is_active = models.BooleanField(default=True, verbose_name="Disponível para venda?")
    
    # Mídia Principal
    hero_image = models.ImageField(upload_to='games/hero/', verbose_name="Imagem de Fundo (Hero)")
    trailer_url = models.URLField(blank=True, null=True, help_text="Link do YouTube/Vimeo para o trailer")
    
    # Metadados
    release_date = models.DateField(verbose_name="Data de Lançamento")
    version = models.CharField(max_length=50, default="1.0.0")

    def __str__(self):
        return self.title


class Feature(models.Model):
    game = models.ForeignKey(Game, related_name='features', on_delete=models.CASCADE)
    title = models.CharField(max_length=150, verbose_name="Título da Funcionalidade")
    description = models.TextField(verbose_name="Descrição")
    icon = models.ImageField(upload_to='features/icons/', blank=True, null=True, help_text="Ícone pequeno para ilustrar")
    order = models.PositiveIntegerField(default=0, help_text="Ordem de exibição na página")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.game.title} - {self.title}"
    
class Screenshot(models.Model):
    game = models.ForeignKey(Game, related_name='screenshots', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='games/screenshots/')
    caption = models.CharField(max_length=200, blank=True, null=True, help_text="Legenda da imagem (opcional)")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Screenshot: {self.game.title} ({self.id})"

class Review(models.Model):
    game = models.ForeignKey(Game, related_name='reviews', on_delete=models.CASCADE)
    author_name = models.CharField(max_length=100, verbose_name="Nome do Jogador ou Revista")
    quote = models.TextField(verbose_name="Citação/Avaliação")
    rating = models.PositiveSmallIntegerField(default=5, help_text="Nota de 1 a 5")
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return f"Avaliação de {self.author_name}"
    
class Lead(models.Model):
    email = models.EmailField(unique=True)
    source = models.CharField(max_length=100, default="Landing Page", blank=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
