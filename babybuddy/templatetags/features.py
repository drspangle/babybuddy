from django import template

from babybuddy.activity_features import Feature, feature_enabled
from babybuddy.features import can_show_feature

register = template.Library()


@register.simple_tag(takes_context=True)
def feature_access(context):
    """Expose presentation preferences alongside existing model permissions."""
    request = context["request"]
    return {
        feature.value: {
            action: can_show_feature(request.user, feature, action)
            and feature_enabled(request, feature)
            for action in ("view", "add")
        }
        for feature in Feature
    }
