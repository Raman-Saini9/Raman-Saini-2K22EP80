from django.urls import path
from .views import (
    RecognitionCreateView,
    EndorsementCreateView,
    RedemptionCreateView,
    LeaderboardView,
)

urlpatterns = [
    path('recognitions/', RecognitionCreateView.as_view(), name='create-recognition'),
    path('endorsements/', EndorsementCreateView.as_view(), name='create-endorsement'),
    path('redemptions/', RedemptionCreateView.as_view(), name='create-redemption'),
    path('leaderboard/', LeaderboardView.as_view(), name='leaderboard'),
]
