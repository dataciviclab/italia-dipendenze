# Note tecniche — resource_dependency_compose

## Fonte

Compose mart-only che unisce i clean/mart dei dataset del repo:
- `eurostat_nrg_bal_c` (`mart_energy_balance`)
- `comtrade_bilateral` (`mart_trade_concentration`)
- `fao_fertilizer_consumption` (`mart_fertilizer_consumption`)
- `comext_oil` (`mart_comext_oil_concentration`)

`years: [2026]` è l'anno sintetico del run; i dati reali coprono 1990–2024.

## Grano e chiave

- `mart_resource_dependency` — `[year, resource]` (906 righe): matrice risorsa × anno con dipendenza fisica, volume, valore import, HHI, top supplier, `data_source`, `data_quality`.
- `mart_energy_vs_trade` — `[year, resource]` (315 righe): prodotti energetici confrontati con HHI/partner commerciali; `G3000` è sdoppiato in `gas_pipeline` e `gas_lng` (per questo la chiave include `resource`, non solo `product`).
- `mart_refined_dependency` — `[year, resource]` (105 righe): gasolio, cherosene e olio combustibile con dipendenza fisica NRG_BAL_C e concentrazione Comext CN8.

## Qualità e caveat

- `physical_id_pct` è la **dipendenza netta** `(import − export) / disponibilità` (non il rapporto lordo import/disponibilità); i prodotti secondari usano la produzione delle trasformazioni (`TO`).
- Unità fisiche eterogenee: `physical_unit` vale `KTOE` (869 righe) o `TONNES` (6 righe) ed è `NULL` in 31 righe `trade_only` senza volume fisico (metalli e una riga fertilizzanti).
- `data_quality` distingue `verified` (entrambi i lati verificati), `partial` (uno dei due) e `constructed`; i NULL restano espliciti (non zero).
- `DISTILLATI_MEDI` aggrega gasolio+jet+olio combustibile per confrontarlo con il commercio HS6 `271019`; il dettaglio CN8 è in `mart_refined_dependency`.
