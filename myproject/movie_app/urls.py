from django.urls import path, include
from  rest_framework import routers
from .views import (UserProfileViewSet, CountryListAPIView, CountryDetailAPIView, DirectorListAPIView, DirectorDetailAPIView,
                    ActorListAPIView, ActorDetailAPIView, GenreListAPIView, MovieListAPIView, MovieDetailAPIView,
                    MovieLanguagesViewSet, MomentsViewSet, RatingViewSet,
                    FavouriteViewSet, FavouriteMovieViewSet, HistoryViewSet, GenreDetailAPIView, RegisterView, CustomLoginView, LogoutView)


router = routers.DefaultRouter()
router.register(f'users', UserProfileViewSet, basename='users')
router.register(f'movie_lan',MovieLanguagesViewSet, basename='movie_lan')
router.register(f'moments', MomentsViewSet, basename='movie_moments')
router.register(f'rating', RatingViewSet, basename='rating')
router.register(f'favourite', FavouriteViewSet, basename='fav')
router.register(f'favourite_item', FavouriteMovieViewSet, basename='fav_item')
router.register(f'history', HistoryViewSet, basename='history')


urlpatterns = [
    path('', include(router.urls)),
    path('country/', CountryListAPIView.as_view(), name='county_list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country_detail'),
    path('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre_detail'),
    path('actors/', ActorListAPIView.as_view(), name='actors'),
    path('actors/<int:pk>/', ActorDetailAPIView.as_view(), name='actor_detail'),
    path('directors/', DirectorListAPIView.as_view(), name='director_list'),
    path('directors/<int:pk>/', DirectorDetailAPIView.as_view(), name='director_detail'),
    path('movie/', MovieListAPIView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]