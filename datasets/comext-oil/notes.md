# Note tecniche — comext_oil

## Fonte

Eurostat Comext `DS-045409` — Italia, prodotti petroliferi per gruppo CN8 e partner.
Script: `scripts/fetch_comext_oil.py` (endpoint Comext dedicato, senza chiave).
`years: [2026]` è l'anno sintetico del run; i dati coprono 2020–2024.

## Grano e chiave

- 1 riga = anno × gruppo prodotto × flusso × partner (2.086 righe; 177 partner).
- Chiave naturale: `[year, product_group, flow, partner_code]`. Verificata su 2.086 righe: 0 duplicati, 0 NULL; nessun NULL nelle colonne del clean.
- Gruppi: `gasolio` (518 righe), `jet` (305), `lubrificanti` (992), `olio_combustibile` (271).
- Flussi: `1` = imports (705 righe), `2` = exports (1.381).

## Qualità e caveat

- Valori in **euro** (`value_eur`); quantità in `quantity_100kg` (100 kg) e prezzo unitario `unit_value_eur_per_kg`; i mart espongono le quantità in kg.
- I gruppi CN8 sono aggregazioni di codici HS 2710 19 definite in `scripts/fetch_comext_oil.py`; partner aggregati (`WORLD`, `EU`, `EA`, `XX`) esclusi.
- Il clean filtra `flow IN ('1','2')` e partner non nulli.

## Mart

- `mart_comext_oil_concentration` — `[year, product_group]`: import, HHI, top-1/3/5, numero fornitori, livello di concentrazione.
- `mart_comext_oil_balance` — `[year, product_group]`: import/export in valore, quantità e prezzo unitario, saldo e posizione commerciale.
- `mart_comext_oil_partners` — `[year, product_group, flow, partner_code]`: valori, quote e prezzo per partner.
