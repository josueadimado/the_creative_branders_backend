from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0014_masterclassinterest_phone_whatsapp_optional"),
    ]

    operations = [
        migrations.AlterField(
            model_name="masterclassinterest",
            name="email",
            field=models.EmailField(blank=True, max_length=254),
        ),
    ]
