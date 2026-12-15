# 1sell

[English](https://github.com/msrv-1sell/.github/blob/main/profile/README.md) · Русский

1sell — открытая платформа для интернет-магазина на собственной инфраструктуре. Витрина и кабинет продавца на Next.js работают через единый API на Python и используют общие данные о товарах, остатках и заказах.

## Как попробовать 1sell локально

**Хотите сначала посмотреть витрину?** [Запустите Forma без подключения к сети](https://github.com/msrv-1sell/1sell-storefront-independent-demo/blob/main/README.ru.md). Для этой отдельной статической витрины с примерами товаров достаточно Python 3.11 или новее.

Для магазина с оформлением заказов понадобится доверенный компьютер для разработки и Docker Compose v2. Витрина и кабинет используют Node.js 24 и npm.

1. [Запустите ядро](https://github.com/msrv-1sell/1sell-core#run-locally). Примените миграции PostgreSQL, проверьте `/readyz` и загрузите демонстрационный каталог.
2. [Запустите витрину](https://github.com/msrv-1sell/1sell-storefront#run-locally) с параметром `CORE_API_BASE_URL=http://localhost:8000/api/v1/`. Выберите вариант товара и оформите тестовый заказ.
3. [Запустите кабинет продавца](https://github.com/msrv-1sell/1sell-admin#start-locally) с параметром `CORE_BASE_URL=http://localhost:8000`. Пригласите владельца тестового магазина и проверьте заказ.

## Как разработать интеграцию

| Проект | С чего начать |
| --- | --- |
| [Реестр](https://github.com/msrv-1sell/1sell-registry/blob/main/README.ru.md) | Проверьте профили коннекторов и карточки витрин локальными валидаторами JSON. |
| [SDK коннекторов](https://github.com/msrv-1sell/1sell-connector-sdk) (EN) | Используйте Python-клиент и обработчик заданий ядра. |
| [Шаблон коннектора](https://github.com/msrv-1sell/1sell-connector-template/blob/main/README.ru.md) | Импортируйте примеры заказов и проверьте собственный канал. |
| [ЮKassa](https://github.com/msrv-1sell/1sell-connector-yookassa/blob/main/README.ru.md) | Проверьте тестовые платежи и возвраты. |
| [СДЭК](https://github.com/msrv-1sell/1sell-connector-cdek/blob/main/README.ru.md) | Изучите расчёт доставки, пункты выдачи и оплаченные отправления в песочнице. |

Девять проектов распространяются по лицензии MIT. Для подключения к провайдерам и реальных операций действуют отдельные условия. По умолчанию интерфейсы работают на русском языке. Часть разделов переведена на английский.
