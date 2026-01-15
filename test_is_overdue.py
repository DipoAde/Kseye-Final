import pandas as pd
import pytest
import is_overdue as mod


def test_clean_data_parses_dates_and_normalises_returned():
    df = pd.DataFrame(
        [
            {"book_id": "B001", "borrower_id": "U1", "due_date": "2026-01-10", "returned": "TRUE"},
            {"book_id": "B002", "borrower_id": "U2", "due_date": "not-a-date", "returned": "false"},
        ]
    )

    out = mod.clean_data(df)

    # due_date becomes datetime; invalid dates become NaT
    assert pd.api.types.is_datetime64_any_dtype(out["due_date"])
    assert pd.isna(out.loc[1, "due_date"])

    # returned normalised to boolean
    assert out.loc[0, "returned"] == True
    assert out.loc[1, "returned"] == False


def test_filter_overdue_books_returns_only_overdue_and_unreturned(monkeypatch):
    fixed_today = pd.Timestamp("2026-01-14").normalize()
    monkeypatch.setattr(pd.Timestamp, "today", staticmethod(lambda: fixed_today))

    df = pd.DataFrame(
        [
            {"book_id": "B001", "borrower_id": "U1", "due_date": "2026-01-10", "returned": "false"},  # overdue, keep
            {"book_id": "B002", "borrower_id": "U2", "due_date": "2026-01-20", "returned": "false"},  # not overdue, drop
            {"book_id": "B003", "borrower_id": "U3", "due_date": "2026-01-10", "returned": "true"},   # returned, drop
        ]
    )

    cleaned = mod.clean_data(df)
    overdue = mod.filter_overdue_books(cleaned)

    assert overdue["book_id"].tolist() == ["B001"]