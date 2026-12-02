@"
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python vane/mysite/manage.py collectstatic --no-input
python vane/mysite/manage.py migrate
python vane/mysite/manage.py shell -c "from django.contrib.auth import get_user_model; U = get_user_model(); u, _ = U.objects.get_or_create(username='vanesa', defaults={'is_staff': True, 'is_superuser': True}); u.set_password('pulga1234'); u.save()"
"@ | Out-File -Encoding ascii vane/mysite/build.sh

