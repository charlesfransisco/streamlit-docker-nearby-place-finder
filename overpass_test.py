import math

import requests


def hitung_jarak(lat1, lon1, lat2, lon2):
    """Menghitung jarak dua koordinat dalam kilometer."""
    radius_bumi = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    beda_lat = lat2 - lat1
    beda_lon = lon2 - lon1

    a = (
        math.sin(beda_lat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(beda_lon / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius_bumi * c


def cari_tempat(
    user_latitude,
    user_longitude,
    amenity,
    detail_tag,
    default_name,
    radius_meter=5000,
):
    """Mencari tempat berdasarkan jenis amenity dari Overpass API."""

    query = f"""
    [out:json][timeout:25];
    nwr["amenity"="{amenity}"]
    (around:{radius_meter},{user_latitude},{user_longitude});
    out center tags;
    """

    response = requests.get(
        "https://overpass-api.de/api/interpreter",
        params={"data": query},
        headers={"User-Agent": "NearestVendingMachine-LearningProject/1.0"},
        timeout=60,
    )
    response.raise_for_status()

    hasil = []

    for machine in response.json().get("elements", []):
        # Node memiliki lat/lon. Way dan relation memakai center.
        latitude = machine.get("lat")
        longitude = machine.get("lon")

        if latitude is None or longitude is None:
            center = machine.get("center", {})
            latitude = center.get("lat")
            longitude = center.get("lon")

        if latitude is None or longitude is None:
            continue

        tags = machine.get("tags", {})
        hasil.append(
            {
                "nama": tags.get("name", default_name),
                "detail": tags.get(detail_tag, "Unknown"),
                "latitude": latitude,
                "longitude": longitude,
                "jarak_km": hitung_jarak(
                    user_latitude,
                    user_longitude,
                    latitude,
                    longitude,
                ),
            }
        )

    # Mesin dengan jarak terkecil diletakkan paling atas.
    hasil.sort(key=lambda machine: machine["jarak_km"])
    return hasil
