from django.shortcuts import render, redirect
from .models import Plate, SelectedPlate   # ✅ import both models
from django.db.models import Q

# Main list view
def plate_list(request):
    query = request.GET.get('q')
    if query:
        plates = Plate.objects.filter(
            Q(CHILD_PLATE_NO__icontains=query) |
            Q(CHILD_PLATE_THK__icontains=query) |
            Q(CHILD_PLATE_WTH__icontains=query) |
            Q(CHILD_PLATE_LTH__icontains=query) |
            Q(SPEC_CD__icontains=query) |
            Q(LOC_CD__icontains=query) |
            Q(USAGE_GRP__icontains=query) |
            Q(FINAL_INSP_RESULT__icontains=query) |
            Q(YD_LOC_CD__icontains=query)
        )
    else:
        plates = Plate.objects.all()
    return render(request, "home.html", {"plates": plates})
# Selected plates view
def selected_plates(request):
    if request.method == "POST":
        selected_ids = request.POST.getlist("selected_plates")  # collect checked plates
        for plate_no in selected_ids:
            plate = Plate.objects.filter(CHILD_PLATE_NO=plate_no).first()
            if plate:
                # Save only if not already selected
                SelectedPlate.objects.get_or_create(plate=plate)

        return redirect("selected_plates")  # redirect after saving

    # If GET request → show saved selected plates
    saved_plates = SelectedPlate.objects.all().order_by("-added_at")
    return render(request, "selected.html", {"plates": saved_plates})

from django.shortcuts import get_object_or_404

def delete_plate(request, plate_id):
    if request.method == "POST":
        sp = get_object_or_404(SelectedPlate, id=plate_id)
        sp.delete()
    return redirect("selected_plates")