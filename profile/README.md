# 1sell

English · [Русский](https://github.com/msrv-1sell/.github/blob/main/profile/README.ru.md)

Build a self-hosted online store with a Python API and two Next.js applications. Shoppers and sellers work with the same catalog, stock levels and orders.

## Try it locally

**Want a quick preview?** [Run Forma offline](https://github.com/msrv-1sell/1sell-storefront-independent-demo#preview-offline) with Python 3.11+. This independent static storefront includes sample products and needs no server account.

For a working shop, start on a trusted development machine with Docker Compose v2. Both web apps use Node.js 24 and npm.

1. [Start Core](https://github.com/msrv-1sell/1sell-core#run-locally). Apply the PostgreSQL migrations, check `/readyz` and load the sample catalog.
2. [Run Storefront](https://github.com/msrv-1sell/1sell-storefront#run-locally) to browse products, choose variants and test checkout. Set `CORE_API_BASE_URL=http://localhost:8000/api/v1/`.
3. [Run Admin](https://github.com/msrv-1sell/1sell-admin#start-locally) with `CORE_BASE_URL=http://localhost:8000`. Invite a test shop owner and review the order.

## Build an integration

| Project | Start here |
| --- | --- |
| [Registry](https://github.com/msrv-1sell/1sell-registry) | Check connector profiles and storefront cards with offline JSON validators. |
| [Connector SDK](https://github.com/msrv-1sell/1sell-connector-sdk) | Use the Python client and worker helper for Core jobs. |
| [Connector template](https://github.com/msrv-1sell/1sell-connector-template) | Import sample orders and test an independent channel. |
| [YooKassa](https://github.com/msrv-1sell/1sell-connector-yookassa) | Try the test payment and refund client. |
| [CDEK](https://github.com/msrv-1sell/1sell-connector-cdek) | Explore sandbox shipping rates, pickup points and prepaid shipments. |

These nine projects use the MIT license. Provider accounts and live operations have separate requirements. The web apps default to Russian, with English available in parts of the interface.
