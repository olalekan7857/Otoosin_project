from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("Otoosin", "0013_contact_notification_recipients"),
    ]

    operations = [
        migrations.AddField(
            model_name="legaldocument",
            name="body",
            field=models.TextField(blank=True, default=""),
        ),
    ]
