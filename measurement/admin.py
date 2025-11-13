from django.contrib import admin
from .models import Sensor, Measurement


@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description']
    list_display_links = ['id', 'name']
    search_fields = ['name', 'description']
    list_filter = ['name']
    ordering = ['id']
    readonly_fields = ['measurements_display']

    def measurements_display(self, obj):
        return ", ".join([str(measurement) for measurement in obj.measurements.all()[:5]])

    measurements_display.short_description = 'Последние измерения'


@admin.register(Measurement)
class MeasurementAdmin(admin.ModelAdmin):
    list_display = ['id', 'sensor', 'temperature', 'created_at', 'has_image']
    list_display_links = ['id', 'sensor']
    list_filter = ['sensor', 'created_at']
    search_fields = ['sensor__name', 'temperature']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at']

    def has_image(self, obj):
        return bool(obj.image)

    has_image.boolean = True
    has_image.short_description = 'Есть изображение'

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('sensor')