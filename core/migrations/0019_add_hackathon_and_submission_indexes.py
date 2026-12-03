from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0018_auto_20210202_1444"),
    ]

    operations = [
        migrations.AddIndex(
            model_name="hackathon",
            index=models.Index(fields=["start", "end"], name="hackathon_start_end_idx"),
        ),
        migrations.AddIndex(
            model_name="submission",
            index=models.Index(fields=["hackathon", "team"], name="submission_hackathon_team_idx"),
        ),
    ]
