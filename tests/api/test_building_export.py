from xml.etree import ElementTree


def test_building_kml_matches_building_geojson(client):
    geojson = client.get("/api/geo-assets/buildings")
    kml = client.get("/api/export/buildings.kml")
    assert geojson.is_success and kml.is_success
    features = geojson.json()["features"]
    document = ElementTree.fromstring(kml.content)
    marks = document.findall(".//{*}Placemark")
    assert len(marks) == len(features) > 0
    assert all(mark.find("{*}Polygon") is not None for mark in marks)
    assert marks[0].findtext("{*}name") == features[0]["properties"]["name"]
