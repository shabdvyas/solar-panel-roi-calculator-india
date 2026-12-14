"""Solar Panel ROI Calculator India - subsidy-aware cost, savings and payback estimate."""
# Indicative PM Surya Ghar style subsidy slabs (estimate only; verify current scheme)
def subsidy(kw):
    if kw<=1: return 30000
    if kw<=2: return 60000
    return 78000  # capped at 3 kW and above
def analyse(kw,monthly_units,tariff=7.5,cost_per_kw=65000,sun_hours=4.5):
    gross=round(kw*cost_per_kw); sub=subsidy(kw); net=gross-sub
    gen_month=round(kw*sun_hours*30*0.8)  # 0.8 system efficiency
    saved_units=min(gen_month,monthly_units)
    monthly_saving=round(saved_units*tariff)
    payback=round(net/max(monthly_saving*12,1),1)
    lifetime=monthly_saving*12*25
    return {"gross":gross,"subsidy":sub,"net":net,"gen_month":gen_month,
            "monthly_saving":monthly_saving,"payback_years":payback,"lifetime_saving":lifetime}
def main():
    print("=== Solar Panel ROI Calculator India (estimates only) ===")
    for kw,units in [(1,150),(3,400),(5,700),(10,1400)]:
        r=analyse(kw,units)
        print(f"\n{kw} kW | usage {units} units/month")
        print(f"  Gross Rs {r['gross']:,} - subsidy Rs {r['subsidy']:,} = net Rs {r['net']:,}")
        print(f"  Generates ~{r['gen_month']} units/month, saves ~Rs {r['monthly_saving']:,}/month")
        print(f"  Payback ~{r['payback_years']} years | 25-year saving ~Rs {r['lifetime_saving']:,}")
    print("\nNote: subsidy/tariff vary by state and scheme - confirm before buying.")
if __name__=="__main__": main()
