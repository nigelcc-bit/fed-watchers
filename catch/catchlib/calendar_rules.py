"""Business-day rules for releases that are not on FRED (ISM)."""
from datetime import date, timedelta

import pandas as pd
from pandas.tseries.holiday import (AbstractHolidayCalendar, GoodFriday, Holiday, USLaborDay,
                                    USMartinLutherKingJr, USMemorialDay, USPresidentsDay,
                                    USThanksgivingDay, nearest_workday)


class NYSEApprox(AbstractHolidayCalendar):
    """Approximate NYSE full-day closures (no special closures such as national days of mourning)."""
    rules = [
        Holiday("NewYearsDay", month=1, day=1, observance=nearest_workday),
        USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay,
        Holiday("Juneteenth", month=6, day=19, start_date="2022-01-01", observance=nearest_workday),
        Holiday("IndependenceDay", month=7, day=4, observance=nearest_workday),
        USLaborDay, USThanksgivingDay,
        Holiday("Christmas", month=12, day=25, observance=nearest_workday),
    ]


def business_days(year, month):
    start = date(year, month, 1)
    end = (start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
    hols = set(NYSEApprox().holidays(start, end).date)
    d, out = start, []
    while d <= end:
        if d.weekday() < 5 and d not in hols:
            out.append(d)
        d += timedelta(days=1)
    return out


def ism_release_date(series_id, period):
    """Rule-based ISM release date for reference month `period` (YYYY-MM-01)."""
    p = pd.Timestamp(period)
    nxt = (p + pd.offsets.MonthBegin(1)).date()
    n = {"ISM_MFG": 1, "ISM_SVC": 3}[series_id] + (1 if nxt.month == 1 else 0)
    return business_days(nxt.year, nxt.month)[n - 1].isoformat()
