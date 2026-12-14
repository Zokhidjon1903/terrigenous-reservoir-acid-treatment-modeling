from pathlib import Path
import numpy as np
from with_tilda1 import terrigen

out = Path(__file__).resolve().parents[1] / "results"
out.mkdir(exist_ok=True)
fields = "p a cA cS cHS cW sW sO JA JS JHS JW_komp JW JM xf roW roO m vW vO K kW kO myuW".split()
def export(mpa):
    r = terrigen(mpa * 1e6)
    _, h, n, _, dt, last = r[:6]
    rows = []
    for j in [last//30, last//6, last//3, last-1, last]:
        cols = [np.full(n+1,j*dt), np.arange(n+1)*h]
        for v in r[6:30]:
            cols.append(np.broadcast_to(v[j],(n+1,)))
        rows.append(np.column_stack(cols))
    values = np.vstack(rows)
    assert np.isfinite(values).all()
    np.savetxt(out / f"profiles_{mpa:g}MPa.csv", values, fmt="%.12g", delimiter=",",
               header="time_s,x_m," + ",".join(fields), comments="")
    print(mpa, values.shape, flush=True)

if __name__ == "__main__":
    for pressure in [5, 7.5, 10]:
        export(pressure)
