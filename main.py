"""Turn $25 into more in 7 days: one estate-sale teak side table, restored and relisted."""

LINE = (
    "Saturday 8am: buy the scratched teak side table for $20 at the estate sale, "
    "spend $5 on sandpaper and oil, relist it Sunday night at $95, sell by day 5; "
    "if it sits, take $60 firm at the flea market."
)


BUDGET = {"table": 20, "sandpaper_and_oil": 5}
LIST_PRICE = 95
FALLBACK_PRICE = 60


def main() -> None:
    spent = sum(BUDGET.values())
    assert spent == 25, spent
    assert FALLBACK_PRICE < LIST_PRICE
    print(LINE)


if __name__ == "__main__":
    main()
