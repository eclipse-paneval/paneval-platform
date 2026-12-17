from django.db import migrations


def clear_oidc_claims(apps, schema_editor):
    account = apps.get_model("user", "UserSocialAccount")
    account.objects.using(schema_editor.connection.alias).filter(social_platform="OC").update(extras={})


class Migration(migrations.Migration):
    dependencies = [("user", "0002_alter_usersocialaccount_social_platform")]
    operations = [migrations.RunPython(clear_oidc_claims, migrations.RunPython.noop)]
