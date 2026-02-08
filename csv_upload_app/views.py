from django.shortcuts import render
from django.http import HttpResponse, HttpRequest, JsonResponse
import os, csv, io
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from .models import UploadedCSV


# Home view to render the upload form
def home(request: HttpRequest) -> HttpResponse:
    return render(request, 'base.html')




def upload_csv(request: HttpRequest) -> HttpResponse:
    if request.method == "POST" and request.FILES.get("csv_file"):
        csv_file = request.FILES["csv_file"]

        # Ensure the file is a CSV
        if not csv_file.name.endswith('.csv'):
            return JsonResponse({"error": "Please upload a valid CSV file."}, status=400)

        # Save the CSV file to the media/uploads/ directory
        fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, "uploads"))
        
        filename = fs.save(csv_file.name, csv_file)
        file_path = os.path.join(settings.MEDIA_ROOT, "uploads", filename)

        try:
            # Read the saved CSV file
            with open(file_path, mode="r", encoding="utf-8") as f:
                csv_reader = csv.reader(f)
                next(csv_reader)  # Skip header row

                uploaded_entries = []
                for row in csv_reader:
                    try:
                        upload_instance = UploadedCSV.objects.create(
                            sepal_length=float(row[0]),
                            sepal_width=float(row[1]),
                            petal_length=float(row[2]),
                            petal_width=float(row[3]),
                            species=row[4]
                        )
                        uploaded_entries.append(upload_instance.id)
                    except Exception as e:
                        return JsonResponse({"error": f"Error processing row {row}: {str(e)}"}, status=400)

            return JsonResponse({"message": "CSV uploaded successfully!", "uploaded_count": len(uploaded_entries)})

        except Exception as e:
            return JsonResponse({"error": f"File processing error: {str(e)}"}, status=400)

    return render(request, "csv_upload/csv_upload.html")


from django.core.paginator import Paginator
from django.shortcuts import render


def csv_data_list(request):
    species_filter = request.GET.get('species')

    queryset = UploadedCSV.objects.all().order_by('id')

    if species_filter:
        queryset = queryset.filter(species=species_filter)

    paginator = Paginator(queryset, 25)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    species_list = UploadedCSV.objects.values_list(
        'species', flat=True
    ).distinct()

    context = {
        'page_obj': page_obj,
        'species_list': species_list,
        'selected_species': species_filter
    }
    return render(request, 'csv_upload/csv_data_list.html', context)
