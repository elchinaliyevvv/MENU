from decimal import Decimal

from django.db import migrations

U = 'https://images.unsplash.com/'
CAT_Q = '?auto=format&fit=crop&w=900&q=85'
ITEM_Q = '?auto=format&fit=crop&w=700&q=85'

CATEGORIES = [
    {
        'slug': 'qelyan', 'name': 'Qəlyan', 'short_description': 'Qəlyan çeşidləri', 'symbol': '◈',
        'intro': 'Axtarışdan və ya dad kateqoriyalarından istifadə edin.',
        'image': 'photo-1514933651103-005eec06c04b', 'image_alt': 'Lounge interyeri',
        'search_keywords': 'qelyan shisha hookah',
        'items': [
            ('✦', 'Qırmızı alma', 'Yumşaq və şirin alma dadı.', '12', 'Meyvəli', 'qirmizi alma apple', 'photo-1560806887-1e4cd0b6cbd6', 'Qırmızı almalar'),
            ('✦', 'Üzüm', 'Dolğun, şirin və ətirli seçim.', '12', 'Meyvəli', 'uzum grape', 'photo-1537640538966-79f369143f8f', 'Təzə üzüm salxımları'),
            ('❋', 'Nanə', 'Təravətli və sərin dad.', '12', 'Sərin', 'mint', 'photo-1628556270448-4d4e4148e1b1', 'Təzə nanə yarpaqları'),
            ('✦', 'Qarpız', 'Yüngül, şirin yay ətri.', '12', 'Meyvəli, Sərin', 'watermelon', 'photo-1587049633312-d628ae50a8ae', 'Təzə qarpız dilimləri'),
            ('◈', 'İki alma', 'Anis notlu ənənəvi qarışım.', '14', 'Klassik', 'double apple', 'photo-1570913149827-d2ac84ab3f9a', 'Alma meyvələri'),
            ('❋', 'Limon-nanə', 'Sitrus turşuluğu və nanə təravəti.', '13', 'Meyvəli, Sərin', 'lemon mint', 'photo-1590502593747-42a996133562', 'Təzə limonlar'),
        ],
    },
    {
        'slug': 'kokteyller', 'name': 'Kokteyllər', 'short_description': 'Alkoqollu və alkoqolsuz', 'symbol': '✳',
        'intro': 'Axtarın və ya içki növünə görə çeşidləyin.',
        'image': 'photo-1514362545857-3bc16c4c7d1b', 'image_alt': 'Rəngarəng kokteyl içkiləri',
        'search_keywords': 'cocktail kokteyl',
        'items': [
            ('✦', 'Palmada spritz', 'Sitrus ətri və zərif köpüklülük.', '18', 'Alkoqollu', 'sitrus prosecco', 'photo-1514362545857-3bc16c4c7d1b', 'Buzlu sitrus kokteyli'),
            ('❋', 'Gecə mojitosu', 'Laym, nanə və buzla hazırlanan klassika.', '17', 'Alkoqollu', 'mojito laym nanə mint', 'photo-1513558161293-cadae9c2f6c1', 'Nanə və laymla hazırlanmış mojito'),
            ('✦', 'Berry sour', 'Giləmeyvə notları ilə turşməzə və yumşaq dad.', '19', 'Alkoqollu', 'giləmeyvə berry turşməzə', 'photo-1551538827-9c037cb4f32a', 'Giləmeyvə kokteyli'),
            ('◈', 'Klassik Negroni', 'Sitrus qabığı ilə acı və aromatik klassika.', '20', 'Alkoqollu', 'negroni acı portağal', 'photo-1551751299-1b51cab2694c', 'Klassik tünd kokteyl'),
            ('✧', 'Alkoqolsuz sunrise', 'Portağal və meyvələrin rəngarəng qarışımı.', '14', 'Alkoqolsuz', 'sunrise portağal narıncı', 'photo-1544145945-f90425340c7e', 'Portağal rəngli alkoqolsuz içki'),
            ('❋', 'Ev limonadı', 'Təzə limon, nanə və yüngül şirinlik.', '9', 'Alkoqolsuz', 'limon nanə lemonade', 'photo-1513558161293-cadae9c2f6c1', 'Təravətli limonad və nanə'),
        ],
    },
    {
        'slug': 'isti-ickiler', 'name': 'İsti içkilər', 'short_description': 'Çay və qəhvə', 'symbol': '♨',
        'intro': 'Çay və qəhvə seçimləri.',
        'image': 'photo-1509042239860-f550ce710b93', 'image_alt': 'Təzə dəmlənmiş isti qəhvə',
        'search_keywords': 'tea kofe coffee qəhvə çay',
        'items': [
            ('♨', 'Espresso', 'Qatı və aromatik qəhvə.', '5', '', 'kofe coffee qəhvə', '', ''),
            ('♨', 'Cappuccino', 'Espresso və südlü köpük.', '8', '', 'kofe coffee qəhvə süd', '', ''),
            ('♨', 'Latte', 'Yumşaq, südlü qəhvə.', '9', '', 'kofe coffee qəhvə süd', '', ''),
            ('❋', 'Dəmləmə çay', 'Çaynikdə təqdim olunan dəmləmə çay.', '10', '', 'çay tea', '', ''),
        ],
    },
    {
        'slug': 'soyuq-ickiler', 'name': 'Soyuq içkilər', 'short_description': 'Sərinləşdirici içkilər', 'symbol': '❋',
        'intro': 'Sərinləşdirici içkilər.',
        'image': 'photo-1544145945-f90425340c7e', 'image_alt': 'Soyuq, təravətləndirici içki',
        'search_keywords': 'lemonade juice',
        'items': [
            ('❋', 'Ev limonadı', 'Təzə limon, nanə və yüngül şirinlik.', '9', '', 'limon nanə lemonade', '', ''),
            ('✦', 'Portağal şirəsi', 'Təzə sıxılmış portağal.', '10', '', 'juice orange', '', ''),
            ('✧', 'Su', 'Qazlı və ya qazsız.', '3', '', 'water', '', ''),
        ],
    },
    {
        'slug': 'desertler', 'name': 'Desertlər', 'short_description': 'Şirin seçimlər', 'symbol': '✧',
        'intro': 'Şirin seçimlər.',
        'image': 'photo-1488477181946-6428a0291777', 'image_alt': 'Desert və şirin təamlar',
        'search_keywords': 'dessert şirniyyat tort cheesecake',
        'items': [
            ('✧', 'San Sebastian', 'Yanıq üzlü kremli cheesecake.', '14', '', 'cheesecake tort', '', ''),
            ('✦', 'Meyvə boşqabı', 'Mövsümi təzə meyvələr.', '22', '', 'fruit', '', ''),
        ],
    },
]


def seed(apps, schema_editor):
    Category = apps.get_model('lounge', 'Category')
    MenuItem = apps.get_model('lounge', 'MenuItem')
    for cat_order, data in enumerate(CATEGORIES, start=1):
        category, created = Category.objects.get_or_create(
            slug=data['slug'],
            defaults={
                'name': data['name'],
                'short_description': data['short_description'],
                'intro': data['intro'],
                'symbol': data['symbol'],
                'image_url': U + data['image'] + CAT_Q,
                'image_alt': data['image_alt'],
                'search_keywords': data['search_keywords'],
                'order': cat_order,
            },
        )
        if not created:
            continue
        for item_order, (icon, name, desc, price, tags, keys, img, alt) in enumerate(data['items'], start=1):
            MenuItem.objects.create(
                category=category, icon=icon, name=name, description=desc,
                price=Decimal(price), tags=tags, search_keywords=keys,
                image_url=(U + img + ITEM_Q) if img else '', image_alt=alt,
                order=item_order,
            )


def unseed(apps, schema_editor):
    Category = apps.get_model('lounge', 'Category')
    Category.objects.filter(slug__in=[c['slug'] for c in CATEGORIES]).delete()


class Migration(migrations.Migration):
    dependencies = [('lounge', '0001_initial')]
    operations = [migrations.RunPython(seed, unseed)]
