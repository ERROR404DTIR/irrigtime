#!/usr/bin/env python3
"""Estimate irrigation runtime from target water and emitter flow."""
import argparse,json
def calculate(plants,liters,flow):
    if min(plants,liters,flow)<=0: raise ValueError("All inputs must be positive.")
    need=plants*liters; hours=need/flow
    return {"water_l":need,"runtime_min":hours*60,"runtime_h":hours}
def main():
    p=argparse.ArgumentParser(description="Irrigation runtime estimator")
    for k,v in [("plants",24),("liters",2),("flow",4)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert calculate(24,2,4)["runtime_min"]==720; print("Self-test passed."); return
        print(json.dumps(calculate(a.plants,a.liters,a.flow),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
