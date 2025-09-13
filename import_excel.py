import os, django, pandas as pd

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bsp_projects.settings')
django.setup()

from plates.models import Plate

# Path to Excel file
file = 'Book1.xlsx'   # 👈 Use your file name

# Read Excel
df = pd.read_excel(file, engine='openpyxl')

# Show column names for debugging
print("Excel columns:", df.columns.tolist())

# Replace NaN with empty string
df = df.fillna('')

# Loop rows and save
for _, row in df.iterrows():
    Plate.objects.update_or_create(
    CHILD_PLATE_NO=str(row.get('CHILD_PLATE_NO', '')).strip(),
    defaults={
        "CHILD_PLATE_THK": str(row.get('CHILD_PLATE_THK', '')).strip(),
        "CHILD_PLATE_WTH": str(row.get('CHILD_PLATE_WTH', '')).strip(),
        "CHILD_PLATE_LTH": str(row.get('CHILD_PLATE_LTH', '')).strip(),
        "SPEC_CD": str(row.get('SPEC_CD', '')).strip(),
        "LOC_CD": str(row.get('LOC_CD', '')).strip(),
        "USAGE_GRP": str(row.get('USAGE_GRP', '')).strip(),
        "FINAL_INSP_RESULT": str(row.get('FINAL_INSP_RESULT', '')).strip(),
        "YD_LOC_CD": str(row.get('YD_LOC_CD', '')).strip(),
    }
)
print("✅ Import finished!")