from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LogoutView, LoginView
from django.db.models import Count, Q
from django.http import HttpRequest, HttpResponse, Http404
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from .forms import CustomUserCreationForm, ProfileEditForm, UserPersonalInfoEditForm, UserDeleteForm, SetUnusablePasswordForm, SearchForm
from .models import Profile
from recipes.models import Recipe
from recipes.choices import Visibility
from follows.models import Follow
from django.contrib import messages
from django.shortcuts import redirect, render

UserModel = get_user_model()


class RegisterView(UserPassesTestMixin, CreateView):
    form_class = CustomUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:detail')

    def test_func(self) -> bool:
        return not self.request.user.is_authenticated

    # After the user registers, he will be automatically logged in to his newly created account
    def form_valid(self, form):
        result = super().form_valid(form)
        login(
            self.request,
            self.object,
            backend='accounts.backends.PhoneNumberBackend',
        )

        return result


class CustomLoginView(UserPassesTestMixin, LoginView):
    template_name = 'accounts/login.html'

    def test_func(self) -> bool:
        return not self.request.user.is_authenticated


class CustomLogoutView(LoginRequiredMixin, LogoutView):
    template_name = 'accounts/logout.html'
    http_method_names = ["get", "post", "options"]
    next_page = reverse_lazy("common:home")


class ProfileDetailView(LoginRequiredMixin, DetailView):
    model = UserModel
    template_name = 'accounts/profile-detail-page.html'

    def get_object(self, queryset = None):
        return UserModel.objects.select_related(
            'profile'
        ).get(pk=self.request.user.pk)


class PublicUserProfileDetailView(UserPassesTestMixin, DetailView):
    model = UserModel
    template_name = 'accounts/public-profile-detail-page.html'
    context_object_name = "profile_user"

    def test_func(self):
        return self.get_object() != self.request.user

    def get_queryset(self):
        return UserModel.objects.select_related("profile")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["public_recipes"] = (
            Recipe.objects.filter(
                author=self.object,
                visibility=Visibility.PUBLIC,
            )
            .select_related("author")
            .order_by("-created_at", "id")
        )

        target_user = self.object
        user = self.request.user

        context['is_following'] = (
            user.is_authenticated and target_user
            and target_user != user and
            Follow.objects.filter(
                follower=user,
                following=target_user,
            ).exists()
        )

        return context


class UserPersonalInfoDetailView(LoginRequiredMixin, DetailView):
    model = UserModel
    template_name = 'accounts/personal-info-detail-page.html'

    def get_object(self, queryset = None):
        return self.request.user


class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = Profile
    template_name = 'accounts/profile-edit-page.html'
    form_class = ProfileEditForm
    success_url = reverse_lazy('accounts:detail')

    def get_object(self, queryset = None):
        return Profile.objects.get(user=self.request.user)


class UserPersonalInfoEditView(LoginRequiredMixin, UpdateView):
    model = UserModel
    template_name = 'accounts/personal-info-edit-page.html'
    form_class = UserPersonalInfoEditForm
    success_url = reverse_lazy('accounts:personal-info')

    def get_object(self, queryset = None):
        return self.request.user


class UserDeleteView(LoginRequiredMixin, DeleteView):
    model = UserModel
    template_name = 'accounts/user-delete-page.html'
    form_class = UserDeleteForm
    success_url = reverse_lazy('common:home')

    def get_object(self, queryset = None):
        return self.request.user

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance'] = self.get_object()
        return kwargs

    def get_initial(self) -> dict:
        return self.object.__dict__

    def form_invalid(self, form):
        return super().form_valid(form)


@login_required
@permission_required('accounts.can_set_unusable_password', raise_exception=True)
def set_unusable_password_view(request: HttpRequest) -> HttpResponse:
    form = SetUnusablePasswordForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.cleaned_data['user']

        if user == request.user:
            raise Http404("You cannot ban yourself")

        user.set_unusable_password()
        user.save(update_fields=['password'])
        messages.success(request, f"Successfully banned {user.username}")
        return redirect('accounts:public-detail', pk=user.pk)

    context = {
        "form": form
    }

    return render(request, 'accounts/set-unusable-password-page.html', context)


@login_required
def list_users_view(request: HttpRequest):
    users = UserModel.objects.exclude(
        pk=request.user.pk,
    ).select_related('profile').annotate(
        public_recipes_count=Count(
            'recipes',
            filter=Q(recipes__visibility=Visibility.PUBLIC),
            distinct=True,
        )
    ).order_by('-public_recipes_count', 'username')

    search_form = SearchForm(request.GET or None)

    if request.GET and search_form.is_valid():
        users = users.filter(
            username__icontains=search_form.cleaned_data.get('query').strip(),
        )

    users = users[:10]
    context = {
        "form": search_form,
        "users": users,
    }

    return render(request, 'accounts/list-and-search-other-users-page.html',context)
