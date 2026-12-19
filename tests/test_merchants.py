from payouts import merchants


def _db():
    conn = merchants.connect()
    merchants.create_schema(conn)
    merchants.add_merchant(conn, "M1", "Annapurna Kirana", "Pune")
    merchants.add_merchant(conn, "M2", "Cloud Tiffin", "Pune")
    merchants.add_merchant(conn, "M3", "Bengaluru Brews", "Bengaluru")
    merchants.add_merchant(conn, "M4", "Old Store", "Pune", status="suspended")
    return conn


def test_by_city_sorted_and_filtered():
    names = [m["name"] for m in merchants.merchants_by_city(_db(), "Pune")]
    assert names == ["Annapurna Kirana", "Cloud Tiffin"]


def test_search_by_prefix():
    assert [m["merchant_id"] for m in merchants.search_merchants(_db(), "Cloud")] == ["M2"]


def test_status_filter():
    assert [m["merchant_id"] for m in merchants.merchants_by_city(_db(), "Pune", "suspended")] == ["M4"]
