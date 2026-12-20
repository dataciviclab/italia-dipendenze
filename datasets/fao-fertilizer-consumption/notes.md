# Note tecniche — fao_fertilizer_consumption

## Fonte

FAO — dataset `RFN` (fertilizer consumption), Italia.
Script: `scripts/download_fao_fertilizer.py` (dati verificati cached, release FAO RFN 2025; nessuna chiamata live).
`years: [2026]` è l'anno sintetico del run; i dati coprono 2018–2023.

## Grano e chiave

- 1 riga = anno (6 righe; unico paese: Italia, `country_code = 380`).
- Chiave naturale: `[year]`. Verificata su 6 righe: 0 duplicati, 0 NULL.
- `total_consumption_tonnes` è il consumo totale di fertilizzanti in tonnellate; nessun breakdown per nutriente.

## Qualità e caveat

- Serie piccola e statica: i valori sono nella lista `VERIFIED_DATA` dello script; per aggiornare serve modificare lo script o riattivare la fonte live.
- Tutte le righe hanno `source = faostat_rfn`, `method = observed`, `data_quality = verified`.
- Valori 2018–2023: da 963.106,4 t (2018) a 808.421,9 t (2023).

## Mart

- `mart_fertilizer_consumption` — `[year]`: consumo totale per anno (6 righe).
