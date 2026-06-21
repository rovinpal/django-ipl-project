from django.shortcuts import render

from django.http import JsonResponse

from django.db.models import Count
from django.db.models import Sum

from .models import Match, Delivery

from django.db.models import F
from django.db.models import FloatField
from django.db.models import ExpressionWrapper

# Create your views here.
def matches_per_year(request):

    data = Match.objects.values(
        'season'
    ).annotate(
        matches=Count('id')
    ).order_by('season')

    return JsonResponse(
        list(data),
        safe=False
    )


def matches_won_per_team(request):

    data = Match.objects.values(
        'season',
        'winner'
    ).annotate(
        wins=Count('id')
    ).order_by('season')

    return JsonResponse(list(data), safe=False)


def extra_runs_2016(request):

    data = Delivery.objects.filter(
        match__season=2016
    ).values(
        'bowling_team'
    ).annotate(
        extra_runs=Sum('extra_runs')
    )

    return JsonResponse(list(data), safe=False)


def economical_bowlers_2015(request):

    data = Delivery.objects.filter(
        match__season=2015
    ).values(
        'bowler'
    ).annotate(
        runs=Sum('total_runs'),
        balls=Count('id')
    )

    result = []

    for item in data:

        overs = item['balls'] / 6

        if overs > 0:

            economy = item['runs'] / overs

            result.append({
                'bowler': item['bowler'],
                'economy': round(economy, 2)
            })

    result.sort(
        key=lambda x: x['economy']
    )

    return JsonResponse(
        result[:10],
        safe=False
    )

def matches_per_year_chart(request):
    return render(request, 'ipl/matches_per_year.html')


def matches_won_per_team_chart(request):
    return render(request, 'ipl/matches_won_per_team.html')


def extra_runs_2016_chart(request):
    return render(request, 'ipl/extra_runs_2016.html')


def economical_bowlers_2015_chart(request):
    return render(request, 'ipl/economical_bowlers_2015.html')