from .models import *
from  rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', 'status')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields =['id', 'country_name']



class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'genre_name']


class MovieListSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%Y')
    country = CountryListSerializer(many=True)
    genre = GenreSerializer(many=True)

    class Meta:
        model = Movie
        fields = ['id', 'movie_image', 'movie_name', 'year',
                  'country', 'genre', 'status_movie']
class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'director_name']



class DirectorDetailSerializer(serializers.ModelSerializer):
    director_movie = MovieListSerializer(many=True)
    class Meta:
        model = Director
        fields = ['director_image', 'director_name', 'bio', 'director_movie']

class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'actor_name']


class MovieLanguagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = '__all__'


class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'

class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = '__all__'

class MovieDetailSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%d-%m-%Y')
    country = CountryListSerializer(many=True)
    genre = GenreSerializer(many=True)
    director = DirectorListSerializer(many=True)
    actor =ActorListSerializer(many=True)
    language = MovieLanguagesSerializer(many=True, read_only=True)
    rating = RatingSerializer(many=True, read_only=True)
    moments = MomentsSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['movie_image', 'movie_name', 'year', 'director', 'actor',
                  'country', 'genre', 'types', 'movie_time', 'movie_trailer', 'description',
                  'status_movie', 'language', 'moments', 'rating', 'get_avg_rating', 'get_count_people']


    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()




class ActorDetailSerializer(serializers.ModelSerializer):
    actor_movie = MovieListSerializer(many=True)
    class Meta:
        model = Actor
        fields = ['actor_name', 'bio', 'actor_movie']

class CountryDetailSerializer(serializers.ModelSerializer):
    country_movie = MovieListSerializer(many=True)
    class Meta:
        model = Country
        fields = ['country_name', 'country_movie']

class GenreDetailSerializer(serializers.ModelSerializer):
    genre_movie = MovieListSerializer(many=True)
    class Meta:
        model = Genre
        fields = ['genre_name', 'genre_movie']


class FavouriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favourite
        fields = '__all__'

class FavouriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavouriteMovie
        fields = '__all__'

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'

