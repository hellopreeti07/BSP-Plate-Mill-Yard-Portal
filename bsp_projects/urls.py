from django.contrib import admin
from django.urls import path
from plates import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.plate_list, name="plate_list"),
    path('selected/', views.selected_plates, name="selected_plates"),
    path('delete/<int:plate_id>/', views.delete_plate, name="delete_plate"),  # ✅ fixed
]