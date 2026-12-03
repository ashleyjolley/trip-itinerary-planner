

import os
import threading
import time

import streamlit as st
import requests
from datetime import timedelta

# -----------------------------
# App setup
# -----------------------------

st.set_page_config(
    page_title="Wanderly | Trip Itinerary Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="auto",
)

st.markdown(
    """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
    :root {
        --navy: #102b3d;
        --navy-deep: #071d2b;
        --teal: #44c7b5;
        --teal-dark: #148f87;
        --white: #f7fbfc;
        --muted: #d3e2e8;
        --glass: rgba(12, 39, 55, 0.66);
        --glass-light: rgba(255, 255, 255, 0.09);
        --line: rgba(255, 255, 255, 0.19);
    }
    html, body, [class*="css"] {
        font-family: "DM Sans", sans-serif;
    }
    [data-testid="stAppViewContainer"] {
        background:
            linear-gradient(115deg, rgba(5, 23, 36, 0.84) 0%, rgba(7, 37, 51, 0.62) 52%, rgba(8, 39, 51, 0.42) 100%),
            url("https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=2400&q=85")
            center / cover fixed;
        color: var(--white);
    }
    [data-testid="stMain"] {
        background: transparent !important;
    }
    .block-container {
        max-width: 1320px;
        padding: 2.25rem 2.5rem 5rem;
    }
    header[data-testid="stHeader"] {
        background: rgba(6, 24, 37, 0.1);
    }
    #MainMenu, footer, .stDeployButton, [data-testid="stAppDeployButton"],
    [data-testid="stDecoration"] {
        display: none !important;
    }
    button[title="Main menu"],
    button[aria-label="Main menu"] {
        display: none !important;
    }
    h1, h2, h3, h4, p, label, li {
        color: var(--white);
    }
    h1, h2, h3 {
        letter-spacing: -0.035em;
    }
    h2, h3 {
        font-family: "DM Sans", sans-serif;
    }
    .st-key-trip-input-panel,
    .st-key-trip-summary-panel,
    [class*="st-key-itinerary-day-"] {
        background: var(--glass) !important;
        border: 1px solid var(--line) !important;
        border-radius: 24px !important;
        box-shadow: 0 18px 50px rgba(2, 15, 24, 0.22);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        padding: 1.25rem 1.4rem;
    }
    [class*="st-key-activity-card-"],
    [class*="st-key-restaurant-card-"] {
        background: var(--glass-light) !important;
        border-radius: 19px !important;
        border: 1px solid rgba(255, 255, 255, 0.13) !important;
        box-shadow: none;
        margin: 0.8rem 0;
        padding: 1rem;
    }
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    .stCheckbox label p {
        color: var(--white) !important;
        font-weight: 600;
    }
    [data-baseweb="tag"] {
        background: rgba(36, 166, 157, 0.72) !important;
        border: 1px solid rgba(117, 224, 209, 0.42) !important;
        border-radius: 999px !important;
    }
    [data-testid="stMultiSelectTagsContainer"] > span > span {
        background: rgba(36, 166, 157, 0.82) !important;
        border: 1px solid rgba(117, 224, 209, 0.42) !important;
        border-radius: 999px !important;
    }
    [data-testid="stMultiSelectTagsContainer"] span {
        color: #f7fbfc !important;
    }
    [data-testid="stMultiSelectTagsContainer"] svg {
        fill: #f7fbfc !important;
    }
    input[type="checkbox"], input[type="radio"] {
        accent-color: var(--teal-dark) !important;
    }
    [data-baseweb="menu"] [aria-selected="true"],
    [data-baseweb="menu"] [role="option"]:hover,
    [data-testid="stDateInput"] [aria-selected="true"] {
        background: rgba(36, 166, 157, 0.22) !important;
        color: #0c5960 !important;
    }
    div[data-baseweb="input"] > div,
    div[data-baseweb="textarea"] > div,
    div[data-baseweb="select"] > div,
    [data-testid="stDateInput"] input,
    [data-testid="stNumberInput"] input {
        background: rgba(248, 252, 253, 0.96) !important;
        color: #18384b !important;
        border: 1px solid rgba(255, 255, 255, 0.38) !important;
        border-radius: 13px !important;
    }
    div[data-baseweb="select"] *,
    div[data-baseweb="input"] input,
    [data-testid="stDateInput"] input,
    [data-testid="stNumberInput"] input {
        color: #18384b !important;
    }
    div[data-baseweb="select"] svg {
        fill: #18384b !important;
    }
    input:focus, textarea:focus, [data-baseweb="select"]:focus-within {
        border-color: var(--teal) !important;
        box-shadow: 0 0 0 2px rgba(68, 199, 181, 0.2) !important;
    }
    div.stButton > button,
    button[kind="primary"] {
        min-height: 3rem;
        border: 0 !important;
        border-radius: 14px !important;
        background: linear-gradient(135deg, #40c8b7, #178f8b) !important;
        color: #062b35 !important;
        font-weight: 700 !important;
        box-shadow: 0 10px 24px rgba(20, 143, 135, 0.27);
        transition: transform 160ms ease, box-shadow 160ms ease;
    }
    div.stButton > button:hover,
    button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 14px 28px rgba(20, 143, 135, 0.38);
        color: #062b35 !important;
    }
    [data-testid="stAlert"] {
        background: rgba(9, 36, 51, 0.82);
        border: 1px solid var(--line);
        border-radius: 16px;
        color: var(--white);
    }
    [data-testid="stMetricValue"] {
        color: var(--teal) !important;
        font-weight: 700;
    }
    [data-testid="stMetricLabel"] p {
        color: var(--muted) !important;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(5, 24, 37, 0.97), rgba(9, 41, 54, 0.94)) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.12);
    }
    [data-testid="stSidebar"] > div:first-child {
        background: transparent;
    }
    [data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.16);
    }
    [data-testid="stSidebar"] a {
        color: #65ddd0 !important;
    }
    [data-testid="stExpander"] {
        border: 1px solid rgba(255, 255, 255, 0.16);
        border-radius: 14px;
        background: rgba(255, 255, 255, 0.04);
    }
    [data-testid="stExpander"] summary p {
        color: #e9f4f6 !important;
        font-weight: 600;
    }
    .hero {
        max-width: 850px;
        padding: 3rem 0 2.6rem;
    }
    .hero-kicker, .section-kicker {
        color: #72dfd2;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.19em;
        text-transform: uppercase;
    }
    .hero h1 {
        margin: 0.6rem 0 0.9rem;
        font-family: "Playfair Display", Georgia, serif;
        font-size: clamp(3rem, 7vw, 5.6rem);
        font-weight: 600;
        letter-spacing: -0.04em;
        line-height: 1.02;
        color: #fff;
        text-shadow: 0 3px 20px rgba(0, 0, 0, 0.22);
    }
    .hero h1 em {
        color: #75e0d1;
        font-style: normal;
    }
    .hero p {
        max-width: 620px;
        margin: 0;
        color: #e1edf0;
        font-size: 1.12rem;
        line-height: 1.7;
    }
    .sidebar-brand {
        margin: 0.4rem 0 1.75rem;
        color: #fff;
        font-family: "Playfair Display", Georgia, serif;
        font-size: 1.6rem;
        font-weight: 600;
    }
    .day-kicker {
        margin-bottom: 0.2rem;
        color: #74ded0;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.17em;
        text-transform: uppercase;
    }
    @media (max-width: 768px) {
        .block-container {
            padding: 1.25rem 1rem 3rem;
        }
        .hero {
            padding: 2rem 0 1.6rem;
        }
        .hero h1 {
            font-size: clamp(2.7rem, 13vw, 4.2rem);
        }
        .hero-kicker {
            font-size: 0.66rem;
            letter-spacing: 0.12em;
        }
        .st-key-trip-input-panel,
        .st-key-trip-summary-panel,
        [class*="st-key-itinerary-day-"],
        [class*="st-key-activity-card-"],
        [class*="st-key-restaurant-card-"] {
            padding: 0.9rem;
            border-radius: 18px !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
        <div class="hero-kicker">A little more exploring, a lot less planning</div>
        <h1>Find your next unforgettable experience<br><em>tailored to your preferences.</em></h1>
        <p>Thoughtful day-by-day ideas, local places, and memorable meals —
        all shaped around the way you want to travel.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

# API endpoints
WIKIDATA_URL = "https://www.wikidata.org/w/api.php"
WIKIPEDIA_URL = "https://en.wikipedia.org/w/api.php"
FOURSQUARE_SEARCH_URL = "https://api.foursquare.com/v3/places/search"
NOMINATIM_SEARCH_URL = "https://nominatim.openstreetmap.org/search"

ACTIVITY_SEARCH_TERMS = {
    "Sightseeing": "monument",
    "Museums": "museum",
    "Historical Sites": "castle",
    "Outdoor Activities": "park",
    "Shopping": "shopping mall",
}

ACTIVITY_SEARCH_VARIANTS = {
    "Historical Sites": (
        "castle",
        "monument",
        "memorial",
        "ruins",
    ),
    "Shopping": (
        "shopping mall",
        "shopping center",
        "shopping centre",
        "centre commercial",
        "department store",
        "grand magasin",
    ),
}

ACTIVITY_OSM_TYPES = {
    "Sightseeing": (
        ("historic", "memorial"),
        ("historic", "monument"),
        ("historic", "statue"),
        ("tourism", "attraction"),
        ("tourism", "viewpoint"),
        ("tourism", "artwork"),
    ),
    "Museums": (
        ("tourism", "museum"),
        ("tourism", "gallery"),
    ),
    "Historical Sites": (
        ("historic", "castle"),
        ("historic", "ruins"),
        ("historic", "archaeological_site"),
        ("historic", "monument"),
        ("historic", "memorial"),
        ("historic", "statue"),
        ("historic", "wayside_cross"),
        ("historic", "wayside_shrine"),
    ),
    "Outdoor Activities": (
        ("leisure", "park"),
        ("leisure", "garden"),
        ("leisure", "nature_reserve"),
        ("natural", "beach"),
    ),
    "Shopping": (
        ("shop", "mall"),
        ("shop", "department_store"),
    ),
}

STRICT_RESTAURANT_SEARCHES = (
    ("cafe", "Cafe", (("amenity", "cafe"),)),
    ("bakery", "Bakery", (("shop", "bakery"),)),
    (
        "bistro",
        "Bistro",
        (("amenity", "restaurant"), ("amenity", "cafe")),
    ),
    ("fast food", "Fast food", (("amenity", "fast_food"),)),
)

HEADERS = {
    "User-Agent": (
        "StudentTripItineraryPlanner/1.0 "
        "(educational Streamlit project)"
    )
}

# -----------------------------
# Find destination coordinates
# -----------------------------

@st.cache_data(ttl=86400)
def get_coordinates(destination):

    # Search Wikidata for the destination
    response = requests.get(
        WIKIDATA_URL,
        params={
            "action": "wbsearchentities",
            "search": destination,
            "language": "en",
            "format": "json",
            "limit": 5
        },
        headers=HEADERS,
        timeout=20
    )

    response.raise_for_status()

    results = response.json().get("search", [])

    if not results:
        return None

    # Check candidate entities for coordinates
    for result in results:
        entity_id = result["id"]

        entity_response = requests.get(
            WIKIDATA_URL,
            params={
                "action": "wbgetentities",
                "ids": entity_id,
                "props": "claims",
                "format": "json"
            },
            headers=HEADERS,
            timeout=20
        )

        entity_response.raise_for_status()

        entity = entity_response.json().get(
            "entities", {}
        ).get(entity_id, {})

        coordinates = entity.get(
            "claims", {}
        ).get("P625", [])

        if coordinates:
            value = coordinates[0]["mainsnak"][
                "datavalue"
            ]["value"]

            return value["latitude"], value["longitude"]

    return None


# -----------------------------
# Find nearby Wikipedia places
# -----------------------------

@st.cache_data(ttl=3600)
def get_nearby_places(lat, lon):

    response = requests.get(
        WIKIPEDIA_URL,
        params={
            "action": "query",
            "generator": "geosearch",
            "ggscoord": f"{lat}|{lon}",
            "ggsradius": 10000,
            "ggslimit": 100,
            "prop": "extracts|info",
            "exintro": 1,
            "explaintext": 1,
            "exsentences": 2,
            "inprop": "url",
            "format": "json"
        },
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    pages = response.json().get(
        "query", {}
    ).get("pages", {})

    places = []

    for page in pages.values():

        title = page.get("title", "")
        description = page.get("extract", "")
        url = page.get("fullurl", "")

        # Avoid articles without descriptions
        if not description:
            continue

        places.append({
            "name": title,
            "description": description,
            "url": url
        })

    return places


class NominatimRateLimiter:
    def __init__(self):
        self.lock = threading.Lock()
        self.last_request = 0.0

    def wait(self):
        with self.lock:
            delay = 1.1 - (time.monotonic() - self.last_request)
            if delay > 0:
                time.sleep(delay)
            self.last_request = time.monotonic()


@st.cache_resource
def get_nominatim_rate_limiter():
    return NominatimRateLimiter()


@st.cache_data(ttl=1800)
def get_nominatim_places(
    lat, lon, query, category, kind, expected_osm_types=()
):
    get_nominatim_rate_limiter().wait()
    response = requests.get(
        NOMINATIM_SEARCH_URL,
        params={
            "q": query,
            "format": "jsonv2",
            "limit": 30,
            "viewbox": f"{lon - 0.18},{lat + 0.18},{lon + 0.18},{lat - 0.18}",
            "bounded": 1,
            "addressdetails": 1,
            "extratags": 1,
        },
        headers=HEADERS,
        timeout=25,
    )
    response.raise_for_status()

    places = []
    for result in response.json():
        osm_class = result.get("category") or result.get("class", "")
        osm_type_value = result.get("type", "")
        if (
            expected_osm_types
            and (osm_class, osm_type_value) not in expected_osm_types
        ):
            continue

        name = result.get("name") or result.get(
            "display_name", ""
        ).split(",")[0]
        if not name:
            continue

        osm_type = result.get("osm_type", "").lower()
        osm_id = result.get("osm_id")
        extra_tags = result.get("extratags") or {}
        osm_url = None
        if osm_type in {"node", "way", "relation"} and osm_id:
            osm_url = f"https://www.openstreetmap.org/{osm_type}/{osm_id}"

        places.append({
            "name": name,
            "description": extra_tags.get("description", "") or "",
            "categories": [category],
            "activity_categories": [category] if kind == "activity" else [],
            "source": "OpenStreetMap",
            "address": result.get("display_name", ""),
            "osm_class": osm_class,
            "osm_type": osm_type_value,
            "rating": None,
            "price": None,
            "fee": extra_tags.get("fee"),
            "charge": extra_tags.get("charge"),
            "cuisine": extra_tags.get("cuisine"),
            "website": extra_tags.get("website"),
            "url": osm_url,
            "kind": kind,
            "restaurant_style": category if kind == "restaurant" else None,
        })

    return places


FREE_ACTIVITY_OSM_TYPES = {
    ("leisure", "park"),
    ("leisure", "garden"),
    ("leisure", "nature_reserve"),
    ("natural", "beach"),
    ("historic", "memorial"),
    ("historic", "monument"),
    ("historic", "statue"),
    ("historic", "ruins"),
    ("historic", "wayside_cross"),
    ("historic", "wayside_shrine"),
    ("historic", "wayside_cross"),
    ("historic", "wayside_shrine"),
    ("tourism", "viewpoint"),
    ("tourism", "artwork"),
    ("shop", "mall"),
}


def activity_cost_status(place):
    fee = str(place.get("fee") or "").strip().lower()
    charge = str(place.get("charge") or "").strip().lower()
    price = place.get("price")

    if fee in {"yes", "paid", "required"} or (
        charge and charge not in {"0", "0.0", "0.00", "free", "no"}
    ) or isinstance(price, (int, float)) and price > 0:
        return "Paid"
    if fee in {"no", "free"} or charge in {"0", "0.0", "0.00", "free", "no"}:
        return "Free"
    if (place.get("osm_class"), place.get("osm_type")) in FREE_ACTIVITY_OSM_TYPES:
        return "Likely free"
    categories = " ".join(place.get("categories", [])).lower()
    if any(
        word in categories
        for word in (
            "park",
            "garden",
            "memorial",
            "monument",
            "viewpoint",
            "mall",
            "shopping",
        )
    ):
        return "Likely free"
    return "Unknown"


def filter_activities_for_budget(places, budget):
    if budget == "Strict budget":
        return [
            place for place in places
            if activity_cost_status(place) in {"Free", "Likely free"}
        ]

    return sorted(
        places,
        key=lambda place: {
            "Paid": 0,
            "Unknown": 1,
            "Likely free": 2,
            "Free": 3,
        }[activity_cost_status(place)],
    )


def restaurant_style(place):
    if place.get("restaurant_style"):
        return place["restaurant_style"]

    categories = " ".join(place.get("categories", [])).lower()
    osm_type = (place.get("osm_class"), place.get("osm_type"))
    if osm_type == ("shop", "bakery") or "bakery" in categories:
        return "Bakery"
    if "bistro" in categories:
        return "Bistro"
    if osm_type == ("amenity", "fast_food") or "fast food" in categories:
        return "Fast food"
    if (
        osm_type == ("amenity", "cafe")
        or "cafe" in categories
        or "coffee shop" in categories
    ):
        return "Cafe"
    if osm_type == ("amenity", "restaurant") or "restaurant" in categories:
        return "Restaurant"
    return ""


def restaurant_cuisine(place):
    cuisine = place.get("cuisine")
    if isinstance(cuisine, str) and cuisine.strip():
        return cuisine.split(";")[0].strip().title()

    generic_categories = {
        "bakery",
        "bar",
        "bistro",
        "cafe",
        "coffee shop",
        "diner",
        "fast food",
        "food",
        "restaurant",
        "restaurants",
    }
    for category in place.get("categories", []):
        label = category.strip()
        lowered = label.lower()
        if lowered.endswith(" restaurant"):
            label = label[: -len(" restaurant")].strip()
        elif lowered.endswith(" cuisine"):
            label = label[: -len(" cuisine")].strip()
        if label and label.lower() not in generic_categories:
            return label.title()
    return ""


def diversify_restaurants(places, budget):
    groups = {}
    for place in places:
        if budget == "Strict budget":
            group = restaurant_style(place)
        else:
            group = restaurant_cuisine(place) or "Restaurant"
        groups.setdefault(group, []).append(place)

    if budget == "Strict budget":
        group_order = [
            style for style in ("Cafe", "Bakery", "Bistro", "Fast food")
            if style in groups
        ]
    else:
        group_order = [group for group in groups if group != "Restaurant"]
        if "Restaurant" in groups:
            group_order.append("Restaurant")

    diversified = []
    while any(groups[group] for group in group_order):
        for group in group_order:
            if groups[group]:
                diversified.append(groups[group].pop(0))
    return diversified


def filter_restaurants_for_budget(places, budget):
    if budget == "Strict budget":
        allowed_styles = {"Cafe", "Bakery", "Bistro", "Fast food"}
    else:
        allowed_styles = {"Restaurant"}

    matching = [
        place for place in places
        if restaurant_style(place) in allowed_styles
        and not (
            budget == "Strict budget"
            and isinstance(place.get("price"), (int, float))
            and place["price"] > 1
        )
    ]
    return diversify_restaurants(matching, budget)


def get_foursquare_places(
    lat,
    lon,
    query,
    api_key,
    kind="activity",
    activity_category=None,
):
    response = requests.get(
        FOURSQUARE_SEARCH_URL,
        params={
            "ll": f"{lat},{lon}",
            "radius": 10000,
            "query": query,
            "limit": 10,
            "fields": (
                "fsq_id,name,categories,location,distance,link,"
                "rating,price,website,description"
            ),
        },
        headers={
            "Accept": "application/json",
            "Authorization": api_key,
        },
        timeout=20,
    )
    response.raise_for_status()

    places = []
    for result in response.json().get("results", []):
        categories = [
            category.get("name", "")
            for category in result.get("categories", [])
        ]
        if query.casefold() in ACTIVITY_SEARCH_VARIANTS["Shopping"]:
            shopping_terms = (
                result.get("name", "") + " " + " ".join(categories)
            ).casefold()
            if not any(
                term in shopping_terms
                for term in (
                    "mall",
                    "shopping center",
                    "shopping centre",
                    "centre commercial",
                    "department store",
                    "grand magasin",
                )
            ):
                continue

        places.append({
            "fsq_id": result.get("fsq_id"),
            "name": result.get("name", "Place"),
            "description": result.get("description", ""),
            "source": "Foursquare",
            "categories": categories,
            "activity_categories": (
                [activity_category] if activity_category else []
            ),
            "address": result.get("location", {}).get(
                "formatted_address", ""
            ),
            "rating": result.get("rating"),
            "price": (
                result.get("price")
                if isinstance(result.get("price"), (int, float))
                else None
            ),
            "fee": None,
            "charge": None,
            "website": result.get("website"),
            "kind": kind,
        })

    return places


def activity_description(place):
    description = (place.get("description") or "").strip()
    if description:
        return description

    place_text = " ".join(
        [place.get("name", "")] + place.get("categories", [])
    ).casefold()
    if any(
        term in place_text
        for term in (
            "shopping",
            "mall",
            "department store",
            "grand magasin",
        )
    ):
        return "Browse the shops and services at this shopping destination."
    if any(term in place_text for term in ("museum", "gallery")):
        return "Explore collections and exhibitions at this museum or gallery."
    if any(term in place_text for term in ("castle", "historic", "history", "ruins")):
        return "Discover the history and heritage represented at this site."
    if any(term in place_text for term in ("park", "garden", "beach", "nature")):
        return "Enjoy the outdoors at this park, garden, or natural area."
    return "Visit this local landmark or point of interest."


def diversify_activities(places, selected_categories):
    category_groups = {
        category: [
            place
            for place in places
            if category in place.get("activity_categories", [])
        ]
        for category in selected_categories
    }
    positions = dict.fromkeys(selected_categories, 0)
    seen_places = set()
    diversified = []

    while True:
        added_place = False
        for category in selected_categories:
            group = category_groups[category]
            while (
                positions[category] < len(group)
                and id(group[positions[category]]) in seen_places
            ):
                positions[category] += 1
            if positions[category] < len(group):
                place = group[positions[category]]
                positions[category] += 1
                seen_places.add(id(place))
                diversified.append(place)
                added_place = True
        if not added_place:
            return diversified


def group_activities_by_day(places, num_days):
    return [
        places[day * 3:(day + 1) * 3]
        for day in range(num_days)
    ]


# -----------------------------
# Categorize recommendations
# -----------------------------

def categorize_place(place):

    text = (
        place["name"] + " " + place["description"]
    ).lower()

    categories = []

    if any(word in text for word in [
        "museum", "gallery", "art collection"
    ]):
        categories.append("Museums")

    if any(word in text for word in [
        "palace", "cathedral", "church",
        "monument", "landmark", "tower"
    ]):
        categories.append("Sightseeing")

    if any(word in text for word in [
        "historic", "history", "castle",
        "ancient", "heritage"
    ]):
        categories.append("Historical Sites")

    if any(word in text for word in [
        "park", "garden", "forest",
        "lake", "river"
    ]):
        categories.append("Outdoor Activities")

    if any(word in text for word in [
        "shopping mall", "shopping center", "shopping centre",
        "department store", "grand magasin", "shopping arcade"
    ]):
        categories.append("Shopping")

    return categories


# -----------------------------
# User inputs
# -----------------------------

with st.sidebar:
    st.markdown(
        '<div class="sidebar-brand">✦ Wanderly</div>',
        unsafe_allow_html=True,
    )
    st.markdown("### Richer place cards")
    st.markdown(
        "Free OpenStreetMap recommendations work without a key. Add a "
        "Foursquare Places key for ratings and extra venue details."
    )
    st.caption(
        "Paste a key below or set `FOURSQUARE_API_KEY` before starting the app."
    )
    st.markdown(
        "[Get a Foursquare API key](https://foursquare.com/developers/)"
    )
    foursquare_api_key = st.text_input(
        "Foursquare Places API key",
        value=os.getenv("FOURSQUARE_API_KEY", ""),
        type="password",
        help=(
            "Optional. This key is sent to Foursquare to retrieve venue "
            "ratings and details."
        ),
    )
    st.caption(
        "Leave this blank to plan with free OpenStreetMap recommendations."
    )

with st.container(border=True, key="trip-input-panel"):
    st.markdown(
        '<div class="section-kicker">01 / YOUR GETAWAY</div>',
        unsafe_allow_html=True,
    )
    st.markdown("## Start with the details")
    destination = st.text_input(
        "Where are you traveling?",
        placeholder="Example: Munich, Germany",
    )

    date_col, duration_col = st.columns(2)
    with date_col:
        start_date = st.date_input("Departure date")
    with duration_col:
        num_days = st.number_input(
            "Trip duration (days)",
            min_value=1,
            max_value=14,
            value=3,
        )

    activities = st.multiselect(
        "What would you love to explore?",
        [
            "Sightseeing",
            "Museums",
            "Historical Sites",
            "Outdoor Activities",
            "Shopping",
        ],
        placeholder="Choose one or more interests",
    )

    budget_col, dining_col = st.columns([1.2, 1])
    with budget_col:
        budget = st.selectbox(
            "Travel budget",
            ["Strict budget", "Flexible budget"],
            index=0,
            help=(
                "Strict shows free or likely-free activities and budget-style "
                "cafes, bakeries, bistros, and fast food. Flexible puts paid "
                "activities first and shows traditional sit-down restaurants."
            ),
        )
    with dining_col:
        st.markdown("<div style='height: 1.8rem'></div>", unsafe_allow_html=True)
        include_restaurants = st.checkbox(
            "Add local restaurants",
            value=True,
        )

    generate_itinerary = st.button(
        "Create my itinerary  →",
        type="primary",
        use_container_width=True,
    )

# -----------------------------
# Generate itinerary
# -----------------------------

if generate_itinerary:

    if not destination.strip():
        st.warning("Please enter a destination.")

    elif not activities and not include_restaurants:
        st.warning("Select at least one activity or include restaurants.")

    else:
        try:

            with st.spinner("Finding places for your trip..."):

                coordinates = get_coordinates(destination)

                if coordinates is None:
                    st.error(
                        "Destination not found. "
                        "Try entering the city name only."
                    )

                else:
                    lat, lon = coordinates

                    foursquare_places = []
                    foursquare_restaurants = []
                    if foursquare_api_key:
                        try:
                            for activity in activities:
                                for query in ACTIVITY_SEARCH_VARIANTS.get(
                                    activity,
                                    (ACTIVITY_SEARCH_TERMS[activity],),
                                ):
                                    foursquare_places.extend(
                                        get_foursquare_places(
                                            lat,
                                            lon,
                                            query,
                                            foursquare_api_key,
                                            activity_category=activity,
                                        )
                                    )
                            if include_restaurants:
                                if budget == "Strict budget":
                                    for query, _, _ in STRICT_RESTAURANT_SEARCHES:
                                        foursquare_restaurants.extend(
                                            get_foursquare_places(
                                                lat,
                                                lon,
                                                query,
                                                foursquare_api_key,
                                                "restaurant",
                                            )
                                        )
                                else:
                                    foursquare_restaurants = get_foursquare_places(
                                        lat,
                                        lon,
                                        "restaurant",
                                        foursquare_api_key,
                                        "restaurant",
                                    )
                        except requests.RequestException as error:
                            st.warning(
                                "Foursquare recommendations could not be "
                                f"loaded: {error}. Using free "
                                "OpenStreetMap results instead."
                            )
                            foursquare_places = []
                            foursquare_restaurants = []

                    openstreetmap_places = []
                    for activity in activities:
                        for query in ACTIVITY_SEARCH_VARIANTS.get(
                            activity,
                            (ACTIVITY_SEARCH_TERMS[activity],),
                        ):
                            try:
                                openstreetmap_places.extend(
                                    get_nominatim_places(
                                        lat,
                                        lon,
                                        query,
                                        activity,
                                        "activity",
                                        ACTIVITY_OSM_TYPES[activity],
                                    )
                                )
                            except requests.RequestException as error:
                                st.warning(
                                    f"OpenStreetMap search for {activity} "
                                    f"failed: {error}"
                                )
                    if include_restaurants:
                        restaurant_searches = (
                            STRICT_RESTAURANT_SEARCHES
                            if budget == "Strict budget"
                            else (
                                (
                                    "restaurant",
                                    "Restaurant",
                                    (("amenity", "restaurant"),),
                                ),
                            )
                        )
                        for query, category, expected_types in restaurant_searches:
                            try:
                                openstreetmap_places.extend(
                                    get_nominatim_places(
                                        lat,
                                        lon,
                                        query,
                                        category,
                                        "restaurant",
                                        expected_types,
                                    )
                                )
                            except requests.RequestException as error:
                                st.warning(
                                    f"OpenStreetMap {category.lower()} "
                                    f"search failed: {error}"
                                )

                    wikipedia_places = get_nearby_places(lat, lon)

                    matching_wikipedia_places = []

                    for place in wikipedia_places:
                        place_categories = categorize_place(place)

                        if (
                            "Sightseeing" in activities
                            or any(
                                category in activities
                                for category in place_categories
                            )
                        ):
                            matched_activity_categories = [
                                category
                                for category in activities
                                if category in place_categories
                            ]
                            if (
                                "Sightseeing" in activities
                                and "Sightseeing" not in matched_activity_categories
                            ):
                                matched_activity_categories.append("Sightseeing")
                            matching_wikipedia_places.append({
                                **place,
                                "kind": "activity",
                                "activity_categories": (
                                    matched_activity_categories
                                ),
                                "source": "Wikipedia",
                                "rating": None,
                                "price": None,
                                "fee": None,
                                "charge": None,
                                "address": "",
                                "website": place.get("url"),
                            })

                    osm_activities = [
                        place for place in openstreetmap_places
                        if place["kind"] == "activity"
                        and any(
                            category in activities
                            for category in place["categories"]
                        )
                    ]
                    osm_restaurants = [
                        place for place in openstreetmap_places
                        if place["kind"] == "restaurant"
                    ]

                    def unique_places(place_list):
                        unique = {}
                        for place in place_list:
                            name = place["name"].strip().casefold()
                            address = place.get("address", "").strip().casefold()
                            key = (
                                f"{name}|{address}"
                                if address
                                else (
                                    place.get("fsq_id")
                                    or place.get("url")
                                    or name
                                )
                            )
                            if key not in unique:
                                unique[key] = place
                            else:
                                existing_categories = unique[key].setdefault(
                                    "activity_categories",
                                    [],
                                )
                                for category in place.get(
                                    "activity_categories",
                                    [],
                                ):
                                    if category not in existing_categories:
                                        existing_categories.append(category)
                        return list(unique.values())

                    matching_places = unique_places(
                        foursquare_places
                        + osm_activities
                        + matching_wikipedia_places
                    )
                    restaurants = unique_places(
                        foursquare_restaurants + osm_restaurants
                    )
                    matching_places = filter_activities_for_budget(
                        matching_places,
                        budget,
                    )
                    matching_places = diversify_activities(
                        matching_places,
                        activities,
                    )
                    restaurants = filter_restaurants_for_budget(
                        restaurants,
                        budget,
                    )
                    if include_restaurants and len(restaurants) < num_days:
                        st.info(
                            "There are fewer restaurant listings than trip "
                            "days in the selected area."
                        )
                    if budget == "Strict budget" and include_restaurants:
                        restaurant_styles = {
                            restaurant_style(place) for place in restaurants
                        }
                        if len(restaurant_styles) < min(num_days, 4):
                            st.info(
                                "Restaurant recommendations rotate across "
                                "the budget-friendly styles available nearby. "
                                "If only a few styles are mapped in this area, "
                                "some may repeat."
                            )
                    st.markdown(
                        f"**{len(matching_places)} activities** · "
                        f"**{len(restaurants)} restaurants found**"
                    )
                    st.caption(
                        "Map data © "
                        "[OpenStreetMap contributors]"
                        "(https://www.openstreetmap.org/copyright)"
                    )
                    if activities and len(matching_places) < num_days:
                        st.warning(
                            f"Found {len(matching_places)} unique "
                            f"activities for {num_days} days. Place coverage "
                            "depends on the destination; this itinerary "
                            "won't repeat activities."
                        )
                    if not matching_places and not restaurants:
                        st.warning(
                            "No matching places found. Try different "
                            "activity categories or check the connection."
                        )

                    else:
                        end_date = start_date + timedelta(
                            days=num_days - 1
                        )
                        with st.container(
                            border=True,
                            key="trip-summary-panel",
                        ):
                            st.markdown(
                                '<div class="section-kicker">YOUR TRIP AT A GLANCE</div>',
                                unsafe_allow_html=True,
                            )
                            st.markdown(f"## {destination}")
                            st.caption(
                                f"{start_date:%B %d, %Y} — "
                                f"{end_date:%B %d, %Y} · "
                                f"{num_days} days · {budget}"
                            )
                            summary_columns = st.columns(3)
                            summary_columns[0].metric(
                                "Activities",
                                len(matching_places),
                            )
                            summary_columns[1].metric(
                                "Restaurants",
                                len(restaurants),
                            )
                            summary_columns[2].metric(
                                "Trip length",
                                f"{num_days} days",
                            )

                        st.markdown("## Your day-by-day itinerary")

                        daily_places = group_activities_by_day(
                            matching_places,
                            num_days,
                        )

                        for day in range(num_days):
                            current_date = (
                                start_date
                                + timedelta(days=day)
                            )

                            with st.container(
                                border=True,
                                key=f"itinerary-day-{day}",
                            ):
                                st.markdown(
                                    f'<div class="day-kicker">DAY {day + 1:02d}</div>',
                                    unsafe_allow_html=True,
                                )
                                st.markdown(
                                    f"### {current_date:%A, %B %d}"
                                )

                                day_places = daily_places[day]
                                for place_index, place in enumerate(day_places):
                                    with st.container(
                                        border=True,
                                        key=f"activity-card-{day}-{place_index}",
                                    ):
                                        details_column = st.columns(1)[0]
                                        with details_column:
                                            st.markdown(f"### {place['name']}")
                                            st.write(activity_description(place))
                                            categories = place.get("categories", [])
                                            if categories:
                                                st.caption(
                                                    " · ".join(categories[:2])
                                                )
                                            if place["description"]:
                                                st.write(place["description"])
                                            if place["address"]:
                                                st.caption(place["address"])

                                            detail_columns = st.columns(2)
                                            if place["rating"] is not None:
                                                detail_columns[0].markdown(
                                                    f"⭐ **{place['rating']} / 10**"
                                                )
                                            cost_status = activity_cost_status(place)
                                            if cost_status == "Free":
                                                detail_columns[1].caption(
                                                    "OpenStreetMap lists this "
                                                    "activity as free."
                                                )
                                            elif cost_status == "Likely free":
                                                detail_columns[1].caption(
                                                    "Likely free; confirm "
                                                    "locally before visiting."
                                                )
                                            elif cost_status == "Paid":
                                                if place["price"] is not None:
                                                    detail_columns[1].markdown(
                                                        "**Price level:** "
                                                        f"{'$' * int(place['price'])}"
                                                    )
                                                else:
                                                    detail_columns[1].caption(
                                                        "Admission fee applies"
                                                        + (
                                                            f": {place['charge']}"
                                                            if place.get("charge")
                                                            else "; amount not listed."
                                                        )
                                                    )
                                            if place["website"]:
                                                st.markdown(
                                                    f"[Website / more information]"
                                                    f"({place['website']})"
                                                )
                                            elif place.get("url"):
                                                link_text = (
                                                    "View on OpenStreetMap"
                                                    if place.get("source") == "OpenStreetMap"
                                                    else "Read more on Wikipedia"
                                                )
                                                st.markdown(
                                                    f"[{link_text}]({place['url']})"
                                                )

                                if day < len(restaurants):
                                    restaurant = restaurants[day]
                                    with st.container(
                                        border=True,
                                        key=f"restaurant-card-{day}",
                                    ):
                                        details_column = st.columns(1)[0]
                                        with details_column:
                                            st.markdown("#### A place to eat")
                                            st.markdown(f"### {restaurant['name']}")
                                            style = restaurant_style(restaurant)
                                            cuisine = restaurant_cuisine(restaurant)
                                            st.caption(
                                                f"{style}"
                                                + (f" · {cuisine}" if cuisine else "")
                                                + " · "
                                                + (
                                                    "budget-style option"
                                                    if budget == "Strict budget"
                                                    else "traditional sit-down option"
                                                )
                                            )
                                            if restaurant["description"]:
                                                st.write(restaurant["description"])
                                            if restaurant["address"]:
                                                st.caption(restaurant["address"])

                                            detail_columns = st.columns(2)
                                            if restaurant["rating"] is not None:
                                                detail_columns[0].markdown(
                                                    f"⭐ **{restaurant['rating']} / 10**"
                                                )
                                            if restaurant["price"] is not None:
                                                detail_columns[1].markdown(
                                                    "**Price level:** "
                                                    f"{'$' * int(restaurant['price'])}"
                                                )
                                            if restaurant["website"]:
                                                st.markdown(
                                                    f"[Restaurant website]"
                                                    f"({restaurant['website']})"
                                                )
                                            elif restaurant.get("url"):
                                                st.markdown(
                                                    f"[View on OpenStreetMap]"
                                                    f"({restaurant['url']})"
                                                )
                                elif include_restaurants:
                                    st.info(
                                        "No additional restaurant listings "
                                        "were found for this day."
                                    )

                                if not day_places and day >= len(restaurants):
                                    st.info(
                                        "No recommendations available for this "
                                        "day. Try adding activity categories or "
                                        "increasing the selected trip length only "
                                        "when more places are available."
                                    )



        except requests.RequestException as error:
            st.error(
                "Could not connect to Wikipedia or Wikidata. "
                f"Details: {error}"
            )
