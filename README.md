# CSV Manager

A simple Django application to upload, store, and browse CSV data (Iris dataset example).

## Features

- Upload CSV files via a modern, drag-and-drop-friendly UI.
- Stores rows into a Django model (`UploadedCSV`).
- Paginated data view with species-based filtering.
- Responsive, modern UI with Bootstrap 5 and icons.
- AJAX upload with progress/feedback and helpful alerts.

## Quick Start

Prerequisites:
- Python 3.8+
- pip

1. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install django
```

(If you use a `requirements.txt`, install with `pip install -r requirements.txt`.)

3. Apply database migrations:

```bash
python manage.py migrate
```

4. Run the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Usage

- Go to **Upload CSV** to upload a CSV containing columns: `sepal_length,sepal_width,petal_length,petal_width,species`.
- After successful upload you'll be redirected to the data list where you can filter by species and navigate pages.

## Project Structure (important files)

- `manage.py` — Django management script
- `csv_upload_app/` — Django app containing models, views, templates
  - `models.py` — `UploadedCSV` model stores CSV rows
  - `views.py` — upload and listing views
  - `urls.py` — app routes
  - `templates/` — HTML templates
    - `base.html` — base layout
    - `include/navbar.html` — site navbar and modals
    - `csv_upload/` — upload and list pages
- `csv_upload_proj/` — project settings and URLs
- `static/` — static assets
  - `css/styles.css` — custom styling
  - `js/csv_ajax.js` — AJAX upload and UI behavior

## Notes

- The project uses Bootstrap 5 and Bootstrap Icons via CDN in `base.html`.
- Ensure `STATICFILES_DIRS` and `MEDIA_ROOT` are configured correctly in `settings.py` if you plan to serve uploaded files in production.
- Run `python manage.py makemigrations` and `python manage.py migrate` after any model changes.

## Contributing

Contributions are welcome — open an issue or submit a PR with improvements.

## License

MIT License — feel free to adapt and publish.

---

If you'd like, I can also:
- Add a `requirements.txt` and `.gitignore`.
- Create a short `README` section showing example CSV contents.
- Add CI or GitHub Actions workflow to run tests.

Tell me which of those you'd like next.