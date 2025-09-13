from django.contrib import admin
from .models import Plate

@admin.register(Plate)
class PlateAdmin(admin.ModelAdmin):
    list_display = (
        "CHILD_PLATE_NO",
        "CHILD_PLATE_THK",
        "CHILD_PLATE_WTH",
        "CHILD_PLATE_LTH",
        "SPEC_CD",
        "LOC_CD",
        "USAGE_GRP",
        "FINAL_INSP_RESULT",
        "YD_LOC_CD",
    )