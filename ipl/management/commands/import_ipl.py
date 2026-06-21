import csv

from django.core.management.base import BaseCommand
from django.db import transaction

from ipl.models import Match, Delivery


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        with transaction.atomic():

            Match.objects.all().delete()
            Delivery.objects.all().delete()

            # matches.csv
            with open('matches.csv', encoding='utf-8') as file:

                reader = csv.DictReader(file)

                for row in reader:

                    Match.objects.create(
                        id=row['id'],
                        season=row['season'],
                        city=row['city'],
                        date=row['date'],
                        team1=row['team1'],
                        team2=row['team2'],
                        toss_winner=row['toss_winner'],
                        toss_decision=row['toss_decision'],
                        result=row['result'],
                        winner=row['winner'],
                        player_of_match=row['player_of_match'],
                        venue=row['venue']
                    )

            # deliveries.csv
            with open('deliveries.csv', encoding='utf-8') as file:

                reader = csv.DictReader(file)

                deliveries = []

                for row in reader:

                    deliveries.append(
                        Delivery(
                            match_id=row['match_id'],
                            inning=row['inning'],
                            batting_team=row['batting_team'],
                            bowling_team=row['bowling_team'],
                            over=row['over'],
                            ball=row['ball'],
                            batsman=row['batsman'],
                            non_striker=row['non_striker'],
                            bowler=row['bowler'],
                            batsman_runs=row['batsman_runs'],
                            extra_runs=row['extra_runs'],
                            total_runs=row['total_runs']
                        )
                    )

                Delivery.objects.bulk_create(
                    deliveries,
                    batch_size=5000
                )

        self.stdout.write("Data Imported")