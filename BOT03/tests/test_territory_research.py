import territory_research as tr


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


def test_distance_is_zero_for_same_point():
    assert tr.dist(-33.45, -70.66, -33.45, -70.66) == 0


def test_geocode_address_returns_coordinates(monkeypatch):
    monkeypatch.setattr(
        tr.requests,
        "get",
        lambda *args, **kwargs: FakeResponse([
            {"lat": "-33.45", "lon": "-70.66", "display_name": "Santiago, Chile"}
        ]),
    )
    result = tr.geocode_address("Plaza de Armas", "Santiago", "RM")
    assert result["latitude"] == -33.45
    assert result["longitude"] == -70.66


def test_research_territory_groups_and_deduplicates(monkeypatch):
    payload = {
        "elements": [
            {"type": "node", "id": 1, "lat": -33.45, "lon": -70.66,
             "tags": {"amenity": "school", "name": "Escuela A"}},
            {"type": "node", "id": 1, "lat": -33.45, "lon": -70.66,
             "tags": {"amenity": "school", "name": "Escuela A"}},
            {"type": "node", "id": 2, "lat": -33.451, "lon": -70.661,
             "tags": {"amenity": "pharmacy", "name": "Farmacia B"}},
        ]
    }
    monkeypatch.setattr(tr.requests, "post", lambda *args, **kwargs: FakeResponse(payload))
    result = tr.research_territory(-33.45, -70.66, radius_m=500)
    assert len(result["places"]) == 2
    assert result["summary"]["Educación"]["count"] == 1
    assert result["summary"]["Salud"]["count"] == 1
    assert result["source"] == "OpenStreetMap/Overpass"
    assert result["radius_m"] == 500
