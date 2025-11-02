# Medical Data Visualizer (Seaborn)

This project analyzes a medical examination dataset and creates two visualizations:

- A categorical bar plot that shows counts of good/bad outcomes for several categorical variables split by `cardio`.
- A heat map showing correlations between numeric features after cleaning implausible values.

Files
- `medical_examination.csv` - the dataset (placed in the project root).
- `medical_data_visualizer.py` - implementation of the processing and plotting functions.
- `main.py` - simple runner which saves `catplot.png` and `heatmap.png`.
- `test_module.py` - pytest tests verifying basic behavior.
- `requirements.txt` - required Python packages.

Usage
1. Install dependencies:

```powershell
pip install -r requirements.txt
```

2. Ensure `medical_examination.csv` is in the project folder.

3. Run the main script to produce the images:

```powershell
python main.py
```

4. Run tests:

```powershell
pytest -q
```
# Medical Data Visualizer (Seaborn)

This project analyzes a medical examination dataset and creates two visualizations:

- A categorical bar plot that shows counts of good/bad outcomes for several categorical variables split by `cardio`.
- A heat map showing correlations between numeric features after cleaning implausible values.

Files
- `medical_examination.csv` - the dataset (place it in the project root).
- `medical_data_visualizer.py` - implementation of the processing and plotting functions.
- `main.py` - simple runner which saves `catplot.png` and `heatmap.png`.
- `test_module.py` - pytest tests verifying basic behavior.

Usage
1. Install dependencies:

```powershell
pip install -r requirements.txt
```

2. Place `medical_examination.csv` in the project folder.

3. Run the main script to produce the images:

```powershell
python main.py
```

4. Run tests:

```powershell
pytest -q
```

Notes
- This project follows the freeCodeCamp "Medical Data Visualizer" project requirements.
- The code normalizes `cholesterol` and `gluc` so that 0 is good and 1 is bad, computes an `overweight` column
  using BMI > 25, and applies filtering before computing correlations for the heatmap.
