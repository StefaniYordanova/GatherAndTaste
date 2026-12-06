from rest_framework.generics import get_object_or_404
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from recipes.choices import Visibility
from django.db.models import Avg
from rest_framework import status
from accounts.models import CustomUser
from recipes.models import Recipe
from reviews.models import Review
from recipes_collections.models import Collection
from .serializers import UserStatisticsSerializer
from rest_framework.generics import GenericAPIView


class OverallStatisticsAPIView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserStatisticsSerializer

    def get(self, request: Request) -> Response:
        recipes = Recipe.objects.filter(
            visibility=Visibility.PUBLIC,
        )

        overall_statistics = {
            'total_users': CustomUser.objects.count(),
            'total_public_recipes': recipes.count(),
            'total_reviews': Review.objects.count(),
            'total_collections': Collection.objects.count(),
            'average_rating': recipes.aggregate(
                avg_rating=Avg('reviews__rating')
            )['avg_rating'] or 0,
        }

        return Response({'overall_statistics': overall_statistics}, status=status.HTTP_200_OK)

    def post(self, request: Request) -> Response:
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data['username'].strip()
        user = get_object_or_404(
            CustomUser,
            username=username,
        )

        if request.user.is_authenticated and user == request.user:
            return Response(
                {'detail': 'You cannot see your own statistics on this page.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user_statistics = {
            'username': username,
            'created_recipes': user.recipes.filter(
                visibility=Visibility.PUBLIC,
            ).count(),
            'made_reviews': user.reviews.count(),
            'average_rating_user_recipes': user.recipes.aggregate(
                avg_rating=Avg('reviews__rating'),
            )['avg_rating'] or 0,
        }

        return Response({'user_statistics': user_statistics}, status=status.HTTP_200_OK)


class PersonalStatisticsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request: Request) -> Response:
        user = self.request.user

        user_statistics = {
            'created_recipes': user.recipes.count(),
            'made_reviews': user.reviews.count(),
            'total_collections': user.collections.count(),
            'average_rating_user_recipes': user.recipes.aggregate(
                avg_rating=Avg('reviews__rating'),
            )['avg_rating'] or 0,
        }

        return Response({'user_statistics': user_statistics}, status=status.HTTP_200_OK)
