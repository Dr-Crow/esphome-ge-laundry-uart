# Reproducing the comparisons

The recorded geometry runs used system pcbnew 9.0.2 and SciPy/NumPy. Install Shapely 2.1.2 and NetworkX 3.4.2 for the rail and branch steps. Create one output directory per native board. The scripts only load the board and write evidence.

```sh
mkdir -p metrics
python3 export.py board.kicad_pcb metrics/rail-geometry.json
python3 rail-audit.py metrics
python3 local-bypass.py metrics
OPENBLAS_NUM_THREADS=1 python3 ground-audit.py board.kicad_pcb .125 metrics/ground-0.125mm.csv
OPENBLAS_NUM_THREADS=1 python3 ground-audit.py board.kicad_pcb .25 metrics/ground-0.25mm.csv
python3 diode-sheet.py board.kicad_pcb metrics/D11-sheet.csv
python3 plane-coverage.py board.kicad_pcb metrics/reference-plane.csv
```

For the reported D11 cathode terminal pair, replace the raw graph resistance with total_mOhm from the 0.0125 mm diode-sheet row at the matching inner thickness. Other rail rows retain the graph values. Sheet electrodes are the D11 copper land, via land, and JP3 land on the arrival layer; via span uses the actual drill and assumed 20 µm wall.
