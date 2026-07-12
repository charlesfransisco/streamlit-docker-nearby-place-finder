import pandas as pd
import requests
import streamlit as st
from streamlit_geolocation import streamlit_geolocation

from overpass_test import cari_tempat

st.set_page_config(
    page_title="Nearby Place Finder",
    page_icon=":mag:",
)
SEARCH_OPTIONS = {
    "vending_machine": {
        "label": "Vending Machine",
        "singular": "vending machine",
        "plural": "vending machines",
        "detail_label": "Products",
        "detail_tag": "vending",
    },
    "atm": {
        "label": "ATM",
        "singular": "ATM",
        "plural": "ATMs",
        "detail_label": "Operator",
        "detail_tag": "operator",
    },
    "restaurant": {
        "label": "Restaurant",
        "singular": "restaurant",
        "plural": "restaurants",
        "detail_label": "Cuisine",
        "detail_tag": "cuisine",
    },
    "cafe": {
        "label": "Cafe",
        "singular": "cafe",
        "plural": "cafes",
        "detail_label": "Cuisine",
        "detail_tag": "cuisine",
    },
    "hospital": {
        "label": "Hospital",
        "singular": "hospital",
        "plural": "hospitals",
        "detail_label": "Operator",
        "detail_tag": "operator",
    },
}

st.title("Nearby Place Finder")

#Select the type of amenity to search for
selection = st.pills(
    "Search for:",
    options=list(SEARCH_OPTIONS),
    default="vending_machine",
    format_func=lambda option: SEARCH_OPTIONS[option]["label"],
)

selected_option = SEARCH_OPTIONS[selection]

st.write(
    f"Get your browser location, then click "
    f"**Find nearby {selected_option['plural']}**."
)

# Komponen ini meminta izin lokasi kepada pengguna melalui browser.
user_location = streamlit_geolocation()

user_lat = user_location.get("latitude") if user_location else None
user_lon = user_location.get("longitude") if user_location else None
accuracy = user_location.get("accuracy") if user_location else None

if user_lat is not None and user_lon is not None:
    st.success("Your location was successfully retrieved.")
    st.write(f"Latitude: {user_lat}")
    st.write(f"Longitude: {user_lon}")

    if accuracy is not None:
        st.caption(f"Estimated device accuracy: {accuracy:.0f} meters")
else:
    st.info("Click the location button above and allow the browser to access your location.")


if st.button("Find locations", type="primary"):
    if user_lat is None or user_lon is None:
        st.warning("Please retrieve and allow access to your location first.")
    else:
        try:
            with st.spinner("Searching for locations near you..."):
                places = cari_tempat(
                    user_lat,
                    user_lon,
                    selection,
                    selected_option["detail_tag"],
                    f"Unknown {selected_option['singular']}",
                )

            if not places:
                st.warning(
                    f"No {selected_option['plural']} were found within a 5 km radius."
                )
            else:
                st.success(f"Found {len(places)} {selected_option['plural']}.")

                # Tambahkan lokasi pengguna dan semua tempat ke peta.
                map_data = [
                    {
                        "latitude": user_lat,
                        "longitude": user_lon,
                        "nama": "Your location",
                    }
                ]

                for place in places:
                    map_data.append(
                        {
                            "latitude": place["latitude"],
                            "longitude": place["longitude"],
                            "nama": place["nama"],
                        }
                    )

                st.map(pd.DataFrame(map_data), latitude="latitude", longitude="longitude")

                st.subheader(f"Nearest {selected_option['plural']}")

                # Tampilkan maksimal 10 hasil agar halaman tetap sederhana.
                for nomor, machine in enumerate(places[:10], start=1):
                    st.write(
                        f"**{nomor}. {machine['nama']}** — "
                        f"{machine['jarak_km']:.2f} km"
                    )
                    st.caption(
                        f"{selected_option['detail_label']}: {machine['detail']}"
                    )

        except requests.exceptions.RequestException as error:
            st.error(f"Failed to connect to the Overpass API: {error}")
# feedback
sentiment_mapping = ["one", "two", "three", "four", "five"]
selected = st.feedback("stars")
if selected is not None:
    st.markdown(f"You selected {sentiment_mapping[selected]} star(s).")
