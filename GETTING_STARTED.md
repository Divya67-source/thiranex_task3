# Getting Started Guide - EDA Project

## 🎯 Quick Setup (5 Minutes)

### Step 1: Install Dependencies
```bash
cd THIRANEX3
pip install -r requirements.txt
```

### Step 2: Run the Project
```bash
python main.py
```

### Step 3: Wait for Completion
The script will display progress as it:
- Generates synthetic data
- Inspects and cleans data
- Performs statistical analysis
- Creates visualizations
- Generates reports

---

## 📂 What Gets Created

After running `python main.py`, you'll have:

### Data Files
- `data/raw_dataset.csv` - Original generated dataset
- `data/cleaned_dataset.csv` - Cleaned and processed dataset

### Reports
- `outputs/eda_report.txt` - Full analytical report
- `outputs/summary_insights.txt` - Quick summary of key findings

### Visualizations (12 files)
All saved in `visualizations/` folder as PNG images:
1. Distributions (histograms)
2. Box plots
3. Violin plots
4. Categorical bar plots
5. Correlation heatmap
6. Scatter plots
7. Line plots (trends)
8. Pie charts
9. Count plots
10. Pair plots
11. Performance analysis
12. Summary dashboard

---

## 🔍 Understanding the Output

### Console Output
You'll see progress messages like:
```
======================================================================
► STEP 1: DATA GENERATION
======================================================================

GENERATING SYNTHETIC DATASET
✓ Synthetic dataset generated successfully!
✓ Dataset saved to: ./data/raw_dataset.csv
✓ Dataset shape: (1000, 18)
```

### Report Preview
The console shows a preview of the generated report followed by the summary insights.

---

## 📊 Analyzing Results

### View the Full Report
```bash
# On Windows
type outputs\eda_report.txt

# On Mac/Linux
cat outputs/eda_report.txt
```

### View Visualizations
Open any PNG file in `visualizations/` folder with your image viewer:
- `visualizations/05_correlation_heatmap.png` - See variable relationships
- `visualizations/12_summary_dashboard.png` - Overview dashboard

### View Cleaned Data
```bash
# Open in Excel or your preferred tool
data/cleaned_dataset.csv
```

---

## 🛠️ Customization

### Change Dataset Size
Edit `config.py`:
```python
DATASET_SIZE = 500  # Change from 1000 to 500
```

### Change Visualization Style
Edit `config.py`:
```python
STYLE = 'darkgrid'  # Try: darkgrid, whitegrid, dark, white, ticks
```

### Use Your Own Data
Create `data/raw_dataset.csv` with your data, then in `main.py`:
```python
# Instead of: df_raw = generate_synthetic_dataset()
df_raw = pd.read_csv('data/raw_dataset.csv')
```

---

## 📖 Project Structure Explanation

```
main.py (ENTRY POINT)
    ↓
    ├→ data_generation.py (Creates dataset)
    ├→ data_inspection.py (Explores data)
    ├→ data_cleaning.py (Cleans data)
    ├→ statistical_analysis.py (Analyzes)
    ├→ visualization.py (Creates charts)
    └→ report_generation.py (Generates reports)
```

Each module is independent and reusable!

---

## 🎓 What You'll Learn

### Data Handling
- Loading and exploring datasets
- Cleaning and preprocessing
- Handling missing values
- Detecting outliers

### Statistics
- Computing descriptive statistics
- Finding correlations
- Understanding distributions
- Analyzing relationships

### Visualization
- Creating professional charts
- Choosing visualization types
- Combining multiple plots
- Saving high-quality images

### Python Skills
- Working with Pandas DataFrames
- NumPy numerical operations
- Matplotlib/Seaborn visualization
- Modular code architecture

---

## 🚨 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'pandas'"
**Solution:**
```bash
pip install -r requirements.txt
# OR
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Issue: Slow Performance
**Solution:** Reduce dataset size in `config.py`:
```python
DATASET_SIZE = 500  # Start with smaller size
```

### Issue: No output files
**Solution:** Check permissions:
```bash
# Create directories explicitly
mkdir -p data outputs visualizations
```

### Issue: Plots look compressed
**Solution:** Modify in `config.py`:
```python
FIGURE_SIZE = (16, 10)  # Increase size
```

---

## 📈 Example Workflow

### 1. Generate Report
```bash
python main.py
```

### 2. Review Summary
```bash
cat outputs/summary_insights.txt
```

### 3. Study Visualizations
Open `visualizations/` folder and view images

### 4. Read Full Report
```bash
cat outputs/eda_report.txt | less
```

### 5. Analyze Cleaned Data
```bash
# Use any tool (Excel, Pandas, etc.) to open:
data/cleaned_dataset.csv
```

---

## 💡 Tips & Tricks

### Tip 1: Multiple Runs
Run the script multiple times to regenerate with different random seeds:
```bash
python main.py  # Creates dataset A
python main.py  # Creates dataset B (overwrites previous)
```

### Tip 2: Backup Output
Keep important outputs:
```bash
cp outputs/eda_report.txt outputs/eda_report_backup.txt
cp data/cleaned_dataset.csv data/cleaned_dataset_backup.csv
```

### Tip 3: Change Random Seed
Edit `config.py` to get different synthetic data:
```python
RANDOM_SEED = 42   # Change this number
```

### Tip 4: View Progress in Real-Time
Monitor console output as it processes:
```bash
python main.py | tee execution.log
```

---

## 🔬 Understanding the Analysis

### Correlation Interpretation
```
Strong Positive (>0.7):  Variables move together
Strong Negative (<-0.7): Variables move opposite
Weak (between):          Little relationship
```

### Performance Categories
```
Excellent:         Final grade >= 90
Very Good:        80-89
Good:            70-79
Satisfactory:     60-69
Needs Improvement: < 60
```

### Outlier Detection (IQR Method)
```
Lower Bound = Q1 - 1.5 × IQR
Upper Bound = Q3 + 1.5 × IQR
Values outside bounds = Outliers
```

---

## 🎯 Next Steps

1. **Explore the Code** - Read comments and docstrings
2. **Modify Parameters** - Change settings in `config.py`
3. **Use Your Own Data** - Replace synthetic data
4. **Extend Analysis** - Add custom functions
5. **Share Results** - Use visualizations in presentations

---

## 📚 Learning Resources

### Topics to Explore
- Exploratory Data Analysis techniques
- Correlation and regression
- Data visualization best practices
- Statistical hypothesis testing

### Further Reading
- "Exploratory Data Analysis" by John Tukey
- Pandas official documentation
- Matplotlib gallery
- Seaborn tutorials

---

## ✅ Verification Checklist

After running the project, verify:

- [ ] All 12 visualizations created
- [ ] CSV files in `data/` folder
- [ ] Report file in `outputs/` folder
- [ ] No error messages in console
- [ ] Summary displays key statistics
- [ ] Charts are clear and readable

---

## 🎉 Success!

If you see this, you're ready:
```
======================================================================
✅ EDA PROJECT COMPLETED SUCCESSFULLY!
======================================================================
```

Now explore the outputs and learn from the analysis!

---

## 📞 Troubleshooting Reference

| Problem | Solution |
|---------|----------|
| Import Error | `pip install -r requirements.txt` |
| No Visuals | Check permissions in `visualizations/` |
| Slow Speed | Reduce `DATASET_SIZE` in config.py |
| Wrong Path | Ensure you're in `THIRANEX3/` directory |
| Memory Full | Use smaller dataset or close other apps |

---

**Ready to analyze? Let's go! 🚀**
