Trip Itinerary Planner

Student Name:

Ashley Jolley

App Description:

The Trip Itinerary Planner is a Streamlit application designed to help users create and organize travel itineraries. The app will allow users to plan trips by entering their destinations, travel dates, and daily activities. Users will be able to organize their schedules by day, including sightseeing activities, restaurant reservations, and transportation plans. The goal of this app is to make trip planning easier by keeping all travel plans organized in one place.

Intended Users:

This app is intended for individuals who enjoy traveling and want an easy way to organize their trips. It can be useful for students, families, friends, and anyone planning a vacation who wants to keep track of their daily travel schedules.

Planned Features:

Trip Creation: Users will be able to create trips by entering a trip name, destination, and travel dates.

Daily Itinerary: Users will be able to organize their trips into daily schedules with planned activities and times.

Activity Planning: Users will be able to add sightseeing attractions, tours, and other activities to their itineraries.

Restaurant Planning: Users will be able to add restaurants and dining reservations to their daily schedules.

Transportation Planning: Users will be able to organize transportation information, including flights, trains, and other travel arrangements

## Visual experience

The planner uses a full-screen scenic background with a dark readability
overlay, a navy-and-teal palette, translucent itinerary cards, and responsive
side-by-side trip inputs. Optional Foursquare ratings and API-key guidance
lives in the sidebar.

## Assignment 2 Updates

The Trip Itinerary Planner now allows users to:

- Enter a travel destination.
- Select a trip start date.
- Choose the number of travel days.
- Select preferred activity categories.
- Choose **Shopping** to find shopping malls and centers.
- Generate a personalized travel itinerary.
- View one unique attraction per day.
- Read attraction descriptions and Wikipedia links.

The application uses the Wikidata API to find destination
coordinates and the Wikipedia API to find nearby attractions.

The itinerary updates based on the user's inputs.
If there are not enough attractions, the app displays a message
instead of repeating recommendations.

## Free OpenStreetMap recommendations

The app uses the free [OpenStreetMap Nominatim Search API](https://nominatim.org/release-docs/latest/api/Search/)
to find activities and restaurants near the destination without a key.
Results are cached and distributed across trip days; listings depend on
OpenStreetMap coverage for the selected area. The app links to the required
OpenStreetMap attribution. Place cards show details, ratings, and pricing when
available, without an image gallery. Foursquare ratings and additional details
require a key.
Activity cards include a short description when available, with a category-
specific summary otherwise. The **Shopping** activity searches for mapped
shopping malls, centers, and major department stores, including English and
French search terms. Each day's activities are balanced across selected types
where listings are available, so one category is less likely to dominate.

## Trip budget

Choose **Strict budget** or **Flexible budget** with the trip criteria.
Strict shows activities OpenStreetMap marks free, plus likely-free public
parks, monuments, memorials, and ruins unless a fee is tagged. It recommends
cafes, bakeries, bistros, and fast food, rotating among available restaurant
styles across trip days. Flexible puts activities with tagged fees first and
recommends sit-down restaurants, rotating among cuisine types when mapped.
OpenStreetMap tags are community-maintained, so verify fees and restaurant
style locally; variety depends on local map coverage.

## Optional Foursquare Places recommendations

Foursquare can provide ratings and additional place details when available.
It is optional; the itinerary still uses OpenStreetMap when no
Foursquare key is set.

1. Create a Foursquare developer account and obtain a Places API key from
   the [Foursquare developer portal](https://foursquare.com/developers/).
2. Set the `FOURSQUARE_API_KEY` environment variable before starting the app,
   or enter the key in the app's sidebar.
3. Run the app with `streamlit run app.py`.

Ratings are not part of OpenStreetMap data and appear only when available from
Foursquare.