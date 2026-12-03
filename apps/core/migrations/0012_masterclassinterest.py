from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0011_studioevent_geo"),
    ]

    operations = [
        migrations.CreateModel(
            name="MasterclassInterest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("utm_source", models.CharField(blank=True, max_length=120)),
                ("utm_medium", models.CharField(blank=True, max_length=120)),
                ("utm_campaign", models.CharField(blank=True, max_length=160)),
                ("utm_content", models.CharField(blank=True, max_length=160)),
                ("landing_page", models.CharField(blank=True, max_length=300)),
                ("referrer", models.CharField(blank=True, max_length=300)),
                ("name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("industry", models.CharField(max_length=80)),
                ("role", models.CharField(blank=True, max_length=160)),
                ("experience", models.CharField(blank=True, max_length=40)),
                ("message", models.TextField(blank=True)),
                (
                    "consent_at",
                    models.DateTimeField(
                        blank=True,
                        help_text="When the visitor agreed we may use these details to reply.",
                        null=True,
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "Masterclass interest",
                "verbose_name_plural": "Masterclass interest",
                "ordering": ["-created_at"],
            },
        ),
    ]
