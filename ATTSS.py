import json

frames = json.load(open("pass_telemetry.json", encoding="utf-8"))
samples = [f["analog_tlm"] for f in frames if "analog_tlm" in f]

for name in sorted(samples[0]):
    vals = [round(s[name], 2) for s in samples]
    print(f"{name}: start={vals[0]}, end={vals[-1]}, min={min(vals)}, max={max(vals)}")