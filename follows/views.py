from django.views import View
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from .models import Follow
from django.views.generic import ListView

UserModel = get_user_model()


class FollowHandlerView(LoginRequiredMixin, View):
    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        target_user = get_object_or_404(UserModel, pk=pk)

        if self.request.user == target_user:
            raise PermissionDenied('You cannotb follow yourself')

        follow, created = Follow.objects.get_or_create(
            follower=self.request.user,
            following=target_user,
        )

        if created:
            messages.success(
                request, f"You started following {target_user.username}"
            )
        else:
            follow.delete()
            messages.info(
                request, f"You unfollowed {target_user.username}"
            )

        return redirect('accounts:public-detail', pk=target_user.pk)


class BaseFollowListView(LoginRequiredMixin, ListView):
    model = Follow
    context_object_name = 'follows'

    def dispatch(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        if pk is not None:
            self.target_user = get_object_or_404(UserModel, pk=pk)
        else:
            self.target_user = request.user

        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile_user'] = self.target_user
        context['is_own_list'] = self.target_user == self.request.user
        return context


class FollowingListView(BaseFollowListView):
    template_name = 'follows/following-list-page.html'

    def get_queryset(self):
        return Follow.objects.filter(
            follower=self.target_user,
        ).select_related('following__profile').order_by('-created_at')


class FollowersListView(BaseFollowListView):
    template_name = 'follows/followers-list-page.html'

    def get_queryset(self):
        return Follow.objects.filter(
            following=self.target_user,
        ).select_related('follower__profile').order_by('-created_at')
