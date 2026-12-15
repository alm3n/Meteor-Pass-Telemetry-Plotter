import json
from datetime import datetime, timezone
import matplotlib.pyplot as plt

def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default

meta = load_json("dataset.json", {})
frames = load_json("pass_telemetry.json", [])

sat = meta.get("satellite", "METEOR")
dt = datetime.fromtimestamp(meta["timestamp"], tz=timezone.utc) if "timestamp" in meta else None
t_title = dt.strftime("%Y-%m-%d %H:%M:%S UTC") if dt else "Unknown Time"
t_file = dt.strftime("%Y%m%d_%H%M%S") if dt else "unknown"

def save_fig(fig, suffix):
    fig.tight_layout()
    fig.savefig(f"{sat}_{t_file}_{suffix}.png", dpi=150)

def get_entries(key):
    items = [(i, f[key]) for i, f in enumerate(frames) if key in f]
    if not items:
        print(f"No {key} data found.")
        return [], [], []
    idx, samples = zip(*items)
    keys = sorted(samples[0].keys())
    print(f"Found {key}: {len(samples)} frames across {len(keys)} channels.")
    return idx, samples, keys


a_idx, a_samples, a_keys = get_entries("analog_tlm")
if a_keys:
    unit_of = lambda k: "K" if "(258K)" in k or "(313K)" in k else "ADC"


    fig1, ax1 = plt.subplots(figsize=(12, 7))
    for k in a_keys:
        ax1.plot(a_idx, [s.get(k) for s in a_samples], "o-", ms=3, label=f"{k} [{unit_of(k)}]")
    ax1.set(title=f"{sat} Analog Telemetry (Combined) — {t_title}", xlabel="Telemetry Frame Index", ylabel="Value (Kelvin [K] or Raw ADC)")
    ax1.legend(loc="center left", bbox_to_anchor=(1, 0.5), fontsize="small")
    ax1.grid(True, alpha=0.5)
    save_fig(fig1, "analog_combined")


    fig2, axes2 = plt.subplots(len(a_keys), 1, figsize=(12, 1.4 * len(a_keys)), sharex=True, squeeze=False)
    for ax, k in zip(axes2.flat, a_keys):
        u = unit_of(k)
        ax.plot(a_idx, [s.get(k) for s in a_samples], "o-", ms=3, lw=1.5, color="tab:orange" if u == "K" else "tab:blue")
        ax.set_ylabel(f"{k}\n({u})", rotation=0, labelpad=15, ha="right", va="center", fontsize=8.5)
        ax.grid(True, ls="--", alpha=0.5)
    axes2[0, 0].set_title(f"{sat} Analog Telemetry (Orange = Kelvin, Blue = Raw ADC) — {t_title}")
    axes2[-1, 0].set_xlabel("Telemetry Frame Index")
    save_fig(fig2, "analog_stacked")


d_idx, d_samples, d_keys = get_entries("digital_tlm")
if d_keys:
    fig3, axes3 = plt.subplots(len(d_keys), 1, figsize=(13, 0.9 * len(d_keys)), sharex=True, squeeze=False)
    for ax, k in zip(axes3.flat, d_keys):
        raw = [str(s.get(k, "N/A")) for s in d_samples]
        states = sorted(set(raw))
        y = [states.index(v) for v in raw]
        color = "tab:red" if len(states) > 1 else "tab:green"

        ax.step(d_idx, y, where="post", color=color, lw=1.5)
        ax.scatter(d_idx, y, color=color, s=15)
        ax.set(yticks=range(len(states)), ylim=(-0.5, max(0.5, len(states) - 0.5)))
        ax.set_yticklabels(states, fontsize=7.5)
        ax.set_ylabel(k, rotation=0, labelpad=15, ha="right", va="center", fontsize=8)
        ax.grid(True, ls="--", alpha=0.5)
    axes3[0, 0].set_title(f"{sat} Digital Telemetry States (Red = Changed, Green = Constant) — {t_title}")
    axes3[-1, 0].set_xlabel("Telemetry Frame Index")
    save_fig(fig3, "digital_states")

if a_keys or d_keys:
    plt.show()
