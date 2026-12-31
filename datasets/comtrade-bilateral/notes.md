# Note tecniche — comtrade_bilateral

## Fonte

UN Comtrade — commercio bilaterale per codice HS6, reporter Italia (`380`).
Script: `scripts/fetch_comtrade.py` (richiede `COMTRADE_SUBSCRIPTION_KEY`).
`years: [2026]` è l'anno sintetico del run; i dati coprono 2020–2024.

## Grano e chiave

- 1 riga = anno × codice HS6 × partner × flusso (8.596 righe; 187 partner; 14 risorse).
- Chiave naturale: `[year, hs_code, partner_code, flow]`. Verificata su 8.596 righe: 0 duplicati, 0 NULL.
- Flussi: `M` = import (3.256 righe), `X` = export (5.340); `reporter_code` è sempre `380` (Italia).
- Il partner `0` (World) è escluso dal clean per non contare due volte nei denominatori HHI.

## Qualità e caveat

- Valori in **USD** (`primary_value_usd`); peso netto in **kg** (`net_wgt_kg`); il prezzo unitario è `valore / peso`. In `mart_trade_bilateral` `unit_value_usd_per_kg` è forzato a `NULL` per `hs_code = 2716` (energia elettrica: 88 righe, tutte con peso 10–12 kg), escluso dal calcolo.
- Le 14 risorse (`gas_pipeline`, `gas_lng`, `gpl`, `petrolio_greggio`, `benzina`, `distillati_medi`, `fertilizzanti`, `rame`, `terre_rare`, `litio`, `cobalto`, `alluminio`, `ferro_acciaio`, `elettricita`) sono mappate a uno o più codici HS6 in `scripts/fetch_comtrade.py`; il gas è separato in pipeline/LNG/GPL.
- Nessun NULL nelle colonne correnti di `net_wgt_kg`, `primary_value_usd`, `hs_code_name`, `partner_name`.

## Mart

- `mart_trade_bilateral` — `[year, hs_code, partner_code, flow]`: valore, peso netto e prezzo unitario.
- `mart_trade_concentration` — `[year, resource]`: HHI, quote top-1/3/5, variazione HHI e `trend_status` per risorsa e anno.
- `mart_trade_balance` — `[year, resource]`: import/export, saldo e `trade_position`.
- `mart_trade_partners` — `[year, resource, flow, partner_code]`: valore, peso, prezzo e quota per partner (aggregato sugli HS6 della risorsa; simmetrico di `mart_comext_oil_partners`).
