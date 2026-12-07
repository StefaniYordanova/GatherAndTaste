# Gather & Taste

**Discover recipes. Share your creations.**

Gather&Taste is a Django web application designed for people who enjoy discovering, creating, and sharing recipes. It provides an organized space where users can manage their own recipes, explore culinary ideas shared by others, and connect with people who share their passion for cooking.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Running Tests](#running-tests)
- [Usage](#usage)
- [Author](#author)

## Overview

**Gather & Taste brings recipes, community feedback, and social discovery under one roof.**

The idea behind the project is to combine recipe management with social functionality, allowing users not only to organize their own culinary creations but also to interact with other members of the community.

Each user can create and manage recipes, organize ingredients and preparation instructions, save favourite dishes, and leave reviews.

The application also provides social features that make discovering new recipes more interactive, while allowing users to maintain control over the visibility of their own content.

## Features

### Custom Accounts & Profiles
- Custom `CustomUser` authentication with unique email, username, and phone number fields plus custom validators (`PermittedCharacters` and `PhoneNumberValidator`).
- Automatic `Profile` creation via Django signals when a new user registers.
- View and edit your profile (`first_name`, `last_name`, `bio`, `profile_picture`), inspect personal account info, or delete your account.
- Browse public user profiles to see their public recipes and follow status.

### Recipes & Visibility Controls
- Create, browse, and manage recipes with visibility options (such as public and private recipes).
- Surface public recipes cleanly on public user profiles ordered by recency.

### Reviews & Social Following
- Share reviews and feedback around recipes and culinary creations.
- Follow and unfollow other users using an asymmetric `Follow` through-model (`following` and `followers` relationships).

## How It Works

Gather & Taste follows a natural, community-driven workflow:

**1. Create your account and profile**

Register with your details and automatically get a linked profile ready to customize with your bio, name, and avatar.

**2. Explore and share recipes**

Publish recipes, control visibility, and browse public creations from across the community.

**3. Follow cooks you love**

Follow other users to keep track of their public recipes and profile activity without cluttering your own profile.

**4. Leave reviews and engage**

Share thoughts and reviews on dishes and interact with other members of the community.

**5. Manage accounts and permissions safely**

Use custom permissions and form validation to protect sensitive actions—such as preventing self-bans or banning superuser accounts.

## Tech Stack

Gather & Taste is built using the following technologies:

- **Python** — application logic, custom validators, forms, and backend development.
- **Django** — web framework.
- **HTML5** — page structure and Django templates.
- **CSS3** — styling and visual layout.
- **SQLite** — local development and test database.
- **Git and GitHub** — version control and source code management.

## Project Structure

Gather & Taste is structured into modular Django apps, project configuration, and a dedicated test layout.

- **`accounts/`** — Custom `CustomUser` model and manager, `Profile` model and creation signal, custom validators/backends, account/profile views, and `SetUnusablePasswordForm` / moderation view.
- **`common/`** — Home page and shared application views/utilities.
- **`follows/`** — `Follow` model and social following relationships (`following` / `followers`).
- **`GatherAndTaste/`** — Main Django project package (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`).
- **`recipes/`** — Recipe models, visibility choices, and recipe-related functionality.
- **`reviews/`** — Review models, forms, and views for rating and commenting on recipes.
- **`tests/`** — Test suite organized by app and layer (validators, models, signals, forms, and views).
- **`media/`** — User-uploaded media files (such as profile images).
- **`static/`** — Static assets, including stylesheets and images.
- **`templates/`** — HTML templates for accounts, profiles, recipes, reviews, and common pages.

### Root Files

- **`manage.py`** — Django's command-line utility for running migrations, servers, and tests.
- **`requirements.txt`** — Lists Python dependencies required to run and test the project.
- **`.env.example`** — Template showing environment variables required for local setup.
- **`.gitignore`** — Specifies files and directories ignored by Git.
- **`db.sqlite3`** — SQLite database used for local development.

## Installation

Follow these steps to set up Gather & Taste locally.

### Prerequisites

Make sure you have the following installed:

- Python 3
- Git
- `pip` (Python package installer)

### 1. Clone the repository

```bash
git clone [https://github.com/StefaniYordanova/GatherAndTaste.git](https://github.com/StefaniYordanova/GatherAndTaste.git)
