from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


from babybuddy.activity_features import Feature


def validate_hidden_features(value):
    if not isinstance(value, list) or any(
        not isinstance(feature, str) or feature not in Feature.values
        for feature in value
    ):
        raise ValidationError(_("Select valid features."), code="invalid_feature")


def hidden_features_for(user):
    settings = getattr(user, "settings", None)
    return getattr(settings, "hidden_features", ())


def can_show_feature(user, feature, action="view"):
    return feature not in hidden_features_for(user) and user.has_perm(
        f"core.{action}_{feature}"
    )
