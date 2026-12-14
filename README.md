# Sandstone acid treatment | Code and simulation results

The model simulates two-phase flow and mineral dissolution over 30 days. The well pressure is 5, 7.5 or 10 MPa. Initial reservoir pressure is 2 MPa.

## Reproduce the calculations

Run from the repository root with Python 3.12 in a virtual environment.

```sh
python -m pip install -r code/requirements.txt
python code/export_profiles.py
python code/main_with_tilda.py
```

- [Solver](code/with_tilda1.py) defines the model and inputs. The [parameter comparison](data/parameters.csv) is a reference, not a configuration file. Blank cells indicate settings absent from the comparison table.
- [Profiles](results/) were computed with Python 3.12 and NumPy 2.3.5. Each file has 601 positions from 0 to 30 m at 0.05 m spacing. The time step is 1,000 s. The first four samples (86,000, 432,000, 864,000 and 2,591,000 s) correspond to nominal plot labels of 1, 5, 10 and 30 days. The last sample is exactly 30 days (2,592,000 s).
- [Summary](results/summary.csv) reports porosity and permeability at the well, water saturation at 1 m and the front estimator. The solver searches only the first 3 m for acid fractions above 1e-50. A reported front of 3 m is a search limit.
- [Figures](figures/) are archived outputs of the original plotting workflow. The final command reruns the model and writes PNGs to a separate local folder, `with_tilda1/`. It can require several GB of RAM.

## Interpreting the profiles

Column names follow the solver. Pressure p is in Pa, permeability K in m², velocities vW and vO in m/s, densities roW and roO in kg/m³ and viscosity myuW in Pa·s. m denotes porosity, sW and sO phase saturations, kW and kO relative permeabilities, c-prefixed fields component fractions and J-prefixed fields source terms. xf is repeated across each time slice.

**Parameter note.** Calculations preserve the supplied solver values sW0 = 0.4 and sWE = 0.2. Table 6 lists 0.2 and 0.1 respectively. With initial oil saturation 0.6, the solver starts with a total saturation of 1. The reference case is 7.5 MPa.
