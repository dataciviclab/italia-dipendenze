"""
test_smoke.py — Smoke test per italia-dipendenze

Verifica:
- Esistenza e integrita' dei mart parquet
- Contratti colonne (required_columns)
- Min rows per mart
"""

from pathlib import Path

import duckdb
import pytest

ROOT = Path(__file__).resolve().parent.parent
MART_DIR = ROOT / "out" / "data" / "mart"


# ── Contratti mart ──────────────────────────────────────────────────────────

MART_CONTRACTS = {
    "fao_fertilizer_consumption": {
        "mart_fertilizer_consumption": {
            "min_rows": 3,
            "required_columns": ["year", "country", "total_consumption_tonnes"],
        },
    },
    "eurostat_nrg_bal_c": {
        "mart_energy_balance": {
            "min_rows": 10,
            "required_columns": [
                "year",
                "product",
                "product_kind",
                "gross_import_dependency_pct",
                "net_import_dependency_pct",
                "gic_ktoe",
                "supply_ktoe",
            ],
        },
        "mart_energy_final_consumption": {
            "min_rows": 10,
            "required_columns": [
                "year",
                "product",
                "final_consumption_total_ktoe",
                "final_consumption_industry_ktoe",
                "final_consumption_transport_ktoe",
                "final_consumption_households_ktoe",
            ],
        },
    },
    "comtrade_bilateral": {
        "mart_trade_bilateral": {
            "min_rows": 10,
            "required_columns": ["year", "hs_code", "flow", "primary_value_usd", "unit_value_usd_per_kg"],
        },
        "mart_trade_concentration": {
            "min_rows": 1,
            "required_columns": ["year", "resource", "import_net_wgt_kg", "import_unit_value_usd_per_kg", "hhi", "top1_supplier", "top1_share_pct", "hhi_change", "trend_status"],
        },
        "mart_trade_balance": {
            "min_rows": 1,
            "required_columns": ["year", "resource", "import_value_usd", "import_unit_value_usd_per_kg", "export_value_usd", "balance_usd", "trade_position"],
        },
        "mart_trade_partners": {
            "min_rows": 10,
            "required_columns": ["year", "resource", "flow", "flow_label", "partner_code", "partner_name", "value_usd", "net_wgt_kg", "unit_value_usd_per_kg", "share_pct"],
        },
    },
    "comext_oil": {
        "mart_comext_oil_concentration": {
            "min_rows": 4,
            "required_columns": [
                "year",
                "product_group",
                "total_import_value_eur",
                "import_quantity_kg",
                "import_unit_value_eur_per_kg",
                "hhi",
                "top1_supplier",
                "top1_share_pct",
            ],
        },
        "mart_comext_oil_balance": {
            "min_rows": 4,
            "required_columns": [
                "year",
                "product_group",
                "import_value_eur",
                "export_value_eur",
                "balance_eur",
                "trade_position",
            ],
        },
    },
    "resource_dependency_compose": {
        "mart_resource_dependency": {
            "min_rows": 10,
            "required_columns": ["year", "resource", "physical_id_pct", "import_unit_value_usd_per_kg", "hhi", "top1_supplier", "data_source"],
        },
        "mart_energy_vs_trade": {
            "min_rows": 5,
            "required_columns": ["year", "product", "physical_id_pct", "import_unit_value_usd_per_kg", "risk_profile"],
        },
        "mart_refined_dependency": {
            "min_rows": 15,
            "required_columns": ["year", "resource", "physical_id_pct", "import_value_eur", "hhi", "top1_supplier", "risk_profile"],
        },
    },
}


def _find_mart_files(dataset: str, mart_name: str) -> list[Path]:
    """Trova i parquet di un mart specifico (handles year subdirs)."""
    pattern = MART_DIR / f"{dataset}"
    if not pattern.exists():
        return []
    files: list[Path] = []
    for year_dir in pattern.iterdir():
        if year_dir.is_dir():
            files.extend(year_dir.glob(f"{mart_name}*.parquet"))
    return files


@pytest.mark.smoke
class TestMartContracts:
    """Verifica contratti dei mart per ogni dataset."""

    @pytest.mark.parametrize(
        "dataset,mart_name,contract",
        [
            (ds, mart, contract)
            for ds, marts in MART_CONTRACTS.items()
            for mart, contract in marts.items()
        ],
        ids=[
            f"{ds}-{mart}"
            for ds, marts in MART_CONTRACTS.items()
            for mart in marts
        ],
    )
    def test_mart_exists_and_valid(self, dataset: str, mart_name: str, contract: dict):
        files = _find_mart_files(dataset, mart_name)
        if not files:
            pytest.skip(f"No mart files found for {dataset}/{mart_name}")

        con = duckdb.connect()
        all_rows = 0
        for f in files:
            df = con.execute(f"SELECT * FROM read_parquet('{f}')").fetchdf()
            all_rows += len(df)
            # Check required columns
            for col in contract["required_columns"]:
                assert col in df.columns, f"Missing column {col} in {f.name}"

        assert all_rows >= contract["min_rows"], (
            f"{dataset}/{mart_name}: {all_rows} rows < {contract['min_rows']}"
        )


@pytest.mark.smoke
class TestDataQuality:
    """Verifica data_quality nei mart."""

    def test_fertilizer_data_quality(self):
        files = _find_mart_files("fao_fertilizer_consumption", "mart_fertilizer_consumption")
        if not files:
            pytest.skip("Fertilizer mart not built yet")
        con = duckdb.connect()
        for f in files:
            df = con.execute(f"SELECT * FROM read_parquet('{f}')").fetchdf()
            assert "data_quality" in df.columns
            assert df["data_quality"].isin(["verified", "partial", "constructed"]).all()

    def test_energy_balance_data_quality(self):
        files = _find_mart_files("eurostat_nrg_bal_c", "mart_energy_balance")
        if not files:
            pytest.skip("Energy balance mart not built yet")
        con = duckdb.connect()
        for f in files:
            df = con.execute(f"SELECT * FROM read_parquet('{f}')").fetchdf()
            assert "data_quality" in df.columns
            assert df["data_quality"].isin(["verified", "partial", "constructed"]).all()
