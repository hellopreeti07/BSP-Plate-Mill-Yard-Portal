from django.db import models

# Create your models here.


class Plate(models.Model):
    CHILD_PLATE_NO = models.CharField(max_length=200, blank=True, null=True)
    CHILD_PLATE_THK = models.CharField("Thikness", max_length=100, blank=True, null=True)
    CHILD_PLATE_WTH = models.CharField("Width", max_length=100, blank=True, null=True)
    CHILD_PLATE_LTH = models.CharField("Length", max_length=100, blank=True, null=True)
    SPEC_CD = models.CharField("Specification Code", max_length=200, blank=True, null=True)
    LOC_CD = models.CharField("Location Code", max_length=200, blank=True, null=True)
    USAGE_GRP = models.CharField("Usage Group", max_length=200, blank=True, null=True)
    FINAL_INSP_RESULT = models.CharField("Final Inspection Result", max_length=200, blank=True, null=True)
    YD_LOC_CD = models.CharField("Yard Location Code", max_length=200, blank=True, null=True)

    def _str_(self):
        return self.CHILD_PLATE_NO or f"Plate {self.id}"
    
    # NEW: model to store plates the user has selected
class SelectedPlate(models.Model):
    plate = models.ForeignKey(Plate, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Selected: {self.plate.CHILD_PLATE_NO}"