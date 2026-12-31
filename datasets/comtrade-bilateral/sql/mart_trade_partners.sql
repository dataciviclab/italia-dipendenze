-- Partner commerciali per risorsa × anno × flusso, aggregando gli HS6 della
-- risorsa. Simmetrico di mart_comext_oil_partners per il commercio Comtrade.
WITH base AS (
    SELECT
        year,
        resource,
        flow,
        partner_code,
        any_value(partner_name) AS partner_name,
        any_value(flow_label) AS flow_label,
        SUM(primary_value_usd) AS value_usd,
        SUM(net_wgt_kg) AS net_wgt_kg
    FROM clean_input
    GROUP BY year, resource, flow, partner_code
),
tot AS (
    SELECT year, resource, flow, SUM(value_usd) AS total_value_usd
    FROM base
    GROUP BY year, resource, flow
)
SELECT
    b.year,
    b.resource,
    b.flow,
    b.flow_label,
    b.partner_code,
    b.partner_name,
    ROUND(b.value_usd, 0) AS value_usd,
    ROUND(b.net_wgt_kg, 0) AS net_wgt_kg,
    ROUND(
        CASE
            WHEN b.net_wgt_kg > 0 AND b.resource <> 'elettricita'
            THEN b.value_usd / b.net_wgt_kg
            ELSE NULL
        END,
        4
    ) AS unit_value_usd_per_kg,
    ROUND(b.value_usd / NULLIF(t.total_value_usd, 0) * 100, 2) AS share_pct,
    'un_comtrade' AS source,
    'observed' AS method,
    'verified' AS data_quality
FROM base b
JOIN tot t USING (year, resource, flow)
ORDER BY b.year, b.resource, b.flow, b.value_usd DESC, b.partner_code
