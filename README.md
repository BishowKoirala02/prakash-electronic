# Prakash Electronic — Django storefront
Native Django templates replace the previous React interface. Original logo and CSS retained. Staff edit catalogue and homepage in authenticated Django admin. Prices and listings are not verified inventory. No checkout, payment, inventory synchronization or advertising integrations are implemented.

## Local setup
Python 3.12 recommended. In the project directory:
```
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
export DEBUG=1  # Windows PowerShell: $env:DEBUG='1'
python manage.py makemigrations shop
python manage.py migrate
python manage.py seed_demo --products
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and /admin/. Commit the generated migration files before production deployment. Demo products can be unpublished or deleted in admin. Use real HTTPS image URLs. Give staff only required model permissions.

## Online deployment (Render)
1. Create a private Git repository and upload project files, including generated migrations. Never commit db.sqlite3 or secrets.
2. Create a Render Blueprint from the repository using render.yaml. Choose hosting/database plans after checking charges; pre-deploy command availability depends on plan.
3. Set ALLOWED_HOSTS to the actual assigned host and any custom domain (comma-separated, no scheme). Set CSRF_TRUSTED_ORIGINS to HTTPS origins as needed. Keep DEBUG off. Verify DATABASE_URL and generated SECRET_KEY.
4. Deploy. If pre-deploy commands are not supported, run migrate and seed_demo from a secure shell before accepting traffic. Do not seed demo products on production.
5. In the service shell run `python manage.py createsuperuser`. Log in at /admin/ and add verified content.
6. Configure custom domain and DNS; confirm HTTPS, backups, admin permissions, search, enquiry flow and security checks (`python manage.py check --deploy`).

Deployment requires a hosting account and access. No live deployment was performed. Dependencies could not be installed in the authoring environment, so Django runtime tests remain outstanding.
