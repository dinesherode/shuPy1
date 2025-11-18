from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter


from watchlist_app.api.views import ReviewCreate,ReviewList,ReviewDetail,StreamPlatformAV,StreamPlatformDetailAV, WatchListAV,WatchDetailAV

router = DefaultRouter()
# router.register('stream', StreamPlatformVS, basename='streamplatform')

urlpatterns = [
    
    path('stream/',StreamPlatformAV.as_view(), name='stream-list'),
    path('stream/<int:pk>/', StreamPlatformDetailAV.as_view(), name="stream-detail"),  
    path('list/', WatchListAV.as_view(), name='movie-list'),
    path('<int:pk>/' ,WatchDetailAV.as_view(), name='movie-detail'),
    
    path('<int:pk>/rs/' , ReviewList.as_view(), name="review-list"),
    path('<int:pk>/rc/' , ReviewCreate.as_view(), name="review-create"),
    
    path('review/<int:pk>/', ReviewDetail.as_view(),name ='review-detail') 
    
    
    # path('',include(router.urls)),
]

#  path('review/', ReviewList.as_view(),name ='review-list'),

# path('list/', movie_list, name='movie-list'),
# path('<int:pk>/' , movie_details , name='movie-detail'),
# reviews
# review-create