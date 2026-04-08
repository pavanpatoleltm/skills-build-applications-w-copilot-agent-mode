from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from djongo import models

from octofit_tracker import models as octo_models

from django.db import connection

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        User = get_user_model()
        Team = octo_models.Team
        Activity = octo_models.Activity
        Workout = octo_models.Workout
        Leaderboard = octo_models.Leaderboard

        # Clear all collections
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Create Teams
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')

        # Create Users
        tony = User.objects.create_user(username='ironman', email='ironman@marvel.com', password='pass', team=marvel)
        steve = User.objects.create_user(username='captainamerica', email='cap@marvel.com', password='pass', team=marvel)
        bruce = User.objects.create_user(username='hulk', email='hulk@marvel.com', password='pass', team=marvel)
        clark = User.objects.create_user(username='superman', email='superman@dc.com', password='pass', team=dc)
        bruce_dc = User.objects.create_user(username='batman', email='batman@dc.com', password='pass', team=dc)

        # Create Activities
        Activity.objects.create(user=tony, type='run', duration=30, distance=5)
        Activity.objects.create(user=steve, type='cycle', duration=60, distance=20)
        Activity.objects.create(user=clark, type='swim', duration=45, distance=2)

        # Create Workouts
        Workout.objects.create(name='Morning Cardio', description='Run and cycle combo', difficulty='Medium')
        Workout.objects.create(name='Strength Training', description='Weights and resistance', difficulty='Hard')

        # Create Leaderboard
        Leaderboard.objects.create(user=tony, points=100)
        Leaderboard.objects.create(user=clark, points=90)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))

# Models for reference (should be in octofit_tracker/models.py):
# class Team(models.Model):
#     name = models.CharField(max_length=100, unique=True)
#
# class Activity(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     type = models.CharField(max_length=50)
#     duration = models.IntegerField()
#     distance = models.FloatField()
#
# class Workout(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField()
#     difficulty = models.CharField(max_length=50)
#
# class Leaderboard(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     points = models.IntegerField()
