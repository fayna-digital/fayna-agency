# fayna.agency — лендінг

Статичний односторінковий сайт агенції Fayna Digital. Хостинг — GitHub Pages, домен — `fayna.agency`.

Тексти, фото та структура взяті з оригінального сайту (експорт Odoo SaaS: `fayna-odoo-migration/data/website.page.json`, вкладення `data/attachments`). Фірмовий стиль — `DevJournal/projects/fayna-digital/BRAND.md`: forest `#285642`, gold `#F7CB74`, green `#629A7C`, light `#F0F6F2`.

## Локальний перегляд

```bash
python3 -m http.server 8765
```

Відкрити `http://localhost:8765`.

## Деплой

Пуш у `main` — GitHub Pages віддає корінь репозиторію.

## DNS (Hostinger)

Для apex-домену GitHub Pages не приймає CNAME. Потрібні A-записи:

| Тип | Імʼя | Значення |
|-----|------|----------|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | fayna-digital.github.io |

Записи `ai` і `brain` не змінювати: вони ведуть на AI-сервер `77.42.20.195`.

Старий A-запис `@ → 50.16.241.117` (Odoo SaaS) видалити.

## Форма

Форма надсилає заявки через FormSubmit на `hallo@fayna.agency`. Перший лист потрібно підтвердити в скриньці, інакше FormSubmit не почне доставку.

## Що перевірити перед перемиканням DNS

- скринька `hallo@fayna.agency` існує й приймає пошту;
- телефон `+48 459 568 854` актуальний для агенції;
- FormSubmit підтверджено.