#!/usr/bin/env python3
"""Generate a 50-year monthly DCA tracker CSV for QQQM."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "spreadsheet" / "QQQM_DCA_Tracker.csv"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    rows.extend(
        [
            ["Config", "Value", "Notes"],
            ["Ticker", "QQQM", "Target ETF"],
            ["Start Date", "2026-05-01", "First planned contribution date"],
            ["Monthly Budget USD", "200", "User-defined monthly gross budget"],
            ["Fee per Trade USD", "0.25", "Webull fee per order"],
            ["Investment Horizon Years", "50", "Used to generate schedule rows"],
            ["Expected Annual Return %", "8", "For projection only"],
            ["USD/MYR Spot (manual)", "", "Update monthly before converting"],
            ["Discipline Rule", "No skip without written reason", "If skipped, double next month only if cash allows"],
            [],
            [
                "Month #",
                "Planned Trade Date",
                "Target Gross USD",
                "Fee USD",
                "Target Net Invested USD",
                "USD/MYR Used",
                "MYR Needed",
                "Est. QQQM Price",
                "Planned Shares",
                "Actual Trade Date",
                "Actual Gross USD",
                "Actual Fee USD",
                "Actual Net USD",
                "Actual Shares",
                "Actual QQQM Price",
                "Status",
                "Days Late",
                "Cumulative Net USD",
                "Cumulative Shares",
                "Avg Cost / Share",
                "Portfolio Value USD",
                "Unrealized P/L USD",
                "Projection @ 8% (End of Month)",
                "Notes",
            ],
        ]
    )

    first_data_row = 12
    months = 50 * 12
    for i in range(months):
        r = first_data_row + i
        month_num = i + 1

        planned_date = f"=EDATE($B$3,A{r}-1)"
        target_gross = "=$B$4"
        fee = "=$B$5"
        target_net = f"=MAX(C{r}-D{r},0)"
        usdmyr = f'=IF(F{r}="",$B$8,F{r})'
        myr_needed = f'=IF(F{r}="","",C{r}*F{r})'
        planned_shares = f'=IF(H{r}="","",E{r}/H{r})'

        actual_net = f'=IF(J{r}="","",MAX(J{r}-K{r},0))'
        status = (
            f"=IF(J{r}>0,\"DONE\",IF(TODAY()<B{r},\"UPCOMING\","
            f"IF(TODAY()<=B{r}+5,\"DUE NOW\",\"OVERDUE\")))"
        )
        days_late = f"=IF(J{r}>0,MAX(I{r}-B{r},0),MAX(TODAY()-B{r},0))"

        if i == 0:
            cum_net = f'=IF(L{r}="",0,L{r})'
            cum_shares = f'=IF(M{r}="",0,M{r})'
            projection = f"=L{r}"
        else:
            prev = r - 1
            cum_net = f'=Q{prev}+IF(L{r}="",0,L{r})'
            cum_shares = f'=R{prev}+IF(M{r}="",0,M{r})'
            projection = f'=W{prev}*(1+$B$7/12/100)+IF(L{r}="",0,L{r})'

        avg_cost = f"=IF(R{r}=0,0,Q{r}/R{r})"
        port_value = f"=IF(R{r}=0,0,R{r}*N{r})"
        pnl = f"=IF(U{r}=0,0,U{r}-Q{r})"

        rows.append(
            [
                month_num,
                planned_date,
                target_gross,
                fee,
                target_net,
                "",
                myr_needed,
                "",
                planned_shares,
                "",
                "",
                "=$B$5",
                actual_net,
                "",
                "",
                status,
                days_late,
                cum_net,
                cum_shares,
                avg_cost,
                port_value,
                pnl,
                projection,
                "",
            ]
        )

    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


if __name__ == "__main__":
    main()
