"""Synthetic portfolio demonstration; not a production integration."""
def ctr(clicks, impressions):
    if clicks<0 or impressions<0 or clicks>impressions:
        raise ValueError("Invalid aggregate totals")
    return clicks/impressions if impressions else None
if __name__ == "__main__":
    assert ctr(20,1000)==0.02
    assert ctr(0,0) is None
    print("Synthetic CTR:",ctr(20,1000))
