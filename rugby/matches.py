from datetime import datetime

from rugbypy.match import fetch_all_matches, fetch_match_details

RUGBY_KEYWORDS = (
    "rugby",
    "rugby union",
    "rugby league",
    "six nations",
    "premiership rugby",
    "premiership",
    "champions cup",
    "challenge cup",
    "world cup",
    "super rugby",
    "rugby world cup",
    "rugby championship",
    "rugby sevens",
    "rugby test match",
    "rugby internationals",
    "rugby results",
    "match results",
    "rugby fixtures",
    "rugby scores",
)  # TODO: remove hardocinng here


def is_rugby_question(text):
    text = text.lower()
    return any(
        keyword in text for keyword in RUGBY_KEYWORDS
    )  # basic impl, want to use NLP.


def clean_value(value):
    if value is None:
        return None
    value = str(value).strip()

    return None if value.lower() in ("nan", "none", "nat", "") else value


def fetch_latest_rugby_matches(limit=3):
    print("\nFinding latest matches")
    matches = fetch_all_matches()

    if matches is None or matches.empty:
        raise RuntimeError("No rugby matches were returned.")

    matches = matches.sort_values(by="date", ascending=False)

    results = []

    for _, match in matches.head(30).iterrows():
        match_id = clean_value(match.get("match_id"))

        if not match_id:
            continue

        try:
            details = fetch_match_details(match_id=match_id)

            if details is None or details.empty:
                continue

            details = details.iloc[0].to_dict()
            completed = clean_value(details.get("completed"))

            if completed is None:
                continue

            if completed.lower() not in ("true", "1", "yes"):
                continue

            home_team = clean_value(details.get("home_team"))
            away_team = clean_value(details.get("away_team"))
            home_score = clean_value(details.get("home_score"))
            away_score = clean_value(details.get("away_score"))
            date = clean_value(details.get("date"))
            competition = clean_value(details.get("competition"))
            venue = clean_value(details.get("venue"))

            if not all((home_team, away_team, home_score, away_score, date)):
                continue

            try:
                formatted_date = datetime.strptime(date, "%Y%m%d").strftime("%d %B %Y")

            except ValueError:
                formatted_date = date

            result = (
                f"{home_team} {home_score} - "
                f"{away_score} {away_team}\n"
                f"Date: {formatted_date}"
            )

            if competition:
                result += f"\nCompetition: {competition}"

            if venue:
                result += f"\nVenue: {venue}"

            results.append(result)

            print(f"Found match {len(results)}: {home_team} vs {away_team}")

            if len(results) >= limit:
                break

        except Exception as error:
            print(f"Couldnt retrieve match {match_id}: {error}")

    if not results:
        raise RuntimeError("No complete matches")

    return results
