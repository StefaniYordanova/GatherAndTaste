from django.db.models import Avg
from rest_framework import status
from rest_framework.generics import GenericAPIView, get_object_or_404
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from celery.result import AsyncResult
from accounts.models import CustomUser
from recipes.choices import Visibility
from recipes.models import Recipe
from reviews.models import Review
from recipes_collections.models import Collection
from .serializers import UserStatisticsSerializer
from .tasks import calculate_user_statistics


class OverallStatisticsAPIView(APIView):
    permission_classes = [AllowAny]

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
                avg_rating=Avg('reviews__rating'),
            )['avg_rating'] or 0,
        }

        return Response(
            {'overall_statistics': overall_statistics},
            status=status.HTTP_200_OK,
        )


class UserStatisticsAPIView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserStatisticsSerializer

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
                {
                    'detail': 'You cannot see your own statistics on this page.'
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        task = calculate_user_statistics.delay(user.pk)

        return Response(
            {
                'task_id': task.id,
                'status': 'PENDING',
                'detail': 'Statistics calculation has been started',
            },
            status=status.HTTP_202_ACCEPTED,
        )


class UserStatisticsTaskStatusAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request: Request, task_id: str) -> Response:
        task_result = AsyncResult(task_id)

        if task_result.state == 'SUCCESS':
            return Response(
                {
                    'task_id': task_id,
                    'status': task_result.state,
                    'user_statistics': task_result.result,
                },
                status=status.HTTP_200_OK,
            )

        elif task_result.state == 'FAILURE':
            return Response(
                {
                    'task_id': task_id,
                    'status': task_result.state,
                    'detail': 'The statistics calculation failed',
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            {
                'task_id': task_id,
                'status': task_result.state,
                'detail': 'Statistics are still being calculated.',
            },
            status=status.HTTP_200_OK,
        )


class PersonalStatisticsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request: Request) -> Response:
        user = request.user

        user_statistics = {
            'created_recipes': user.recipes.count(),
            'made_reviews': user.reviews.count(),
            'total_collections': user.collections.count(),
            'average_rating_user_recipes': user.recipes.aggregate(
                avg_rating=Avg('reviews__rating'),
            )['avg_rating'] or 0,
        }

        return Response(
            {'user_statistics': user_statistics},
            status=status.HTTP_200_OK,
        )