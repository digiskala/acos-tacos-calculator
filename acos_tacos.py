"""ACoS, TACoS and ROAS calculator for marketplace advertising."""


def calculate_acos_tacos(ad_spend, ad_sales, total_sales):
    """Return ACoS, TACoS, ROAS and organic-sales figures.

    ad_sales is revenue attributed to ads; total_sales is all revenue
    (ad-attributed plus organic) over the same period. Raises ValueError on
    negative inputs, zero denominators, or ad_sales > total_sales.
    """
    for name, value in (("ad_spend", ad_spend), ("ad_sales", ad_sales),
                        ("total_sales", total_sales)):
        if value is None or value < 0:
            raise ValueError(f"{name} must be zero or greater")
    if ad_spend == 0:
        raise ValueError("ad_spend must be greater than zero")
    if ad_sales == 0:
        raise ValueError("ad_sales must be greater than zero")
    if total_sales == 0:
        raise ValueError("total_sales must be greater than zero")
    if ad_sales > total_sales:
        raise ValueError("ad_sales cannot exceed total_sales")

    acos_pct = ad_spend / ad_sales * 100
    tacos_pct = ad_spend / total_sales * 100
    roas = ad_sales / ad_spend
    organic_sales = total_sales - ad_sales
    organic_share_pct = organic_sales / total_sales * 100

    notes = []
    if acos_pct > 100:
        notes.append("ACoS is above 100%: ad spend exceeds ad-attributed sales.")
    if tacos_pct < acos_pct:
        notes.append(
            "TACoS is lower than ACoS because total sales include organic "
            "(non-ad) sales, so ads are a smaller share of the whole business "
            "than of ad-attributed sales alone.")
    else:
        notes.append(
            "TACoS equals ACoS: all sales in this period were ad-attributed, "
            "with no organic sales recorded.")
    notes.append(
        f"Organic (non-ad) sales are {organic_share_pct:.1f}% of total sales.")

    return {
        "acos_pct": acos_pct,
        "tacos_pct": tacos_pct,
        "roas": roas,
        "organic_sales": organic_sales,
        "organic_share_pct": organic_share_pct,
        "interpretation": notes,
    }
