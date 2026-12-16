import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name='Project',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=150)),
                ('github_url', models.URLField(max_length=500)),
                ('presentation', models.FileField(upload_to='presentations/', validators=[django.core.validators.FileExtensionValidator(['ppt', 'pptx'])])),
                ('status', models.CharField(choices=[('unchecked', 'Unchecked'), ('checked', 'Checked'), ('incomplete', 'Incomplete')], default='unchecked', max_length=10)),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
