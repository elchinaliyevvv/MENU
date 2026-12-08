from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField('Ad', max_length=80)
    slug = models.SlugField('URL adı', unique=True, help_text='Məsələn: kokteyller')
    short_description = models.CharField('Qısa təsvir', max_length=120, help_text='Menyu kartında görünür.')
    intro = models.CharField('Səhifə girişi', max_length=200, blank=True)
    symbol = models.CharField('Simvol', max_length=4, default='✦')
    image_url = models.URLField('Şəkil linki', max_length=500, blank=True)
    image_alt = models.CharField('Şəkil təsviri', max_length=150, blank=True)
    search_keywords = models.CharField(
        'Əlavə axtarış sözləri', max_length=255, blank=True,
        help_text='Boşluqla ayırın. Məsələn: cocktail alkoqollu',
    )
    order = models.PositiveIntegerField('Sıra', default=0)
    is_active = models.BooleanField('Aktivdir', default=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Kateqoriya'
        verbose_name_plural = 'Kateqoriyalar'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('lounge:category', args=[self.slug])


class MenuItem(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items', verbose_name='Kateqoriya')
    name = models.CharField('Ad', max_length=100)
    description = models.CharField('Təsvir', max_length=255, blank=True)
    price = models.DecimalField('Qiymət (₼)', max_digits=7, decimal_places=2)
    icon = models.CharField('Simvol', max_length=4, default='✦')
    image_url = models.URLField('Şəkil linki', max_length=500, blank=True)
    image_alt = models.CharField('Şəkil təsviri', max_length=150, blank=True)
    tags = models.CharField(
        'Teqlər', max_length=120, blank=True,
        help_text='Vergüllə ayırın. Səhifədə filtr düymələri bunlardan yaranır. Məsələn: Meyvəli, Sərin',
    )
    search_keywords = models.CharField(
        'Əlavə axtarış sözləri', max_length=255, blank=True,
        help_text='Boşluqla ayırın. Məsələn: apple mint',
    )
    order = models.PositiveIntegerField('Sıra', default=0)
    is_available = models.BooleanField('Mövcuddur', default=True)

    class Meta:
        ordering = ['category__order', 'order', 'name']
        verbose_name = 'Məhsul'
        verbose_name_plural = 'Məhsullar'

    def __str__(self):
        return self.name

    @property
    def tag_list(self):
        return [tag.strip() for tag in self.tags.split(',') if tag.strip()]

    @property
    def price_display(self):
        value = self.price.normalize()
        text = format(value, 'f') if value == value.to_integral() else f'{self.price:.2f}'
        return f'{text} ₼'
