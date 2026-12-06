"""Small executable reference, not an exchange simulator or production adapter."""
from dataclasses import dataclass
from datetime import datetime
from math import isfinite

@dataclass(frozen=True)
class Tick:
    time: datetime
    price: float

def simulate(ticks,decision,entry,direction,tp,sl,cost_points=.5):
    if decision.tzinfo is None or any(t.time.tzinfo is None for t in ticks):
        raise ValueError("Explicit timezone required")
    if direction not in (-1,1) or min(tp,sl)<=0 or cost_points<0:
        raise ValueError("Invalid trade parameters")
    if not all(isfinite(x) for x in [entry,tp,sl,cost_points]) or any(not isfinite(t.price) for t in ticks):
        raise ValueError("Nonfinite prices")
    ordered=sorted(enumerate(ticks),key=lambda x:x[1].time) # Stable tie order
    eligible=[t for _,t in ordered if t.time>decision]
    if not eligible:raise ValueError("No post-decision observations")
    duplicates=len(ticks)-len({t.time for t in ticks})
    audit=dict(reordered_rows=sum(i!=j for j,(i,_) in enumerate(ordered)),
               duplicate_timestamps=duplicates)
    for tick in eligible:
        move=(tick.price-entry)*direction
        if move<=-sl:
            return dict(reason="stop",time=tick.time,net_points=move-cost_points,**audit)
        if move>=tp:
            return dict(reason="target",time=tick.time,net_points=tp-cost_points,**audit)
    last=eligible[-1]
    return dict(reason="eod",time=last.time,net_points=(last.price-entry)*direction-cost_points,**audit)
