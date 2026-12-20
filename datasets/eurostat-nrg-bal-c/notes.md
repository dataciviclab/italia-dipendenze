# Note tecniche — eurostat_nrg_bal_c

## Fonte

Eurostat SDMX `NRG_BAL_C` — bilanci energetici completi dell'Italia (geo `IT`, frequenza annuale, unità `KTOE`).
Tre richieste SDMX dichiarative (`fossil`, `power_renewables`, `other`), lette insieme con `mode: all`.
`years: [2026]` è l'anno sintetico del run; i dati coprono 1990–2024.

## Grano e chiave

- 1 riga = anno × prodotto SIEC × indicatore `nrg_bal` (11.235 righe; 25 prodotti; 16 indicatori; 35 anni).
- Chiave naturale: `[year, product, indicator]`. Verificata su 11.235 righe: 0 duplicati, 0 NULL.
- Etichette `product_label` / `indicator_label` vengono dalle codelist Eurostat `SIEC` e `NRG_BAL` (non da mappe hardcoded); `flag_label` dalla codelist `OBS_FLAG`.

## Qualità e caveat

- Valori in **KTOE** (`value_ktoe`); `data_quality` è `verified` per tutte le 11.235 righe; `flag`/`flag_label` sono NULL in tutte le righe correnti.
- I prodotti `TOTAL` e `BIOE` sono aggregati e vanno esclusi dalla matrice per risorsa del compose per evitare doppi conteggi.
- `net_import_dependency_pct` usa il GIC ufficiale Eurostat e la produzione delle trasformazioni (`TO`) per i prodotti secondari; `gross_import_dependency_pct` è diagnostica (per il petrolio somma greggio e raffinati).

## Mart

- `mart_energy_balance` — `[year, product]`: produzione, import, export, scorte, GIC, disponibilità, dipendenza netta/lorda, quota domestica (875 righe).
- `mart_energy_final_consumption` — `[year, product]`: consumi finali per settore (industria, trasporti, famiglie, …) (770 righe).
