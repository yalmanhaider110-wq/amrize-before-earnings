"""Amrize pre-earnings forecast. USD millions, except per-ton and per-share data."""
import argparse
import csv
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
PARAMS = json.loads((DATA / "financials.json").read_text())


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def volume_signals():
    observations = read_csv(DATA / "usgs.csv")
    series = []
    for period in read_csv(DATA / "periods.csv"):
        month = period["signal_month"]
        if period["usgs_issue"] > period["cutoff"][:7]:
            raise ValueError(f"USGS issue after cutoff for {month}")
        rows = {r["destination"]: float(r["yoy_pct"]) / 100 for r in observations
                if r["signal_month"] == month}
        national = rows.pop("National")
        if len(rows) != 9:
            raise ValueError(f"Incomplete plant districts for {month}")
        regional = median(rows.values())
        us_weight = PARAMS["volume"]["us_weight"]
        canada = float(period["canada_real_building_yoy_pct"]) / 100
        forecast = PARAMS["volume"]["signal_weight"] * (us_weight * regional + (1-us_weight) * canada)
        prior = float(period["prior_tons_m"])
        actual = float(period["actual_tons_m"]) if period["actual_tons_m"] else None
        series.append(dict(target=period["target"], cutoff=period["cutoff"], prior=prior,
                           actual=actual, seasonal=prior, national=prior*(1+national),
                           regional_yoy=regional, national_yoy=national, canada_yoy=canada,
                           forecast=prior*(1+forecast)))
    return series


def quarter(case, signal):
    p = PARAMS["q4_2025"]
    a = PARAMS["cases"][case]
    b = PARAMS["bridge"]
    tons = signal + p["cement_tons"] * a["volume_overlay"]
    price = p["cement_price"] * (1+a["cement_price_growth"])
    agg = p["aggregate_tons"] * (1+a["aggregate_volume_growth"])
    asp = p["aggregate_price"] * (1+a["aggregate_price_growth"])
    other = p["materials_sales"] - p["cement_tons"]*p["cement_price"] - p["aggregate_tons"]*p["aggregate_price"]
    revenue_changes = {
        "cement_volume": (tons-p["cement_tons"])*p["cement_price"],
        "cement_price": (price-p["cement_price"])*tons,
        "aggregate_volume": (agg-p["aggregate_tons"])*p["aggregate_price"],
        "aggregate_price": (asp-p["aggregate_price"])*agg,
        "residual": other*a["residual_growth"],
    }
    contributions = {k: v*b[k+"_flow"] for k,v in revenue_changes.items()}
    contributions["cost_headwind"] = -a["cost_headwind"]
    materials = p["materials_sales"] + sum(revenue_changes.values())
    earnings = p["materials_ebitda"] + sum(contributions.values())
    envelope = p["envelope_sales"]*(1+a["envelope_growth"])
    return dict(cement_tons=tons, cement_price=price, aggregate_tons=agg, aggregate_price=asp,
                materials_sales=materials, materials_ebitda=earnings, envelope_sales=envelope,
                envelope_ebitda=envelope*a["envelope_margin"], contributions=contributions)


def valuation(q, **overrides):
    d = PARAMS["dcf"] | overrides
    w, g, roic = d["wacc"], d["terminal_growth"], d["terminal_roic"]
    if not 0 <= g < min(w, roic):
        raise ValueError("Terminal growth must be below WACC and terminal ROIC.")
    nine = PARAMS["nine_months_2026"]
    mat, env = (q[k] + nine[k] for k in ("materials_sales", "envelope_sales"))
    mat_start = (q["materials_ebitda"]+nine["materials_ebitda"])/mat
    env_start = (q["envelope_ebitda"]+nine["envelope_ebitda"])/env
    corp = PARAMS["bridge"]["fy_corporate_costs"]
    history = []
    for t in range(6):
        prior_sales = mat + env
        if t:
            mat *= 1+d["materials_growth"]
            env *= 1+d["envelope_growth"]
            corp *= 1+d["corporate_growth"]
        sales = mat+env
        mm = mat_start + t/5*(d["materials_terminal_margin"]-mat_start)
        em = env_start + t/5*(d["envelope_terminal_margin"]-env_start)
        ebitda = mat*mm + env*em - corp
        da = sales*d["da_ratio"]
        cash_cost = sales*d["cash_adjustments_ratio"]
        nopat = (ebitda-da-cash_cost)*(1-d["tax"])
        capex = sales*d["capex_ratio"]
        nwc = (sales-prior_sales)*d["working_capital_rate"]
        fcff = nopat+da-capex-nwc
        # Normalize the short year-end stub using FY26 run-rate cash flow.
        cash = fcff*(d["stub_years"] if t == 0 else 1)
        pv = cash/(1+w)**(t+d["stub_years"])
        history.append(dict(year=2026+t, materials_sales=mat, envelope_sales=env,
                            materials_margin=mm, envelope_margin=em, corporate=corp,
                            ebitda=ebitda, da=da, cash_cost=cash_cost, nopat=nopat,
                            capex=capex, delta_nwc=nwc, fcff=fcff, pv=pv))
    terminal = nopat*(1+g)*(1-g/roic)/(w-g)
    pv_terminal = terminal/(1+w)**(5+d["stub_years"])
    ev = sum(r["pv"] for r in history)+pv_terminal
    market = PARAMS["market"]
    return dict(value=(ev-market["net_debt"])/market["shares_m"], ev=ev,
                terminal_share=pv_terminal/ev, years=history)


def implied_margin(q, **overrides):
    """DCF is affine in the terminal materials margin with all other inputs fixed."""
    start = PARAMS["dcf"]["materials_terminal_margin"]
    value = valuation(q, **overrides)["value"]
    slope = (valuation(q, materials_terminal_margin=start+0.01, **overrides)["value"]-value)/0.01
    return start+(PARAMS["market"]["share_price"]-value)/slope


def capital_cost():
    c = PARAMS["capital_cost"]
    m = PARAMS["market"]
    equity = m["share_price"] * m["shares_m"]
    weight = equity / (equity + c["gross_debt"])
    equity_cost = c["treasury_10y"] + c["levered_beta"] * c["equity_premium"]
    debt_cost = (c["treasury_10y"] + c["credit_spread"]) * (1 - PARAMS["dcf"]["tax"])
    return weight * equity_cost + (1 - weight) * debt_cost


def market_wacc(q):
    """Find the discount rate that prices the base cash flows at the observed close."""
    price = PARAMS["market"]["share_price"]
    low, high = PARAMS["dcf"]["terminal_growth"] + 0.0001, 0.50
    if not valuation(q, wacc=high)["value"] <= price <= valuation(q, wacc=low)["value"]:
        raise ValueError("The observed price falls outside the discount-rate bracket.")
    for _ in range(60):
        mid = (low + high) / 2
        if valuation(q, wacc=mid)["value"] > price:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def signal_checks(forecasts):
    """Replay the same district exclusions over all available vintages."""
    raw = read_csv(DATA / "usgs.csv")
    periods = read_csv(DATA / "periods.csv")
    regions = sorted({r["destination"] for r in raw} - {"National"})
    results = []
    for exclusion in [None, *regions]:
        estimates = []
        errors = []
        for period, f in zip(periods, forecasts):
            values = [float(r["yoy_pct"])/100 for r in raw
                      if r["signal_month"] == period["signal_month"] and
                      r["destination"] not in {"National", exclusion}]
            us = PARAMS["volume"]["us_weight"]
            signal = us * median(values) + (1-us) * f["canada_yoy"]
            estimate = f["prior"] * (1 + PARAMS["volume"]["signal_weight"] * signal)
            estimates.append(estimate)
            if f["actual"] is not None:
                errors.append(abs(estimate-f["actual"]))
        results.append(dict(excluded=exclusion or "None", q4_tons_m=estimates[-1],
                            historical_mae_m=sum(errors)/len(errors)))
    return results


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({key: format(value, ".12g") if isinstance(value, float) else value
                             for key, value in row.items()})


def build(directory):
    directory.mkdir(exist_ok=True, parents=True)
    forecasts = volume_signals()
    write_csv(directory/"volume_benchmarks.csv", forecasts)
    write_csv(directory/"district_checks.csv", signal_checks(forecasts))
    cases = []
    for case in PARAMS["cases"]:
        q = quarter(case, forecasts[-1]["forecast"])
        v = valuation(q)
        cases.append(dict(case=case, **{k:a for k,a in q.items() if k!="contributions"},
                          group_fy26_ebitda=v["years"][0]["ebitda"], value_per_share=v["value"]))
        if case == "base":
            market = PARAMS["market"]
            ev_at_close = market["share_price"] * market["shares_m"] + market["net_debt"]
            write_csv(directory/"market_checks.csv", [dict(
                estimated_wacc=capital_cost(), break_even_wacc=market_wacc(q),
                market_enterprise_value_m=ev_at_close,
                market_ev_to_fy26_ebitda=ev_at_close/v["years"][0]["ebitda"],
                dcf_ev_to_fy26_ebitda=v["ev"]/v["years"][0]["ebitda"])])
            write_csv(directory/"implied_margins.csv", [
                dict(wacc=w, required_fy31_materials_margin=implied_margin(q,wacc=w))
                for w in (.075,.08,.085,.09,.095)])
            write_csv(directory/"dcf.csv", v["years"])
            write_csv(directory/"earnings_bridge.csv", [dict(driver=k,ebitda_change_m=a)
                        for k,a in q["contributions"].items()])
            write_csv(directory/"sensitivity.csv", [dict(wacc=w, terminal_growth=g,
                        value_per_share=valuation(q,wacc=w,terminal_growth=g)["value"])
                        for w in (.075,.08,.085,.09,.095) for g in (.015,.02,.025,.03,.035)])
            print(f"Base value {v['value']:.2f} | implied 2031 materials margin {implied_margin(q):.2%}")
    write_csv(directory/"scenarios.csv", cases)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT/"outputs")
    build(parser.parse_args().out)
