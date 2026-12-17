# 1sell

English · [Русский](https://github.com/msrv-1sell/.github/blob/main/profile/README.ru.md)

Run your own online store on Linux. 1sell brings together a storefront, a seller dashboard and the Core API, with a shared catalog, inventory and orders.

## Install one store

Start with the [1sell installation guide](https://github.com/msrv-1sell/1sell). Follow the commands for the preview release listed there, verify the sources, then run `./install.sh`. Use synthetic data to sign in as the first owner, publish a product and place a test order. This preview is for local testing, with external integrations and payments disabled.

## Find extensions

Browse [GitSell.tech for international listings](https://gitsell.tech/platform/1sell) or [GitSell.ru for Russian listings](https://gitsell.ru/platform/1sell). Check compatibility with your installed version and follow the publisher's instructions for the extension you choose. The base store works without a GitSell account.

## Run the components for development

Use a trusted development machine with Docker Compose v2. Both web apps use Node.js 24 and npm.

1. [Start Core](https://github.com/msrv-1sell/1sell-core#run-locally). Apply the PostgreSQL migrations, check `/readyz` and load the sample catalog.
2. [Run Storefront](https://github.com/msrv-1sell/1sell-storefront#run-locally) to browse products, choose variants and test checkout. Set `CORE_API_BASE_URL=http://localhost:8000/api/v1/`.
3. [Run Admin](https://github.com/msrv-1sell/1sell-admin#start-locally) with `CORE_BASE_URL=http://localhost:8000`. Invite a test shop owner and review the order.

For a storefront-only demo, [run Forma offline](https://github.com/msrv-1sell/1sell-storefront-independent-demo#preview-offline) with Python 3.11+. This independent static storefront includes sample products and needs no server account.

## Build an integration

| Project | Start here |
| --- | --- |
| [Registry](https://github.com/msrv-1sell/1sell-registry) | Check connector profiles and storefront cards with offline JSON validators. |
| [Connector SDK](https://github.com/msrv-1sell/1sell-connector-sdk) | Use the Python client and worker helper for Core jobs. |
| [Connector template](https://github.com/msrv-1sell/1sell-connector-template) | Import sample orders and test an independent channel. |
| [YooKassa](https://github.com/msrv-1sell/1sell-connector-yookassa) | Try the test payment and refund client. |
| [CDEK](https://github.com/msrv-1sell/1sell-connector-cdek) | Explore sandbox shipping rates, pickup points and prepaid shipments. |

These projects use the MIT license. Provider accounts and live operations have separate requirements. The web apps default to Russian, with English available in parts of the interface.
