from django.db import models

# Create your models here.

class Match(models.Model):
    id = models.IntegerField(primary_key=True)

    season = models.IntegerField()

    city = models.CharField(max_length=100, null=True)

    date = models.DateField()

    team1 = models.CharField(max_length=100)

    team2 = models.CharField(max_length=100)

    toss_winner = models.CharField(max_length=100)

    toss_decision = models.CharField(max_length=50)

    result = models.CharField(max_length=50)

    winner = models.CharField(max_length=100, null=True)

    player_of_match = models.CharField(max_length=100, null=True)

    venue = models.CharField(max_length=255)

    class Meta:
        db_table = "matches"


class Delivery(models.Model):
    match = models.ForeignKey(
        Match,
        on_delete=models.CASCADE,
        related_name='deliveries'
    )

    inning = models.IntegerField()

    batting_team = models.CharField(max_length=100)

    bowling_team = models.CharField(max_length=100)

    over = models.IntegerField()

    ball = models.IntegerField()

    batsman = models.CharField(max_length=100)

    non_striker = models.CharField(max_length=100)

    bowler = models.CharField(max_length=100)

    batsman_runs = models.IntegerField()

    extra_runs = models.IntegerField()

    total_runs = models.IntegerField()

    class Meta:
        db_table = "deliveries"